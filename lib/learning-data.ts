// Learning-data log: the server side of POST /api/attempt (and, later, test
// results). Server-only — it takes the service-role client.
//
// Design and the reasons for it: docs/learning-data-proposal.md.
// Schema: supabase/migrations/019_learning_data.sql.
//
// Three rules this module exists to keep:
//   1. The browser never decides `is_correct`. It says what the student did
//      (picked option N, typed "x", revealed the answer); the verdict is
//      recomputed here from the same content the page showed. That proves the
//      answer is well-formed, NOT that it is honest: the answer key is in the
//      page, so a script can always send the right option. Self-marked open
//      answers are the student's own word and are stored with
//      self_marked = true, which the research export leaves out (022).
//   2. Every row names a skill from the graph, or none: log_bank_attempt()
//      stores NULL rather than failing when a unit has not been seeded.
//   3. Nothing is written anywhere unless LEARNING_DATA_WRITES=on. Preview
//      deployments share the production database, so "preview writes by
//      default" would put real students' data in production before review
//      (security review, 21 Dec 2026, L7).

import type { SupabaseClient } from "@supabase/supabase-js";
import { getBankTopic, getIbBankTopic, getSatBankTopic } from "@/lib/bank-data";
import { checkNumericAnswer } from "@/lib/bank-answer";
import { checkWritten } from "@/lib/written-answer";
import type { BankForm, BankTopic, BankVariant } from "@/lib/problem-bank";

export type Exam = "esh" | "sat" | "ib" | "ap" | "general";
export type AttemptSource = "practice" | "review" | "test";

/** A new study session starts after this much idle time. */
export const SESSION_IDLE_MS = 30 * 60 * 1000;

/** Per-student cap on logged answers, enforced in the database (022). */
export const ATTEMPTS_PER_MINUTE = 30;

export function learningWritesEnabled(env: Record<string, string | undefined> = process.env): boolean {
  return env.LEARNING_DATA_WRITES === "on";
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
  /** The raw typed answer. */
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
    if (verdict !== "unparsed") return { isCorrect: verdict === "correct", selfMarked: false };
    const written = checkWritten(a.typed, v);
    if (written.kind !== "compare") return { isCorrect: written.kind === "correct", selfMarked: false };
    // Where the checker cannot settle it (words, the same value in another
    // form), the student compared it with the answer and marked it, and the
    // row says so. Without a mark, the page matched it to an authored option:
    // Mongolian words, which this English-side check cannot read.
    if (typeof a.selfMarkedCorrect === "boolean") return { isCorrect: a.selfMarkedCorrect, selfMarked: true };
    if (a.picked == null) return { error: "unparsed answer" };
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
  const correct = v.options[v.correctIndex] ?? "";
  const given = input.answer.revealed
    ? "(revealed)"
    : verdict.selfMarked
      ? `(self-marked ${verdict.isCorrect ? "correct" : "incorrect"})`
      : input.answer.typed ?? (input.answer.picked != null ? v.options[input.answer.picked] ?? "" : "");

  // One transaction under a per-student lock: rate cap, attempt number,
  // session bump and insert (migration 022, log_bank_attempt).
  const { data, error } = await admin.rpc("log_bank_attempt", {
    p_user: userId,
    p_idle_seconds: Math.round(SESSION_IDLE_MS / 1000),
    p_per_minute: ATTEMPTS_PER_MINUTE,
    p_row: {
      problem_id: problemId,
      user_answer: given.slice(0, 500),
      correct_answer: correct.slice(0, 500),
      is_correct: verdict.isCorrect,
      self_marked: verdict.selfMarked,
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
      source: input.source,
    },
  });
  const row = Array.isArray(data) ? data[0] : null;
  if (error || !row) return { logged: false, reason: "write failed", status: 500 };
  if (row.status === "rate_limited") return { logged: false, reason: "too many answers", status: 429 };
  const attemptNumber = row.attempt_number as number;
  return { logged: true, isCorrect: verdict.isCorrect, attemptNumber };
}
