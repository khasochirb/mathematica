import { notFound } from "next/navigation";
import { Arimo, Tinos } from "next/font/google";
import localFont from "next/font/local";
import QRCode from "qrcode";
import PrintSheet from "@/components/pdf/PrintSheet";
import { printCss } from "@/lib/pdf/print-css";
import { canonicalQuery, parsePdfOptions } from "@/lib/pdf/options";
import { usesNamedPages } from "@/lib/pdf/named-pages";
import { buildSheet } from "@/lib/pdf/sheet";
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
// The faces ARE those of the booklets Khas gave as the reference: Nimbus
// Roman for text, Nimbus Sans for headings (assets/fonts/nimbus). Maths is
// KaTeX, whose fonts are already Computer Modern, as in those booklets. Tinos
// and Arimo stand behind them for the few signs Nimbus lacks (₮, △).
const nimbusSans = localFont({
  src: [
    { path: "../../../assets/fonts/nimbus/NimbusSans-Regular.otf", weight: "400" },
    { path: "../../../assets/fonts/nimbus/NimbusSans-Bold.otf", weight: "700" },
    { path: "../../../assets/fonts/nimbus/NimbusSans-Italic.otf", weight: "400", style: "italic" },
  ],
  display: "block",
  adjustFontFallback: false,
});
const nimbusRoman = localFont({
  src: [
    { path: "../../../assets/fonts/nimbus/NimbusRoman-Regular.otf", weight: "400" },
    { path: "../../../assets/fonts/nimbus/NimbusRoman-Bold.otf", weight: "700" },
    { path: "../../../assets/fonts/nimbus/NimbusRoman-Italic.otf", weight: "400", style: "italic" },
  ],
  display: "block",
  adjustFontFallback: false,
});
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
// IB and ЭШ papers set maths in a Times-like face. Only letters and digits are taken from Nimbus
// here; every sign (primes, relations, radicals) stays KaTeX's own.
const ibMath = localFont({
  src: [
    { path: "../../../assets/fonts/nimbus/NimbusRoman-Regular.otf", weight: "400" },
    { path: "../../../assets/fonts/nimbus/NimbusRoman-Italic.otf", weight: "400", style: "italic" },
  ],
  display: "block",
  adjustFontFallback: false,
  declarations: [{ prop: "unicode-range", value: "U+30-39, U+41-5A, U+61-7A" }],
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
  const css = printCss(sheet, {
    sans: `${nimbusSans.style.fontFamily}, ${heading.style.fontFamily}`,
    math: ibMath.style.fontFamily,
    serif: `${nimbusRoman.style.fontFamily}, ${text.style.fontFamily}`,
  }, named);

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
