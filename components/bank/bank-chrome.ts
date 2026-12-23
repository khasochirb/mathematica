// Where a bank topic LIVES. The same three components (BankUnitList,
// BankBrowser, BankRunner) serve the /math course-ladder banks and the SAT
// hub's topic bank — only the surrounding chrome differs: base URLs, the
// breadcrumb label, and whether there is a course to send the student back
// to. Kept as plain data (no functions) so server route pages can pass it
// straight into the client components.

import type { BankTopic } from "@/lib/problem-bank";

export type BankChrome = {
  /** This topic's unit-list page; unit pages hang off it as `${topicBase}/${unitId}`. */
  topicBase: string;
  /** Where the unit list's back arrow goes (the bank hub, or the SAT hub). */
  backHref: string;
  /** Breadcrumb prefix: "Problem Bank" / "SAT Math · Topic practice". */
  eyebrow: string;
  /** Mongolian breadcrumb prefix, shown on mn pages when set (English otherwise). */
  eyebrowMn?: string;
  /** The companion course; unit lesson links are `${courseHref}/${unitId}`. null = no course yet, hide those links. */
  courseHref: string | null;
};

export function defaultBankChrome(topic: { slug: string }): BankChrome {
  return {
    topicBase: `/math/problem-bank/${topic.slug}`,
    backHref: "/math/problem-bank",
    eyebrow: "Problem Bank",
    eyebrowMn: "Бодлогын сан",
    courseHref: `/math/${topic.slug}`,
  };
}

// LEVEL_LABELS (lib/problem-bank) is English-only; the bank screens read
// level names through this so mn pages get «түвшин». The number stands
// alone (no suffix glued to it).
const LEVEL_LABELS_MN: Record<number, string> = {
  1: "Түвшин 1 · Суурь",
  2: "Түвшин 2 · Стандарт",
  3: "Түвшин 3 · Шалгалт",
};

export function levelLabel(level: number, en: Record<number, string>, mn: boolean): string {
  return mn ? LEVEL_LABELS_MN[level] ?? en[level] : en[level];
}

// The SAT bank's unit ids equal the SAT course's domain slugs
// (lib/sat-course.ts), so each bank unit's lesson link lands on the matching
// domain course page.
export const SAT_BANK_CHROME: BankChrome = {
  topicBase: "/practice/sat/bank",
  backHref: "/practice/sat",
  eyebrow: "Problem bank",
  eyebrowMn: "Бодлогын сан",
  courseHref: "/practice/sat/learn",
};

// The IB bank has one topic per tier, mirroring the live courses; bank unit
// ids equal the course unit slugs, so lesson links land on the right unit.
export const IB_BANK_CHROME: Record<"sl" | "hl", BankChrome> = {
  sl: {
    topicBase: "/practice/ib/bank/sl",
    backHref: "/practice/ib/bank",
    eyebrow: "Problem bank",
    eyebrowMn: "Бодлогын сан",
    courseHref: "/math/ib-sl",
  },
  hl: {
    topicBase: "/practice/ib/bank/hl",
    backHref: "/practice/ib/bank",
    eyebrow: "Problem bank",
    eyebrowMn: "Бодлогын сан",
    courseHref: "/math/ib-hl",
  },
};
