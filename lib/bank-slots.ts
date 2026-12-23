// How a unit's problem bank is laid out: lettered parts, each one kind of
// problem, numbered A1, A2, B1… Shared by the unit page
// (components/bank/BankBrowser.tsx) and the PDF (lib/pdf/sheet.ts), so the
// "A7" a printed answer key names is the site's A7.

import { type BankForm, type BankTopic, unitForms } from "@/lib/problem-bank";

export type BankPart = {
  letter: string;
  form: BankForm;
  /** Variant indices in the order they are listed: A1 is order[0]. */
  order: number[];
  /** Different kinds of problem in the part, when it is authored by kind. */
  kinds?: number;
};

// Deterministic (SSR-safe) but well-spread pick: stride through the variant
// pool with a step co-prime to its size, so neighbours on the page come from
// different parameter neighborhoods instead of v01, v02, v03…
export function spreadIndex(round: number, n: number): number {
  const stride = n % 13 === 0 ? (n % 11 === 0 ? 7 : 11) : 13;
  return (round * stride) % n;
}

export const partLetter = (i: number) => String.fromCharCode(65 + i);

const partRank = (f: BankForm) => (f.part === "Challenge" ? "~" : f.part ?? "");

/** A unit's parts, easier kinds first; authored parts keep their own order. */
export function bankParts(topic: BankTopic, unitId: string): BankPart[] {
  const forms = unitForms(topic, unitId);
  const authored = forms.length > 0 && forms.every((f) => !!f.part);
  return [...forms]
    .sort((a, b) => (authored ? (partRank(a) < partRank(b) ? -1 : 1) : a.level - b.level))
    .map((form, i) => ({
      letter: partLetter(i),
      form,
      kinds: form.variants[0]?.kind ? new Set(form.variants.map((v) => v.kind)).size : undefined,
      // An authored part climbs from its first problem to its last.
      order: form.variants.map((_, k) => (form.part ? k : spreadIndex(k, form.variants.length))),
    }));
}
