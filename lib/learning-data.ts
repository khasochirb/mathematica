// Learning-data log: the server side of POST /api/attempt (and, later, test
// results). Server-only — it takes the service-role client.
//
// Design and the reasons for it: docs/learning-data-proposal.md.
// Schema: supabase/migrations/019_learning_data.sql.
//
// Three rules this module exists to keep:
//   1. The browser never decides `is_correct`. It says what the student did
//      (picked option N, typed "x", revealed the answer); the verdict is
//      recomputed here from the same content the page showed.
//   2. Every row names a skill that exists (`skills` has a foreign key), so
//      architecture rule 2 holds for every row this writes.
//   3. Nothing is written in production until the owner turns it on
//      (LEARNING_DATA_WRITES=on). Preview deployments and local dev write, so
//      the feature can be reviewed end to end before that.

import type { SupabaseClient } from "@supabase/supabase-js";
import { getBankTopic, getIbBankTopic, getSatBankTopic } from "@/lib/bank-data";
import { checkNumericAnswer } from "@/lib/bank-answer";
import type { BankForm, BankTopic, BankVariant } from "@/lib/problem-bank";

export type Exam = "esh" | "sat" | "ib" | "ap" | "general";
export type AttemptSource = "practice" | "review" | "test";

/** A new study session starts after this much idle time. */
export const SESSION_IDLE_MS = 30 * 60 * 1000;

export function learningWritesEnabled(env: Record<string, string | undefined> = process.env): boolean {
  if (env.LEARNING_DATA_WRITES === "on") return true;
  if (env.LEARNING_DATA_WRITES === "off") return false;
  return env.VERCEL_ENV === "preview" || env.NODE_ENV === "development";
}

// ---------------------------------------------------------------------------
// Content lookup
// ---------------------------------------------------------------------------

export function bankTopicFor(slug: string): BankTopic | null {
  if (slug === "sat") return getSatBankTopic();
  if (slug === "ib-sl") return getIbBankTopic("sl");
  if (slug === "ib-hl") return getIbBankTopic("hl");
  return getBankTopic(slug);
}

export function examForBank(slug: string): Exam {
  if (slug === "sat") return "sat";
  if (slug.startsWith("ib-")) return "ib";
  return "general";
}

/** The context string the erase scopes and the legacy readers already use. */
export function contextForBank(slug: string, unit: string): string {
  if (slug === "sat") return "sat";
  if (slug.startsWith("ib-")) return "ib";
  return `course:${slug}/${unit}`;
}

export function bankSkillId(slug: string, unit: string): string {
  return `bank.${slug}.${unit}`;
}

/**
 * Bank difficulty is authored on 1–3 (a variant's `difficulty`, else its
 * form's `level`). The column is 1–5 so exam-hard items (4–5) can be told
 * apart later; a bank never claims them today.
 */
export function bankDifficulty(form: BankForm, v: BankVariant): number {
  const d = v.difficulty ?? form.level;
  return Math.min(5, Math.max(1, Math.round(d)));
}

// ---------------------------------------------------------------------------
// The verdict
// ---------------------------------------------------------------------------

export type BankAnswer = {
  /** Original (authored) option index the student chose, or the typed answer matched to one. */
  picked?: number | null;
  /** The raw typed answer, for a numeric form. */
  typed?: string | null;
  /** The student asked to see the answer instead of answering. */
  revealed?: boolean;
  /** Self-marked open answer: the student's own mark against the model answer. */
  selfMarkedCorrect?: boolean | null;
};

export type Verdict = { isCorrect: boolean; selfMarked: boolean } | { error: string };

export function judgeBankAnswer(form: BankForm, v: BankVariant, a: BankAnswer): Verdict {
  if (a.revealed) return { isCorrect: false, selfMarked: false };
  if (v.answerFormat === "self") {
    if (typeof a.selfMarkedCorrect !== "boolean") return { error: "self-marked answer needs selfMarkedCorrect" };
    return { isCorrect: a.selfMarkedCorrect, selfMarked: true };
  }
  // A typed answer is graded exactly as the page graded it (checkNumericAnswer
  // against the authored answer), whatever the form's overall mode.
  if (typeof a.typed === "string" && a.typed.trim() !== "") {
    const verdict = checkNumericAnswer(a.typed, v.options[v.correctIndex] ?? "");
    if (verdict === "unparsed") return { error: "unparsed answer" };
    return { isCorrect: verdict === "correct", selfMarked: false };
  }
  if (typeof a.picked !== "number" || !Number.isInteger(a.picked) || a.picked < 0 || a.picked >= v.options.length) {
    return { error: "picked must be an option index" };
  }
  return { isCorrect: a.picked === v.correctIndex, selfMarked: false };
}

// ---------------------------------------------------------------------------
// Request parsing (fail closed)
// ---------------------------------------------------------------------------

export type BankAttemptInput = {
  bank: string;
  unit: string;
  formId: string;
  variantId: string;
  answer: BankAnswer;
  source: AttemptSource;
  timeSpentMs: number | null;
  hintsUsed: number;
  viewedSolution: boolean;
};

const SLUG = /^[a-z0-9][a-z0-9-]{0,63}$/;
const ID = /^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}$/;
const MAX_TIME_MS = 3 * 60 * 60 * 1000; // a tab left open overnight is not 9 hours of work

