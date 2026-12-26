"use client";

import { useLang } from "@/lib/lang-context";
import { chrome } from "@/lib/i18n/chrome";

import { useRef, useState } from "react";
import { Check, CornerDownLeft, Eye, X } from "lucide-react";
import MathText from "@/components/esh/MathText";
import {
  type AnswerMode,
  checkVariantNumber,
  matchTypedOption,
} from "@/lib/bank-answer";
import { checkWritten, matchWritten, matrixCells, wordy } from "@/lib/written-answer";

// COMMIT, THEN FIND OUT. The one control both bank surfaces use to take an
// answer, shared so the browse list and the practice runner behave
// identically.
//
// It is the answer to a piece of student feedback: a "Show solution" button
// sitting next to an unsolved problem is tempting even for disciplined
// students, and a peeked problem teaches nothing. So there is no way to see
// the solution here without first putting an answer on the record.
//
// PRACTICE IS WRITE-IN (Khas, 23 Dec 2026). Multiple choice lives in practice
// tests only; here the student always writes the answer:
//   numeric: the answer is one number, so an unreadable entry is sent back.
//   anything else: expressions, equations, points, words. lib/written-answer
//             settles what it can; where it cannot be sure (words, the same
//             value in another form) the answer is shown and the student marks
//             their own, so nobody is failed for how they typed it.
//
// The escape hatch is deliberate and priced. "Stuck? Show me" is always
// available — trapping a student who genuinely cannot start is worse than
// letting them look — but it records a MISS, so peeking costs mastery
// instead of being free. That is the whole behavioural change: the tempting
// button now has a price tag on it.

export type AnswerOutcome = {
  correct: boolean;
  revealed: boolean;
  /** The authored option the typed answer equals (original index), when known. */
  picked?: number | null;
  /** The raw typed answer, so the server can re-check it. */
  typed?: string;
  /** The checker could not settle it; the student compared and marked it. */
  selfMarked?: boolean;
};

export default function AnswerPrompt({
  variant,
  mode,
  outcome,
  onCommit,
  autoFocus = false,
}: {
  variant: { id: string; options: string[]; correctIndex: number };
  mode: AnswerMode;
  /** Null until the student commits; set by the parent to lock and paint. */
  outcome: AnswerOutcome | null;
  onCommit: (outcome: AnswerOutcome) => void;
  autoFocus?: boolean;
}) {
  const { lang } = useLang();
  return mode === "numeric" ? (
    <NumericPrompt variant={variant} outcome={outcome} onCommit={onCommit} autoFocus={autoFocus} />
  ) : (
    <WritePrompt variant={variant} outcome={outcome} onCommit={onCommit} autoFocus={autoFocus} mn={lang === "mn"} />
  );
}

// ---------------------------------------------------------------------------
// Typed answers
// ---------------------------------------------------------------------------

