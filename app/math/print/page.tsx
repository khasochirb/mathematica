import { notFound } from "next/navigation";
import { Arimo, Tinos } from "next/font/google";
import QRCode from "qrcode";
import PrintSheet from "@/components/pdf/PrintSheet";
import { printCss } from "@/lib/pdf/print-css";
import { canonicalQuery, parsePdfOptions } from "@/lib/pdf/options";
import { buildSheet, usesNamedPages } from "@/lib/pdf/sheet";
import { verifyPrint } from "@/lib/pdf/token";

// The printable worksheet. Not a page anyone browses to: POST /api/pdf signs
// a URL to it, and headless Chromium (or, in the fallback, the student's own
// browser) opens that URL. Without a valid, unexpired token it is a 404, so
// it is never a way round the sign-in wall. docs/pdf-export.md has the flow.

export const dynamic = "force-dynamic";
export const metadata = { robots: { index: false, follow: false } };

// Embedded, never a system font: the server's Chromium has no fonts of its
// own, and Mongolian needs full Cyrillic (Ө ө Ү ү) in body text and in the
// running header and footer.
// The faces match the tutoring booklets Khas uses as the reference: a Times
// face for text (Tinos) and a Helvetica face for headings (Arimo). Math is
// KaTeX, whose fonts are already Computer Modern, as in those booklets.
const heading = Arimo({
  subsets: ["latin", "cyrillic"],
  weight: ["400", "700"],
  display: "block",
});
const text = Tinos({
  subsets: ["latin", "cyrillic"],
  weight: ["400", "700"],
  style: ["normal", "italic"],
  display: "block",
});

const SITE = "https://www.mongolpotential.com";

export default async function PrintPage({ searchParams }: { searchParams: Record<string, string | string[] | undefined> }) {
  const flat: Record<string, string> = {};
  for (const [k, v] of Object.entries(searchParams)) if (typeof v === "string") flat[k] = v;
  const opts = parsePdfOptions(flat);
  if (!opts || !verifyPrint(canonicalQuery(opts), flat.t)) notFound();
  const sheet = buildSheet(opts);
  if (!sheet) notFound();

  const solutionsUrl = `${SITE}${sheet.solutionsPath}`;
  const qrSvg = await QRCode.toString(solutionsUrl, { type: "svg", margin: 0, errorCorrectionLevel: "M" });
  const named = usesNamedPages(sheet);
  const css = printCss(sheet, { sans: heading.style.fontFamily, serif: text.style.fontFamily }, named);

  return (
    <>
      <style dangerouslySetInnerHTML={{ __html: css }} />
      <PrintSheet
        sheet={sheet}
        answers={opts.answers === "key"}
        space={opts.space}
        nameLine={opts.nameLine}
        solutionsUrl={solutionsUrl}
        qrSvg={qrSvg}
        autoPrint={flat.print === "1"}
      />
    </>
  );
}