export function parseBankAttempt(body: unknown): BankAttemptInput | null {
  if (!body || typeof body !== "object") return null;
  const b = body as Record<string, unknown>;
  if (b.kind !== "bank") return null;
  const { bank, unit, formId, variantId } = b;
  if (typeof bank !== "string" || !SLUG.test(bank)) return null;
  if (typeof unit !== "string" || !SLUG.test(unit)) return null;
  if (typeof formId !== "string" || !ID.test(formId)) return null;
  if (typeof variantId !== "string" || !ID.test(variantId)) return null;
  const source = b.source ?? "practice";
  if (source !== "practice" && source !== "review" && source !== "test") return null;
  const a = (b.answer ?? {}) as Record<string, unknown>;
  if (typeof a !== "object") return null;
  const typed = typeof a.typed === "string" ? a.typed.slice(0, 200) : null;
  const t = b.timeSpentMs;
  const timeSpentMs = typeof t === "number" && Number.isFinite(t) && t >= 0 ? Math.min(Math.round(t), MAX_TIME_MS) : null;
  const h = b.hintsUsed;
  const hintsUsed = typeof h === "number" && Number.isInteger(h) && h >= 0 ? Math.min(h, 20) : 0;
  return {
    bank,
    unit,
    formId,
    variantId,
    source,
    timeSpentMs,
    hintsUsed,
    viewedSolution: b.viewedSolution === true || a.revealed === true,
    answer: {
      picked: typeof a.picked === "number" ? a.picked : null,
      typed,
      revealed: a.revealed === true,
      selfMarkedCorrect: typeof a.selfMarkedCorrect === "boolean" ? a.selfMarkedCorrect : null,
    },
  };
}

// ---------------------------------------------------------------------------
// Writes
// ---------------------------------------------------------------------------

/** The student's open session, extended; or a new one after SESSION_IDLE_MS idle. */
export async function touchSession(admin: SupabaseClient, userId: string, now = new Date()): Promise<string | null> {
  const since = new Date(now.getTime() - SESSION_IDLE_MS).toISOString();
  const { data: open } = await admin
    .from("study_sessions")
    .select("id, problems_attempted")
    .eq("user_id", userId)
    .gte("ended_at", since)
    .order("ended_at", { ascending: false })
    .limit(1)
    .maybeSingle();
  if (open) {
    await admin
      .from("study_sessions")
      .update({ ended_at: now.toISOString(), problems_attempted: (open.problems_attempted ?? 0) + 1 })
      .eq("id", open.id);
    return open.id as string;
  }
  const { data: created, error } = await admin
    .from("study_sessions")
    .insert({ user_id: userId, started_at: now.toISOString(), ended_at: now.toISOString(), problems_attempted: 1 })
    .select("id")
    .single();
  return error ? null : (created.id as string);
}

export type RecordResult = { logged: true; isCorrect: boolean; attemptNumber: number } | { logged: false; reason: string; status: number };

export async function recordBankAttempt(admin: SupabaseClient, userId: string, input: BankAttemptInput): Promise<RecordResult> {
  const topic = bankTopicFor(input.bank);
  if (!topic) return { logged: false, reason: "unknown bank", status: 404 };
  const form = topic.forms.find((f) => f.id === input.formId && f.unit === input.unit);
  const v = form?.variants.find((x) => x.id === input.variantId);
  if (!form || !v) return { logged: false, reason: "unknown problem", status: 404 };
  const verdict = judgeBankAnswer(form, v, input.answer);
  if ("error" in verdict) return { logged: false, reason: verdict.error, status: 400 };

  const problemId = `${input.bank}/${v.id}`;
  const { count } = await admin
    .from("attempts")
    .select("id", { count: "exact", head: true })
    .eq("user_id", userId)
    .eq("problem_id", problemId);
  const attemptNumber = (count ?? 0) + 1;
  const sessionId = await touchSession(admin, userId);

  const correct = v.options[v.correctIndex] ?? "";
  const given = input.answer.revealed
    ? "(revealed)"
    : verdict.selfMarked
      ? `(self-marked ${verdict.isCorrect ? "correct" : "incorrect"})`
      : input.answer.typed ?? (input.answer.picked != null ? v.options[input.answer.picked] ?? "" : "");

  const { error } = await admin.from("attempts").insert({
    user_id: userId,
    question_id: problemId,
    problem_id: problemId,
    user_answer: given.slice(0, 500),
    correct_answer: correct.slice(0, 500),
    is_correct: verdict.isCorrect,
    topic: form.title.slice(0, 200),
    subtopic: form.part ?? null,
    context: contextForBank(input.bank, input.unit),
    skill_id: bankSkillId(input.bank, input.unit),
    skills_secondary: v.skills?.length ? v.skills : null,
    exam: examForBank(input.bank),
    difficulty: bankDifficulty(form, v),
    time_spent_ms: input.timeSpentMs,
    time_spent_seconds: input.timeSpentMs == null ? null : Math.round(input.timeSpentMs / 1000),
    hints_used: input.hintsUsed,
    viewed_solution: input.viewedSolution,
    attempt_number: attemptNumber,
    source: input.source,
    session_id: sessionId,
    logged_by: "server",
  });
  if (error) return { logged: false, reason: "write failed", status: 500 };
  return { logged: true, isCorrect: verdict.isCorrect, attemptNumber };
}