function NumericPrompt({
  variant,
  outcome,
  onCommit,
  autoFocus,
}: {
  variant: { options: string[]; correctIndex: number };
  outcome: AnswerOutcome | null;
  onCommit: (outcome: AnswerOutcome) => void;
  autoFocus?: boolean;
}) {
  const { lang } = useLang();
  const mn = lang === "mn";
  const [text, setText] = useState("");
  const [unreadable, setUnreadable] = useState(false);
  const inputRef = useRef<HTMLInputElement>(null);
  const answered = outcome !== null;
  const correctAnswer = variant.options[variant.correctIndex] ?? "";

  function submit() {
    if (answered || text.trim() === "") return;
    const verdict = checkVariantNumber(text, variant);
    if (verdict === "unparsed") {
      // Not a miss — the student was unclear, not wrong. Let them restate it.
      setUnreadable(true);
      inputRef.current?.focus();
      return;
    }
    setUnreadable(false);
    onCommit({ correct: verdict === "correct", revealed: false, picked: matchTypedOption(text, variant.options), typed: text });
  }

  const ring = !answered
    ? "var(--line)"
    : outcome.revealed
      ? "var(--line)"
      : outcome.correct
        ? "#3fb27f"
        : "rgba(215,80,63,0.5)";

  return (
    <div className="mt-3">
      <div className="flex items-center gap-2 flex-wrap">
        <div className="relative">
          <input
            ref={inputRef}
            type="text"
            inputMode="text"
            autoComplete="off"
            autoCorrect="off"
            autoCapitalize="off"
            spellCheck={false}
            autoFocus={autoFocus}
            value={text}
            disabled={answered}
            placeholder={chrome("Your answer", lang)}
            aria-label={chrome("Your answer", lang)}
            onChange={(e) => {
              setText(e.target.value);
              setUnreadable(false);
            }}
            onKeyDown={(e) => {
              if (e.key === "Enter") {
                e.preventDefault();
                submit();
              }
            }}
            className="rounded-lg px-3 py-2 text-[15px] outline-none"
            style={{
              background: answered ? "var(--bg-1)" : "var(--bg-2)",
              border: `1.5px solid ${ring}`,
              color: "var(--fg)",
              width: 168,
              opacity: answered ? 0.75 : 1,
            }}
          />
        </div>

        {!answered ? (
          // Shown only once there is something to check: an always-on Check
          // button beside an empty box read as a nag (Khas, Nov 2026).
          text.trim() !== "" && (
            <button
              type="button"
              onClick={submit}
              className="btn btn-primary gm-fade inline-flex items-center gap-1.5 text-[13px]"
            >
              {mn ? "Шалгах" : "Check"}
              <CornerDownLeft className="h-3.5 w-3.5" />
            </button>
          )
        ) : (
          <Verdict outcome={outcome} mn={mn} />
        )}

        {!answered && (
          <GiveUpButton mn={mn} onGiveUp={() => onCommit({ correct: false, revealed: true })} />
        )}
      </div>

      {unreadable && !answered && (
        <p className="mt-1.5 text-[11.5px]" style={{ color: "#c05a49" }}>
          {mn ? (
            <>
              Энэ тоо шиг уншигдахгүй байна — 12, -2.5 эсвэл 3/4 гэх мэтээр бич.
              Энэ оролдлогод тооцогдоогүй.
            </>
          ) : (
            <>
          That doesn&apos;t read as a number — try something like 12, -2.5 or 3/4.
          This didn&apos;t count as an attempt.
            </>
          )}
        </p>
      )}
    </div>
  );
}

// ---------------------------------------------------------------------------
// Written answers: expressions, equations, points, words
// ---------------------------------------------------------------------------

const KEYS = ["√", "π", "²", "^", "/", "±", "≤", "≥", "°", "∞"];

