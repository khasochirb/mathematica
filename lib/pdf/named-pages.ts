import type { Sheet } from "@/lib/pdf/sheet";

// Apart from sheet.ts because the print component runs in the browser too, and
// sheet.ts reads the banks and the exams.

/** Full tests (SAT test, IB paper, ЭШ paper) put each section on its own
 *  pages, with the section's name in the running header. Bank worksheets
 *  flow part into part, so they keep one page style. */
export function usesNamedPages(sheet: Sheet): boolean {
  return !!sheet.reference || !!sheet.ib || sheet.style === "esh";
}
