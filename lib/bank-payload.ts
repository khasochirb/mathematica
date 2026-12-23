// WHAT A BANK PAGE SENDS TO THE BROWSER.
//
// A course's bank is 1 to 6 MB. Every bank page used to send all of it, even
// the unit list, which shows titles and counts. Each function here cuts a
// topic down to what one page needs. Pages call them on the server.
//
// Client-safe: no corpus import.

import type { BankForm, BankProgress, BankTopic, BankVariant } from "@/lib/problem-bank";
import { bankSize, unitForms } from "@/lib/problem-bank";
import { pickSheets } from "@/lib/worksheet";

export type OutlineUnit = {
  id: string;
  title: string;
  blurb?: string;
  titleMn?: string;
  blurbMn?: string;
  problems: number;
  /** Enough to count the types a student has mastered. */
  formIds: string[];
};

/** The unit list page: names and counts, no problems. */
export type BankOutline = {
  slug: string;
  title: string;
  titleMn?: string;
  problems: number;
  units: OutlineUnit[];
};

export function bankOutline(topic: BankTopic, mn?: BankTopic | null): BankOutline {
  const mnUnits = new Map((mn?.units ?? []).map((u) => [u.id, u]));
  return {
    slug: topic.slug,
    title: topic.title,
    titleMn: mn?.title || undefined,
    problems: bankSize(topic),
    units: topic.units.map((u) => {
      const forms = unitForms(topic, u.id);
      const m = mnUnits.get(u.id);
      return {
        id: u.id,
        title: u.title,
        blurb: u.blurb,
        titleMn: m?.title,
        blurbMn: m?.blurb,
        problems: forms.reduce((n, f) => n + f.variants.length, 0),
        formIds: forms.map((f) => f.id),
      };
    }),
  };
}

export function outlineMastered(unit: OutlineUnit, progress: BankProgress): number {
  return unit.formIds.filter((id) => progress.forms[id]?.mastered).length;
}

/** One unit's problems. The other units keep their names (for "Unit 3 of 7"). */
export function unitTopic<T extends BankTopic | null>(topic: T, unitId: string): T {
  if (!topic) return topic;
  return {
    ...topic,
    units: topic.units.map(({ mastery, ...u }) => (u.id === unitId && mastery ? { ...u, mastery } : u)),
    forms: unitForms(topic, unitId),
  };
}

/** Without what the exercise list never shows: tutoring steps and metadata. */
export function slimTopic<T extends BankTopic | null>(topic: T): T {
  if (!topic) return topic;
  return { ...topic, forms: topic.forms.map(slimForm) };
}

function slimForm({ method: _method, ...f }: BankForm): BankForm {
  return { ...f, variants: f.variants.map(slimVariant) };
}

function slimVariant({ id, statement, options, correctIndex, explanation, geoFigure, figure, answerFormat, modelAnswer, difficulty, type, kind }: BankVariant): BankVariant {
  return { id, statement, options, correctIndex, explanation, geoFigure, figure, answerFormat, modelAnswer, difficulty, type, kind };
}

export const MIXED_COUNTS = [20, 40, 60];
/** Similar problems sent along with each one, where a type is not split into kinds. */
const SIMILAR = 6;

export type MixedSet = {
  topic: BankTopic;
  topicMn: BankTopic | null;
  /** In order: which form (index into topic.forms) and which of its problems. */
  picks: { form: number; variantId: string }[];
};

/**
 * One mixed practice set: the picked problems, plus the ones the "similar
 * problem" button can swap in. Null when the units cannot fill the count.
 */
export function mixedSet(topic: BankTopic, mn: BankTopic | null, unitIds: string[], count: number, seed: number): MixedSet | null {
  const picks = pickSheets(topic, unitIds, count, 1, seed)?.[0];
  if (!picks) return null;
  const forms: BankForm[] = [];
  for (const p of picks) if (!forms.includes(p.form)) forms.push(p.form);
  const keep = forms.map((form) => {
    const keepIds = new Set<number>();
    for (const p of picks) {
      if (p.form !== form) continue;
      keepIds.add(p.vi);
      const kind = form.variants[p.vi].kind;
      const others = form.variants.map((_, i) => i).filter((i) => i !== p.vi);
      // Written by kind: a similar problem is one of the same kind. Otherwise
      // its nearest neighbours, which are also the nearest in difficulty.
      const near = kind
        ? others.filter((i) => form.variants[i].kind === kind)
        : others.sort((a, b) => Math.abs(a - p.vi) - Math.abs(b - p.vi)).slice(0, SIMILAR);
      for (const i of near) keepIds.add(i);
    }
    return { ...form, variants: form.variants.filter((_, i) => keepIds.has(i)) };
  });
  const bare = (t: BankTopic) => ({ ...t, units: t.units.map(({ mastery: _mastery, ...u }) => u) });
  return {
    topic: { ...bare(topic), forms: keep.map(slimForm) },
    topicMn: mn && {
      ...bare(mn),
      forms: keep.flatMap((k) => {
        const m = mn.forms.find((f) => f.unit === k.unit && f.id === k.id);
        const ids = new Set(k.variants.map((v) => v.id));
        return m ? [slimForm({ ...m, variants: m.variants.filter((v) => ids.has(v.id)) })] : [];
      }),
    },
    picks: picks.map((p) => ({ form: forms.indexOf(p.form), variantId: p.form.variants[p.vi].id })),
  };
}