function WritePrompt({
  variant,
  outcome,
  onCommit,
  autoFocus,
  mn,
}: {
  variant: { options: string[]; correctIndex: number };
  outcome: AnswerOutcome | null;
  onCommit: (outcome: AnswerOutcome) => void;
  autoFocus?: boolean;
  mn: boolean;
}) {
  const { lang } = useLang();
  const [line, setText] = useState("");
  const [compare, setCompare] = useState<{ sameValue: boolean } | null>(null);
  const inputRef = useRef<HTMLInputElement>(null);
  const answered = outcome !== null;
  const locked = answered || compare !== null;
  const answer = variant.options[variant.correctIndex] ?? "";
  const inWords = wordy(answer);
  // A matrix is written entry by entry, in a grid of its own size.
  const size = matrixCells(answer);
  const cols = size?.[0].length ?? 0;
  const [cells, setCells] = useState<string[]>(() => size?.flat().map(() => "") ?? []);
  const cellRefs = useRef<(HTMLInputElement | null)[]>([]);
  const lastCell = useRef(0);
  const text = !size
    ? line
    : cells.some((c) => c.trim() === "")
      ? ""
      : `[${size.map((_, r) => cells.slice(r * cols, (r + 1) * cols).map((c) => c.trim().replace(/,/g, ".")).join(", ")).join("; ")}]`;

  function submit() {
    if (locked || text.trim() === "") return;
    const v = checkWritten(text, variant);
    if (v.kind === "compare") return setCompare({ sameValue: v.sameValue });
    const correct = v.kind === "correct";
    onCommit({ correct, revealed: false, typed: text, picked: correct ? variant.correctIndex : matchWritten(text, variant.options) });
  }

  function insert(key: string) {
    const el = size ? cellRefs.current[lastCell.current] : inputRef.current;
    const was = size ? cells[lastCell.current] : line;
    const from = el?.selectionStart ?? was.length;
    const to = el?.selectionEnd ?? from;
    const now = was.slice(0, from) + key + was.slice(to);
    if (size) setCells(cells.map((c, i) => (i === lastCell.current ? now : c)));
    else setText(now);
    requestAnimationFrame(() => {
      el?.focus();
      el?.setSelectionRange(from + key.length, from + key.length);
    });
  }

  const ring = !answered || outcome.revealed ? "var(--line)" : outcome.correct ? "#3fb27f" : "rgba(215,80,63,0.5)";

  return (
    <div className="mt-3">
      <div className="flex items-center gap-2 flex-wrap">
        {size ? (
          <div
            className="inline-grid gap-1.5 rounded-xl px-2.5 py-2"
            role="group"
            aria-label={mn ? "Матрицын элементүүд" : "Matrix entries"}
            style={{ gridTemplateColumns: `repeat(${cols}, minmax(0, 60px))`, borderLeft: `2px solid ${ring}`, borderRight: `2px solid ${ring}` }}
          >
            {cells.map((cell, i) => {
              const at = `${Math.floor(i / cols) + 1}, ${(i % cols) + 1}`;
              return (
                <input
                  key={i}
                  ref={(el) => { cellRefs.current[i] = el; }}
                  type="text"
                  autoComplete="off"
                  autoCorrect="off"
                  autoCapitalize="off"
                  spellCheck={false}
                  autoFocus={autoFocus && i === 0}
                  value={cell}
                  disabled={locked}
                  aria-label={mn ? `Мөр, багана: ${at}` : `Row, column: ${at}`}
                  onFocus={() => { lastCell.current = i; }}
                  onChange={(e) => setCells(cells.map((c, j) => (j === i ? e.target.value : c)))}
                  onKeyDown={(e) => {
                    if (e.key !== "Enter") return;
                    e.preventDefault();
                    const empty = cells.findIndex((c) => c.trim() === "");
                    if (empty < 0) submit();
                    else cellRefs.current[empty]?.focus();
                  }}
                  className="w-full rounded-md px-1 py-1.5 text-center text-[15px] outline-none"
                  style={{ background: locked ? "var(--bg-1)" : "var(--bg-2)", border: "1px solid var(--line)", color: "var(--fg)" }}
                />
              );
            })}
          </div>
        ) : (
        <input
          ref={inputRef}
          type="text"
          autoComplete="off"
          autoCorrect="off"
          autoCapitalize="off"
          spellCheck={false}
          autoFocus={autoFocus}
          value={text}
          disabled={locked}
          placeholder={chrome("Your answer", lang)}
          aria-label={chrome("Your answer", lang)}
          onChange={(e) => setText(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === "Enter") {
              e.preventDefault();
              submit();
            }
          }}
          className="rounded-lg px-3 py-2 text-[15px] outline-none"
          style={{
            background: locked ? "var(--bg-1)" : "var(--bg-2)",
            border: `1.5px solid ${ring}`,
            color: "var(--fg)",
            width: 300,
            maxWidth: "100%",
          }}
        />
        )}
        {!locked && text.trim() !== "" && (
          <button type="button" onClick={submit} className="btn btn-primary gm-fade inline-flex items-center gap-1.5 text-[13px]">
            {mn ? "Шалгах" : "Check"}
            <CornerDownLeft className="h-3.5 w-3.5" />
          </button>
        )}
        {answered && <Verdict outcome={outcome} mn={mn} />}
        {!locked && <GiveUpButton mn={mn} onGiveUp={() => onCommit({ correct: false, revealed: true })} />}
      </div>

      {!locked && (size || !inWords) && (
        <div className="mt-2 flex flex-wrap gap-1" role="group" aria-label={mn ? "Математик тэмдэг" : "Maths symbols"}>
          {(size ? ["√", "/"] : KEYS).map((k) => (
            <button
              key={k}
              type="button"
              // Keep the caret where it is: the key goes in at that point.
              onMouseDown={(e) => e.preventDefault()}
              onClick={() => insert(k)}
              className="gm-press grid h-8 min-w-[28px] place-items-center rounded-md px-1.5 text-[14px]"
              style={{ background: "var(--bg-1)", border: "1px solid var(--line)", color: "var(--fg-1)" }}
            >
              {k}
            </button>
          ))}
        </div>
      )}

      {compare && !answered && (
        <div className="gm-fade mt-3 rounded-lg px-3.5 py-3" style={{ background: "var(--bg-1)", border: "1px solid var(--line)" }}>
          <p className="text-[13px]" style={{ color: "var(--fg-2)" }}>
            {compare.sameValue
              ? mn
                ? "Утга нь тэнцүү, харин хэлбэр нь өөр байна. Бодлогод шаардсан хэлбэрт оруулсан уу?"
                : "The value matches, but the form is different. Is yours in the form the problem asks for?"
              : mn
                ? "Хариугаа зөв хариутай харьцуулаарай."
                : "Compare your answer with this one."}
          </p>
          <p className="mt-1.5" style={{ fontSize: 16, color: "var(--fg)" }}>
            <MathText text={answer} />
          </p>
          <div className="mt-2.5 flex flex-wrap gap-2">
            <button type="button" className="btn btn-line text-[13px]" onClick={() => onCommit({ correct: true, revealed: false, typed: text, selfMarked: true })}>
              <Check className="h-3.5 w-3.5" /> {mn ? "Миний хариу зөв" : "Mine is right"}
            </button>
            <button type="button" className="btn btn-line text-[13px]" onClick={() => onCommit({ correct: false, revealed: false, typed: text, selfMarked: true })}>
              <X className="h-3.5 w-3.5" /> {mn ? "Миний хариу буруу" : "Mine is not"}
            </button>
          </div>
        </div>
      )}
    </div>
  );
}

