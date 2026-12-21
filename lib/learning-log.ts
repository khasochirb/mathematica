"use client";

// Browser half of the learning-data log: report one submitted bank answer to
// POST /api/attempt. Fire and forget. Logging must never slow down, block or
// break practice, so every failure is swallowed. The server decides whether
// the answer was right (lib/learning-data.ts); this only says what happened.

import { fetchWithAuth, getMpToken } from "@/lib/api";

export type BankAttemptReport = {
  bank: string;
  unit: string;
  formId: string;
  variantId: string;
  answer: { picked?: number | null; typed?: string | null; revealed?: boolean; selfMarkedCorrect?: boolean | null };
  source: "practice" | "review" | "test";
  timeSpentMs?: number | null;
  hintsUsed?: number;
  viewedSolution?: boolean;
};

export function logBankAttempt(r: BankAttemptReport): void {
  if (typeof window === "undefined" || !getMpToken()) return; // signed out: nothing to attach it to
  try {
    void fetchWithAuth("/api/attempt", { method: "POST", body: JSON.stringify({ kind: "bank", ...r }), keepalive: true }).catch(
      () => undefined,
    );
  } catch {
    /* never let logging reach the student */
  }
}
