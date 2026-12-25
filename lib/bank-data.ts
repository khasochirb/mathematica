// The problem-bank CORPUS — every topic's full variants, ~60 MB of JSON.
//
// SERVER-SIDE ONLY. Import this from server route pages (which pass one
// topic at a time to the client components as props) and from Node-side
// code (tests, harvesters). lib/bank-split.test.ts enforces the boundary;
// client code that only needs the topic LIST uses lib/bank-manifest.ts.
//
// Each bank is read from disk when first asked for (lib/bank-file.ts).

import { BANK_MN_SLUGS } from "@/lib/bank-data-mn";
import { readBank } from "@/lib/bank-file";
import type { BankTopic } from "@/lib/problem-bank";

// The /math course ladder, in display order. Grade slugs mirror the course
// paths (/math/6 ...); 9 and 12 are also the source pools for the exit exams.
const LADDER = [
  "algebra-1", "algebra-2", "geometry", "trigonometry", "solid-geometry", "prob-stats",
  "precalculus", "calculus", "vectors-matrices", "integrated-1", "integrated-2", "integrated-3",
  "2", "3", "4", "6", "7", "8", "10", "11", "9", "12",
];

export function getBankTopics(): BankTopic[] {
  return LADDER.map((slug) => readBank("problembank", slug));
}

export function getBankTopic(slug: string): BankTopic | null {
  return LADDER.includes(slug) ? readBank("problembank", slug) : null;
}

// Hub-owned banks. Deliberately NOT in LADDER: getBankTopics() is the /math
// course-ladder list (it feeds the General Math hub page, the ratings card,
// and placement wiring), while these belong to their exam hubs and follow
// the hub's own taxonomy — the four Digital SAT domains at /practice/sat/bank,
// the five IB syllabus topics per tier at /practice/ib/bank. Their mastery
// stores (mp-bank:sat:*, mp-bank:ib-*) are likewise scoped to the hub, not
// to "courses", in lib/data-erase.ts.
export function getSatBankTopic(): BankTopic {
  return readBank("problembank", "sat");
}

export type IbBankTier = "sl" | "hl";

export function getIbBankTopic(tier: IbBankTier): BankTopic {
  return readBank("problembank", tier === "sl" ? "ib-sl" : "ib-hl");
}

/**
 * The whole Mongolian mirror of a topic (every form, every variant), or null
 * when the topic has none. For server-side harvesters that pick a handful of
 * variants (lib/placement-course-bank.ts); pages that ship a topic to the
 * client use getBankTopicMn below, which trims the payload.
 */
export function getBankMirrorMn(slug: string): BankTopic | null {
  return BANK_MN_SLUGS.includes(slug) ? readBank("problembank-mn", slug) : null;
}

/**
 * The Mongolian mirror of a course-ladder topic, or null if no unit of it is
 * rewritten yet. With `unitId`, only that unit's forms travel (the page
 * already sends the English topic; sending a second full topic would double
 * the payload for nothing). Without it, forms are dropped entirely: the unit
 * list only needs titles. The client merges with localizeTopic().
 */
export function getBankTopicMn(slug: string, unitId?: string): BankTopic | null {
  const mn = getBankMirrorMn(slug);
  if (!mn) return null;
  return {
    ...mn,
    forms: unitId ? mn.forms.filter((f) => f.unit === unitId) : [],
  };
}
