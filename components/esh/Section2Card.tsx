"use client";

import { useCallback, useMemo } from "react";
import EshFigure from "./EshFigure";
import { PartText, QuestionText, Solution } from "@/components/test/TestKit";
import type { Section2Item, Slot } from "@/lib/esh-section2";
import { parseSlotLabel } from "@/lib/esh-section2";

// Renders one Section 2 subproblem in the official EYSH answer-sheet
// format:
//
//   - Top: the formula. Each `[label]` placeholder renders as
//     `\boxed{<varPart>}` so the unknown variables appear inside visible
//     KaTeX-typeset rectangles. Pure visual; no inputs in the formula.
//   - Bottom: an "answer panel" — a grid of small labeled inputs. ONE
//     input per individual variable letter. Multi-letter slots like
//     `ab` (answer "12") split into separate inputs for `a` and `b`;
//     each takes one digit. Literal-prefix slots like `1e` (answer "10")
//     show only the variable portion (`e`) in the panel — the literal
//     `1` stays in the formula's `\boxed{}` group context.
//
// This mirrors the printed EYSH paper: students read a formula with
// boxed variables and fill answers in a separate alphabetic grid.
//
// Parent contract: `answers` is keyed by slot.label and holds the
// reconstructed full answer string (prefix + per-letter digits).
// `onAnswerChange(label, value)` fires with the full reconstructed slot
// answer on every keystroke. Empty letter positions in the middle of a
// multi-letter slot are stored as a space (sentinel) so positional
// integrity survives partial fills; trailing empties are trimmed.

interface Section2CardProps {
  item: Section2Item;
  answers: Record<string, string>;
  onAnswerChange: (label: string, value: string) => void;
  review?: boolean;
  showContext?: boolean;
}

interface LetterCell {
  slotLabel: string;
  letter: string; // single variable letter shown above the input
  letterIdxInVarPart: number; // 0-based position within the slot's varPart
  prefix: string; // slot's literal prefix, used when reassembling the full answer
}

function transformInstructionForRender(text: string): string {
  return text.replace(/\[([A-Za-z0-9]+)\]/g, (_match, label: string) => {
    const { prefix, varPart } = parseSlotLabel(label);
    if (prefix.length > 0) {
      // Literal-prefix: render the prefix as plain math text BEFORE
      // the box, so it reads as "1▢" (the "1" outside, only "e" boxed).
      return `${prefix}\\boxed{${varPart}}`;
    }
    return `\\boxed{${varPart}}`;
  });
}

function decomposeLetters(slots: Slot[]): LetterCell[] {
  const cells: LetterCell[] = [];
  for (const slot of slots) {
    const { prefix, varPart } = parseSlotLabel(slot.label);
    for (let i = 0; i < varPart.length; i++) {
      cells.push({
        slotLabel: slot.label,
        letter: varPart[i],
        letterIdxInVarPart: i,
        prefix,
      });
    }
  }
  return cells;
}

// Read the current digit at a specific letter position from the parent's
// stored slot answer. Empty positions (or the space sentinel) read as "".
function getLetterDigit(cell: LetterCell, slotAnswer: string): string {
  const varValue = slotAnswer.slice(cell.prefix.length);
  const ch = varValue[cell.letterIdxInVarPart];
  return ch && ch !== " " ? ch : "";
}

// Reassemble a slot's answer from per-letter digits. Empty middle
// positions become " " so positional integrity is preserved when only
// some letters are filled. Trailing empties are trimmed for cleanliness.
function assembleSlotAnswer(slot: Slot, letters: string[]): string {
  const { prefix } = parseSlotLabel(slot.label);
  const padded = letters.map((l) => (l ? l : " ")).join("");
  const trimmed = padded.replace(/ +$/, "");
  return prefix + trimmed;
}

export default function Section2Card({
  item,
  answers,
  onAnswerChange,
  review = false,
  showContext = false,
}: Section2CardProps) {
  const transformedInstruction = useMemo(
    () => transformInstructionForRender(item.instruction),
    [item.instruction],
  );
  const letterCells = useMemo(
    () => decomposeLetters(item.slots),
    [item.slots],
  );

  const handleLetterChange = useCallback(
    (cell: LetterCell, newDigit: string) => {
      const slot = item.slots.find((s) => s.label === cell.slotLabel);
      if (!slot) return;
      const slotAnswer = answers[cell.slotLabel] ?? "";
      const slotCells = letterCells
        .filter((c) => c.slotLabel === cell.slotLabel)
        .sort((a, b) => a.letterIdxInVarPart - b.letterIdxInVarPart);
      const letters = slotCells.map((c) =>
        c.letterIdxInVarPart === cell.letterIdxInVarPart
          ? newDigit
          : getLetterDigit(c, slotAnswer),
      );
      onAnswerChange(slot.label, assembleSlotAnswer(slot, letters));
    },
    [item.slots, answers, onAnswerChange, letterCells],
  );

  return (
    <div data-source={item.source}>
      {/* Once per problem: the figure and the shared text, above part (1). */}
      {showContext && item.figure && (
        <div className="mb-3">
          <EshFigure {...item.figure} />
        </div>
      )}
      {showContext && item.context && <QuestionText text={item.context} className="mb-4" />}

      <PartText label={String(item.subproblem)} body={transformedInstruction} marks={item.points} />

      {/* Answer panel: one box per variable letter, as on the answer sheet. */}
      <div className="flex flex-wrap gap-2.5 mt-4 pl-9">
        {letterCells.map((cell) => {
          const value = getLetterDigit(cell, answers[cell.slotLabel] ?? "");
          const right = item.slots.find((s) => s.label === cell.slotLabel)?.answer[cell.prefix.length + cell.letterIdxInVarPart] ?? "";
          const ok = value === right;
          return (
            <label key={`${cell.slotLabel}:${cell.letterIdxInVarPart}`} className="esh-s2-letter-cell">
              <span className="esh-s2-letter-label">{cell.letter}</span>
              <input
                type="text"
                inputMode="numeric"
                pattern="\d"
                maxLength={1}
                value={value}
                onChange={(e) => handleLetterChange(cell, e.target.value.replace(/\D/g, "").slice(0, 1))}
                readOnly={review}
                tabIndex={review ? -1 : undefined}
                autoComplete="off"
                className="esh-s2-letter-input"
                style={review ? { borderColor: ok ? "var(--accent)" : "var(--danger)" } : undefined}
              />
              {review && (
                <span className="tabular text-[13px]" style={{ color: ok ? "var(--accent)" : "var(--danger)", fontWeight: 600 }}>
                  {ok ? "✓" : right}
                </span>
              )}
            </label>
          );
        })}
      </div>
      {review && (
        <div className="pl-9">
          <Solution text={item.solution} />
        </div>
      )}
    </div>
  );
}
