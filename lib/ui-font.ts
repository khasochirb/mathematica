import localFont from "next/font/local";

// The signs Google's Inter leaves out (→ ≈ √ ≤ ₮ and the like), cut from the
// same typeface, so that no device draws them in a font of its own. Comes
// before Inter in every stack and answers only for these characters.
export const interSymbols = localFont({
  src: "../assets/fonts/inter/InterSymbols.woff2",
  weight: "100 900",
  variable: "--font-inter-symbols",
  display: "swap",
  preload: false,
  adjustFontFallback: false,
  declarations: [
    {
      prop: "unicode-range",
      value:
        "U+2E3, U+391-3A1, U+3A3-3C9, U+2070-2071, U+2074-208E, U+2090-209C, U+20AE, U+2113, U+2150-215E, U+2190-2199, U+21D2, U+221A, U+221E, U+222B, U+2248, U+2260, U+2264-2265, U+25B2-25B3, U+25BC, U+25CF, U+2713",
    },
  ],
});
