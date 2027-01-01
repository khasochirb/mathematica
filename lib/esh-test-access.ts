import { getPreviousYearTests, type TestInfo } from "@/lib/esh-questions";

/** Minutes for the whole ЭШ maths paper, both sections. */
export const ESH_MINUTES = 100;

/**
 * Whether a visitor must sign in to start this test. The first past paper is
 * open to everyone; the rest, and the practice tests, need a (free) account.
 */
export function eshTestNeedsAccount(test: TestInfo): boolean {
  return test.isPracticeSet || test.key !== getPreviousYearTests()[0]?.key;
}

/** The list a test belongs to; every exit from the test leads back there. */
export const eshTestListHref = (test?: TestInfo) =>
  test ? `/practice/esh/test?type=${test.isPracticeSet ? "practice" : "previous"}` : "/practice/esh/test";
