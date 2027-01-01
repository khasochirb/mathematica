import localFont from "next/font/local";

// The text face of practice problems, on screen and on paper: Nimbus Roman,
// the face of the booklets Khas gave as the model (Dec 2026). The maths beside
// it is KaTeX's Computer Modern, as in those booklets. Licence and source:
// assets/fonts/nimbus/README.md.
export const bookFont = localFont({
  src: [
    { path: "../assets/fonts/nimbus/NimbusRoman-Regular.otf", weight: "400", style: "normal" },
    { path: "../assets/fonts/nimbus/NimbusRoman-Italic.otf", weight: "400", style: "italic" },
    { path: "../assets/fonts/nimbus/NimbusRoman-Bold.otf", weight: "700", style: "normal" },
  ],
  variable: "--font-book",
  display: "swap",
  preload: false,
  fallback: ["Times New Roman", "Times", "serif"],
});