// ---------------------------------------------------------------------------
// Shared bits
// ---------------------------------------------------------------------------

function Verdict({ outcome, mn }: { outcome: AnswerOutcome; mn: boolean }) {
  if (outcome.revealed) {
    return (
      <span
        className="inline-flex items-center gap-1.5 rounded-full px-3 py-1 text-[12.5px]"
        style={{ background: "var(--bg-2)", border: "1px solid var(--line)", color: "var(--fg-2)" }}
      >
        <Eye className="h-3.5 w-3.5" /> {mn ? "Харсан — алдаанд тооцогдсон" : "Revealed — counted as a miss"}
      </span>
    );
  }
  return outcome.correct ? (
    <span
      className="inline-flex items-center gap-1.5 rounded-full px-3 py-1 text-[12.5px] font-medium"
      style={{ background: "rgba(63,178,127,0.12)", border: "1px solid rgba(63,178,127,0.45)", color: "#2f9868" }}
    >
      <Check className="h-3.5 w-3.5" /> {mn ? "Зөв" : "Correct"}
    </span>
  ) : (
    <span
      className="inline-flex items-center gap-1.5 rounded-full px-3 py-1 text-[12.5px] font-medium"
      style={{ background: "rgba(215,80,63,0.08)", border: "1px solid rgba(215,80,63,0.4)", color: "#c05a49" }}
    >
      <X className="h-3.5 w-3.5" /> {mn ? "Яг биш" : "Not quite"}
    </span>
  );
}

// Priced, not forbidden. A student who cannot start still needs a way
// through; making it cost a miss is what stops it being the default move.
//
// Pushed to the far edge (ml-auto) rather than sitting beside Check: the
// price only deters if the eye lands on Check first. Naming the cost in the
// label is the point — it is the difference between this and the "Show
// solution" button it replaces.
function GiveUpButton({ onGiveUp, mn }: { onGiveUp: () => void; mn: boolean }) {
  return (
    <button
      type="button"
      onClick={onGiveUp}
      className="ml-auto text-[11.5px]"
      style={{ color: "var(--fg-3)", textDecoration: "underline", textUnderlineOffset: 3 }}
    >
      {mn ? "Гацсан уу? Харуул — алдаанд тооцогдоно" : "Stuck? Show me — counts as a miss"}
    </button>
  );
}
