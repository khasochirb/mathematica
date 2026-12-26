// Print CSS for the worksheet (components/pdf/PrintSheet.tsx). One base, five
// designs on top, keyed by the .pp-<style> class on the root:
//   .pp-sat       Digital SAT booklet: Helvetica-style headings, Times-style
//                 body, navy part banners, black number tabs, answer boxes
//   .pp-standard  practice sheets and course exams: the same booklet look,
//                 one problem under another, an answer box at the right
//   .pp-bank      problem bank: lettered parts, two columns, 25-30 to a page
//   .pp-ib        IB exam paper: plain sans, [Maximum mark] headers, part
//                 marks in the right margin, dotted answer lines
//   .pp-esh       ЭШ booklet: Arial body, one question column with working
//                 space beside it, mirrored headers, a bubble answer sheet
//
// The running header and footer live in @page margin boxes, so they repeat
// on every page with no layout tricks. Full tests use named pages (one per
// section) so the header names the section the page belongs to.

import type { Sheet } from "./sheet";

function cssString(s: string): string {
  return `"${s.replace(/\\/g, "\\\\").replace(/"/g, '\\"').replace(/[\r\n]+/g, " ")}"`;
}

export function printCss(sheet: Sheet, fonts: { sans: string; serif: string; math: string }, named: boolean): string {
  const { sans, serif } = fonts;
  const mn = sheet.lang === "mn";
  const running =
    sheet.style === "sat"
      ? `${sheet.kicker} — ${sheet.title}`
      : sheet.style === "ib"
        ? [sheet.kicker, sheet.title, sheet.subtitle].filter(Boolean).join(" · ")
        : sheet.style === "esh"
          ? `Математик · ${sheet.subtitle}`
          : [sheet.kicker, sheet.title, sheet.facts?.slice(1).join(" · ")].filter(Boolean).join(" — ");
  const navy = "#22409a";
  // Text is the book face everywhere except the IB and ЭШ papers, which the
  // real ones set in Arial.
  const bodyFont = sheet.style === "ib" || sheet.style === "esh" ? sans : serif;
  const answersLabel = mn ? "Хариу" : "Answers";

  const sectionPages = named && sheet.style !== "ib" && !sheet.esh
    ? sheet.sections
        .map((s, i) => `@page s${i} { @top-right { content: ${cssString(s.label)}; } }`)
        .concat([
          `@page key { @top-right { content: ${cssString(answersLabel)}; } }`,
          `@page ref { @top-right { content: "Reference"; } }`,
          `@page sheet { @top-right { content: "Хариултын хуудас"; } }`,
        ])
        .join("\n")
    : "";

  // An IB paper: "– 3 –" centred at the top, the paper code at the right.
  const ibCode = sheet.ib ? `MP/${/analysis/.test(sheet.ib.course) ? "AA" : "AI"}${sheet.ib.level[0]}L/P${sheet.ib.paper}` : "";
  const margin = `font-family: ${sans}; font-size: 8.5pt; color: #333;`;

  const rule = "0.6pt solid #111";

  const ibPages =
    sheet.style === "ib"
      ? `@page {
          margin: 22mm 17mm 20mm 17mm;
          @top-left { content: none; border: 0; }
          @top-center { content: "– " counter(page) " –"; font-family: ${sans}; font-size: 10pt; color: #111; }
          @top-right { content: ${cssString(ibCode)}; border: 0; padding: 0; margin: 0; vertical-align: middle; }
          @bottom-center { content: none; }
        }
        @page :first { @top-center { content: none; } @top-right { content: none; } }`
      : "";

  // ЭШ: odd and even pages mirror each other, header and footer in italics.
  const eshPages = sheet.esh
    ? (["right", "left"] as const)
        .map((side) => {
          const [outer, inner] = side === "right" ? ["left", "right"] : ["right", "left"];
          const font = `font-family: ${sans}; font-size: 10pt; font-style: italic; color: #111;`;
          const head = `${font} vertical-align: bottom; padding-bottom: 0.6mm; margin-bottom: 4mm; border-bottom: ${rule};`;
          return `@page :${side} {
            margin: 23mm 19mm 22mm 19mm;
            @top-${outer} { content: "Математик"; ${head} }
            @top-${inner} { content: ${cssString(sheet.esh!.variant)}; ${head} }
            @bottom-${outer} { content: ${cssString(sheet.esh!.exam)}; ${font} }
            @bottom-center { content: counter(page); font-family: ${sans}; font-size: 10pt; color: #111; }
            @bottom-${inner} { content: "mongolpotential.com"; font-family: ${sans}; font-size: 7.5pt; color: #777; }
          }`;
        })
        .join("\n")
    : "";

  return `
    html, body { background: #fff !important; }
    body > header, body header:not(.pp-cover):not(.ib-cover):not(.esh-cover), body footer { display: none !important; }
    main { padding: 0 !important; }
    @page {
      size: A4;
      margin: 20mm 17mm 18mm 17mm;
      @top-left { content: ${cssString(running)}; ${margin} vertical-align: bottom; padding-bottom: 1.5mm; margin-bottom: 3mm; border-bottom: ${rule}; }
      @top-right { content: "Mongol Potential"; ${margin} vertical-align: bottom; padding-bottom: 1.5mm; margin-bottom: 3mm; border-bottom: ${rule}; }
      @bottom-center { content: counter(page); ${margin} }
      @bottom-right { content: "mongolpotential.com"; font-family: ${sans}; font-size: 7.5pt; color: #777; }
    }
    ${sheet.esh ? "" : "@page :first { @top-left { content: none; border: 0; } @top-right { content: none; border: 0; } }"}
    ${sectionPages}
    ${ibPages}
    ${eshPages}

    .mp-print {
      --fg: #111; --fg-1: #222; --fg-2: #444; --fg-3: #666;
      --bg: #fff; --bg-1: #f4f4f4; --bg-2: #eaeaea; --line: #bbb;
      --accent: #0a74da; --accent-wash: #e8f1fb; --accent-line: #9cc3ee;
      --navy: ${navy};
      font-family: ${bodyFont};
      /* The site's own faces are loaded Latin-only; inside the sheet every
         one of them (headings, figure labels) resolves to the embedded face. */
      --font-inter: ${sans}; --font-space-grotesk: ${sans}; --font-serif: ${serif}; --font-mono: ${sans};
      color: #111; background: #fff;
      font-size: 10.5pt; line-height: 1.4;
      max-width: 176mm; margin: 0 auto; padding: 0;
      -webkit-print-color-adjust: exact; print-color-adjust: exact;
    }
    @media screen { .mp-print { padding: 12mm 0 24mm; } }
    /* One body face for everything but the maths. !important because figure
       components set fonts inline (serif labels, mono axes). */
    .mp-print *:not(.katex, .katex *) { font-family: ${bodyFont} !important; }
    .mp-print :is(h1, h2, th, .pp-h2, .pp-banner, .pp-banner *, .pp-num, .pp-box-h, .pp-spr, .pp-spr *, .pp-tag, .pp-name, .pp-name *, .pp-key-sh, .pp-stop b, .pp-table td, .pp-key-n, .pp-corner *, .esh-band, .esh-sec h2, .esh-sheet-h, .esh-gn, .esh-bub, .pp-options li > b, .st-lines span, .st-key-of, .st-topics h3, .st-topics b, .bk-h, .bk-h *) { font-family: ${sans} !important; }
    /* Words inside formulas (\\text{эсвэл}): KaTeX's own fonts have no
       Cyrillic, so its fallback spans get the body face. */
    .mp-print .katex .cyrillic_fallback, .mp-print .katex .latin_fallback { font-family: ${bodyFont} !important; }
    .mp-print .katex .text, .mp-print .katex .textrm { font-family: KaTeX_Main, ${bodyFont}; }
    .mp-print .katex { font-size: 1.04em; }
    .mp-print p { margin: 0; }
    /* The site's figures draw themselves in (lines sweep, labels fade, with
       delays up to ~1 s). Paper gets the finished drawing: without this the
       PDF caught figures half-drawn, labels and angle marks missing. */
    .mp-print *, .mp-print *::before, .mp-print *::after { animation: none !important; transition: none !important; }
    /* The figures' orange accent is pale on a black-and-white photocopy. Darker here,
       but still orange: statements call it by that name. */
    .mp-print .pp-fig [stroke="#e8913c" i] { stroke: #c85a00 !important; }
    .mp-print .pp-fig [fill="#e8913c" i] { fill: #c85a00 !important; }
    /* Keep-together blocks: a part heading travels with its first question,
       the STOP box and the closing line with the last one. */
    .pp-keep { break-inside: avoid; page-break-inside: avoid; }

    /* ---- cover (booklet: sat) --------------------------------- */
    .pp-cover { position: relative; text-align: center; padding-top: 9mm; margin-bottom: 5mm; }
    .pp-corner { position: absolute; top: 0; right: 0; }
    .pp-logo { height: 9mm; width: auto; display: block; }
    .pp-h1 { font-size: 24pt; font-weight: 700; line-height: 1.15; margin: 4mm 0 0; letter-spacing: -0.01em; }
    .pp-h2 { font-size: 15pt; font-weight: 700; color: var(--navy); margin-top: 1.5mm; line-height: 1.25; }
    .pp-tag { font-size: 10pt; margin-top: 4mm !important; color: #222; }
    .pp-name { display: flex; align-items: flex-end; gap: 2mm; margin: 7mm 0 2mm; font-size: 10pt; text-align: left; }
    .pp-line { display: inline-block; border-bottom: 0.8pt solid #111; width: 38mm; height: 4mm; margin-right: 8mm; }
    .pp-line-long { flex: 1; }
    .pp-line-short { width: 14mm; margin-right: 0; }
    .pp-table { margin: 6mm auto 0; border-collapse: collapse; font-size: 9.5pt; text-align: left; }
    .pp-table th { background: var(--navy); color: #fff; font-weight: 600; padding: 1.4mm 4mm; border: 0.6pt solid var(--navy); }
    .pp-table td { padding: 1.1mm 4mm; border: 0.6pt solid #111; }
    .pp-table td.c, .pp-table th:not(:first-child) { text-align: center; }
    .pp-table .pp-total td { font-weight: 700; }
    .pp-howto { text-align: justify; font-size: 10pt; margin-top: 6mm !important; padding-bottom: 4mm; border-bottom: 0.5pt solid #999; }
    .pp-cover-page { break-after: page; page-break-after: always; }

    .pp-box { text-align: left; border: 0.8pt solid #111; border-radius: 2mm; margin-top: 6mm; padding: 0 4mm 2mm; break-inside: avoid; }
    .pp-box-h { background: #111; color: #fff; font-weight: 700; font-size: 9.5pt; margin: 0 -4mm 2mm; padding: 1mm 4mm; border-radius: 1.6mm 1.6mm 0 0; }
    .pp-box ul { margin: 0; padding-left: 5mm; font-size: 10pt; list-style: disc; }
    .pp-box li { margin: 1.4mm 0; }

    /* ---- sections --------------------------------------------------------- */
    .pp-newpage { break-before: page; page-break-before: always; }
    .pp-banner { display: flex; justify-content: space-between; align-items: center; background: var(--navy); color: #fff;
      font-size: 11pt; font-weight: 700; margin: 5mm 0 3mm; padding: 2mm 5mm; border-radius: 2mm; break-after: avoid; }
    .pp-part-note { margin: -1mm 0 3mm; font-style: italic; break-after: avoid; }
    .pp-bar { margin: 0 3mm; font-weight: 400; opacity: 0.8; }
    .pp-banner-r { font-weight: 400; font-size: 9.5pt; }
    .pp-module { break-after: avoid; margin-bottom: 4mm; padding-bottom: 3mm; border-bottom: 0.5pt solid #999; }
    .pp-module h2 { background: #111; color: #fff; font-size: 13pt; font-weight: 700; margin: 0 0 3mm; padding: 2.2mm 5mm; border-radius: 1.5mm; }
    .pp-module p { font-size: 9.5pt; text-align: justify; }

    /* ---- items (booklet) -------------------------------------------------- */
    .pp-item { display: flex; gap: 4mm; break-inside: avoid; page-break-inside: avoid; padding: 2.5mm 0 4.5mm; }
    .pp-num { flex-shrink: 0; min-width: 6mm; height: 5.6mm; padding: 0 1mm; background: #111; color: #fff; font-weight: 700;
      font-size: 9pt; display: inline-flex; align-items: center; justify-content: center; margin-top: 0.6mm; }
    .pp-body { flex: 1; min-width: 0; }
    .pp-context { margin-bottom: 1.5mm !important; }
    .pp-statement { margin: 0; }
    .pp-fig { max-width: 90mm; margin: 2mm auto 0; }
    /* Figure components draw a site card around themselves; on paper the
       figure stands on the page. */
    .pp-fig > div { background: transparent !important; border: 0 !important; box-shadow: none !important; padding: 0 !important; }
    .pp-fig svg { max-width: 100%; height: auto; }
    .pp-img { display: block; max-width: min(100%, 95mm); max-height: 55mm; width: auto; height: auto; margin: 2mm auto 0; }
    .pp-options { list-style: none; padding: 0; margin: 2.5mm 0 0; display: grid; gap: 2mm 5mm; }
    .pp-options li { break-inside: avoid; display: flex; gap: 1.2mm; align-items: baseline; }
    /* Choices: the letter in a square, as Khas asked (23 Dec 2026). */
    .pp-options li { gap: 2.4mm; }
    .pp-options li > b { flex-shrink: 0; width: 5.2mm; height: 5.2mm; border: 0.8pt solid #111; border-radius: 0.6mm; font-size: 8pt; line-height: 1;
      display: inline-flex; align-items: center; justify-content: center; position: relative; top: -0.2mm; }
    /* A choice never breaks inside its formula ("sin 2x + / C"). */
    .pp-options li .katex { white-space: nowrap; }
    .pp-spr { display: flex; justify-content: flex-end; align-items: center; gap: 2mm; margin-top: 2mm; font-size: 9.5pt; font-weight: 700; }
    .pp-spr-box { display: inline-block; width: 36mm; height: 9mm; border: 0.9pt solid #111; border-radius: 1.2mm; }
    .pp-space { display: none; }
    .pp-with-space .pp-space { display: block; height: 30mm; }
    .pp-stop { margin-top: 6mm; border: 0.8pt solid #111; border-radius: 2mm; background: #f2f2f2; text-align: center; padding: 3mm; break-inside: avoid; }
    .pp-stop b { font-size: 14pt; }
    .pp-stop p { font-size: 9.5pt; margin-top: 1mm !important; }

    /* ---- answer key -------------------------------------------------------- */
    .pp-key-h { font-size: 15pt; font-weight: 700; text-align: center; margin: 0 0 5mm; padding-top: 3mm; }
    .pp-key-sec { margin-bottom: 3mm; break-inside: avoid; }
    .pp-key-sh { color: var(--navy); font-weight: 700; font-size: 9.5pt; padding: 0 0 0.6mm; border-bottom: 0.6pt solid #999; margin-bottom: 1.5mm; break-after: avoid; }
    .pp-esh .pp-key-sh { color: #111; }
    .pp-key-list { list-style: none; padding: 0; margin: 0; column-count: 2; column-gap: 10mm; font-size: 9.5pt; }
    .pp-key-list.one { column-count: 1; }
    .pp-key-list li { break-inside: avoid; display: flex; gap: 2.5mm; padding: 0.9mm 0; }
    .pp-key-n { flex-shrink: 0; min-width: 6mm; height: 4.8mm; padding: 0 0.8mm; background: #111; color: #fff; font-size: 8pt; display: inline-flex; align-items: center; justify-content: center; white-space: nowrap; }
    .pp-tagspr, .pp-site { font-size: 8pt; color: #555; }
    .pp-solutions { display: flex; gap: 5mm; align-items: center; margin-top: 5mm; padding: 4mm; border: 0.8pt solid #bbb; border-radius: 2mm; break-inside: avoid; font-size: 9.5pt; }
    .pp-qr { width: 24mm; height: 24mm; flex-shrink: 0; }
    .pp-qr svg { width: 100%; height: 100%; }
    .pp-url { font-weight: 600; margin-top: 1mm !important; word-break: break-all; }
    .pp-promo { margin-top: 2.5mm !important; padding-top: 2mm; border-top: 0.4pt solid #ccc; font-size: 8.5pt; color: #333; }
    .pp-promo-end { margin-top: 4mm; }

    /* ---- problem bank ------------------------------------------------------ */
    .pp-bank { font-size: 10.5pt; line-height: 1.38; }
    .pp-bank .st-cover { text-align: left; padding-top: 0; margin-bottom: 2mm; }
    .pp-bank .st-cover .pp-h1 { font-size: 18pt; margin-top: 0; padding: 0 36mm 0 0; }
    .pp-bank .st-cover .pp-h2 { font-size: 13pt; margin-top: 0.8mm; padding: 0 36mm 0 0; }
    .pp-bank .st-sub { margin: 1mm 0 0 !important; max-width: none; }
    .pp-bank .st-cover .pp-tag { font-size: 9pt; margin-top: 1.2mm !important; }
    .pp-bank .st-cover .pp-name { margin: 4mm 0 0; font-size: 9pt; }
    .bk-h { display: flex; gap: 3mm; align-items: baseline; margin: 5mm 0 1.6mm; padding-bottom: 1mm; border-bottom: 0.9pt solid var(--navy);
      font-size: 10.5pt; font-weight: 700; color: var(--navy); }
    .bk-h span { color: #111; }
    .bk-note { font-style: italic; font-size: 9.5pt; color: #333; margin: 0 0 1.2mm !important; }
    .bk-head { break-inside: avoid; break-after: avoid; page-break-after: avoid; }
    .bk-cols { column-count: 2; column-gap: 9mm; }
    .bk-cols.bk-fitted { column-count: auto; }
    .bk-row { display: grid; grid-template-columns: 1fr 1fr; gap: 9mm; break-inside: avoid; }
    .bk-row > div { min-width: 0; }
    .bk-item { break-inside: avoid; page-break-inside: avoid; padding: 1.35mm 0; }
    .bk-n { font-weight: 700; margin-right: 0.6mm; }
    .bk-item .pp-fig { margin: 1.2mm 0 0; max-width: 80mm; }
    .bk-item .pp-fig > div { justify-content: flex-start; }
    .bk-item .pp-fig svg { max-height: 42mm; }
    .bk-item .pp-fig .justify-center { justify-content: flex-start; }
    .bk-tight .bk-item { padding: 0.95mm 0; }
    .bk-tight .bk-item .pp-fig svg { max-height: 36mm; }
    .bk-tight .bk-h { margin-top: 3.6mm; }
    .pp-bank .bk-key-tight .pp-key-list { font-size: 8.5pt; line-height: 1.26; }
    .pp-bank .bk-key-tight .pp-key-list li { padding: 0.12mm 0; }
    .pp-bank .bk-key-tight .pp-key-sec { margin-bottom: 1.4mm; }
    .pp-bank .bk-key-tight .pp-key-h { margin-bottom: 2.6mm; }
    .bk-item .katex-display { margin: 1mm 0; }
    .pp-bank .pp-key-list li > span { flex: 1; min-width: 0; }
    .pp-bank .pp-key-sh { flex-basis: 100%; }
    .pp-bank .pp-key-h { font-size: 13pt; margin-bottom: 4mm; padding-top: 0; }
    .pp-bank .st-topics { margin-top: 2mm; font-size: 8.5pt; }
    .pp-bank .st-topics li { padding: 0.35mm 0; }
    .pp-bank .pp-solutions { margin-top: 3mm; padding: 2.5mm 4mm; font-size: 8.5pt; }
    .pp-bank .pp-qr { width: 19mm; height: 19mm; }
    .pp-bank .pp-promo { margin-top: 1.5mm !important; padding-top: 1.2mm; font-size: 8pt; }
    /* One flow of three columns, so a hundred answers fit a page. */
    .pp-bank .pp-key-all { column-count: 3; column-gap: 8mm; }
    .pp-bank .pp-key-sec { break-inside: auto; margin-bottom: 2.5mm; }
    .pp-bank .pp-key-sh { font-size: 8.5pt; line-height: 1.25; }
    .pp-bank .pp-key-list { columns: auto; font-size: 9pt; }
    .pp-bank .pp-key-list li { padding: 0.35mm 0; flex-wrap: wrap; gap: 1.6mm; align-items: baseline; }
    .pp-bank .pp-key-n { background: none; color: #111; min-width: 0; height: auto; padding: 0; display: inline; }
    .pp-bank .pp-site { font-size: 7pt; color: #777; }

    /* ---- practice sheet and course exam (standard) ------------------------ */
    .pp-standard { --ink: #0f2747; font-size: 11.5pt; line-height: 1.45; }
    .st-cover { padding-top: 6mm; margin-bottom: 4mm; }
    .st-cover .pp-h1 { font-size: 22pt; margin-top: 5mm; padding: 0 12mm; text-wrap: balance; }
    .st-cover .pp-h2 { padding: 0 8mm; text-wrap: balance; }
    .st-sub { font-size: 10pt; font-style: italic; color: #333; margin: 1.5mm auto 0 !important; max-width: 140mm; }
    .st-cover .pp-tag { margin-top: 2.5mm !important; }
    .st-cover .pp-name { margin: 7mm 0 1mm; }
    .st-howto { font-size: 10pt; font-style: italic; color: #333; margin-top: 4mm !important; text-align: left; }
    /* One column, one rhythm: tab, problem, answer box, the same gap. */
    .st-item { gap: 5mm; padding: 3.2mm 0 5.2mm; }
    .st-item .pp-num { min-width: 7mm; margin-top: 0.5mm; }
    .st-item .pp-fig { margin: 3mm 0 1mm; max-width: 118mm; }
    .st-item .pp-fig > div { justify-content: flex-start; }
    .st-item .pp-spr { margin-top: 2.5mm; }
    .st-beside { display: grid; grid-template-columns: minmax(0, 1fr) 66mm; gap: 6mm; align-items: start; }
    .st-beside .pp-fig { margin: 0.5mm 0 0; display: flex; justify-content: flex-end; }
    .st-beside .pp-fig svg { max-height: 46mm; }
    .pp-standard .pp-fig [data-cell] { border-right: 0.8pt solid #0f2747 !important; } .pp-standard .pp-fig [data-cell]:last-child { border-right: 0 !important; }
    .pp-standard .pp-fig [data-cell="on"] { background: #a9c0dc !important; } .pp-standard .pp-fig :has(> [data-cell]) { border-color: #0f2747 !important; background: #fff !important; }
    /* Charts in ink, told apart by pattern, not colour: these get photocopied. */
    .pp-standard .pp-fig rect[rx="4"] { fill: #a9c0dc !important; stroke: #0f2747; }
    .pp-standard .pp-fig [stroke="#3b82f6" i] { stroke: #0f2747; } .pp-standard .pp-fig [fill="#3b82f6" i] { fill: #0f2747; }
    .pp-standard .pp-fig path[stroke="#f97316" i] { stroke: #9a4a07; stroke-dasharray: 6 4; } .pp-standard .pp-fig [fill="#f97316" i] { fill: #9a4a07; }
    .st-lines { font-size: 9.5pt; font-weight: 700; margin-top: 2.5mm; }
    .st-lines i { display: block; height: 7.5mm; border-bottom: 0.6pt solid #555; }
    .st-key-of { font-size: 9.5pt; text-align: center; color: #333; margin: -3mm 0 4mm !important; }
    .pp-standard .pp-key-list { font-size: 10.5pt; }
    .pp-standard .pp-key-list li { padding: 1.1mm 0; }
    .st-topics { margin-top: 5mm; break-inside: avoid; font-size: 9.5pt; }
    .st-topics h3 { font-size: 9.5pt; font-weight: 700; color: var(--navy); margin: 0 0 1mm; }
    .st-topics ul { list-style: none; margin: 0; padding: 0; column-count: 2; column-gap: 10mm; }
    .text-table { margin: 2mm 0; } .text-table > [role="row"] > * { border-color: #111; }
    .st-topics li { display: flex; justify-content: space-between; gap: 6mm; padding: 0.9mm 0; break-inside: avoid; }
    .st-topics b { white-space: nowrap; font-weight: 400; font-size: 8.5pt; color: #333; text-align: right; }

    /* ---- SAT reference sheet ---------------------------------------------- */
    .ref-h { margin-bottom: 6mm; }
    .ref-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 5mm 6mm; }
    .ref-cell { margin: 0; text-align: center; }
    .ref-cell svg { max-height: 26mm; }
    .ref-cell figcaption { font-size: 10pt; margin-top: 1mm; }
    .ref-cap { font-size: 9.5pt; }
    .ref-facts { margin-top: 8mm; border: 0.8pt solid #999; border-radius: 2mm; background: #f4f4f4; padding: 3mm 5mm; font-size: 10pt; }

    /* ---- IB paper ----------------------------------------------------------
       The real paper sets Arial text with Times maths, and puts nothing but
       the page number and paper code around the question. */
    .pp-ib { font-size: 11pt; line-height: 1.4; }
    .pp-ib .katex { font-family: ${fonts.math}, KaTeX_Main; }
    .pp-ib .katex :is(.mathnormal, .mathit) { font-family: ${fonts.math}, KaTeX_Math; font-style: italic; }
    .ib-cover { position: relative; padding-top: 14mm; }
    .ib-course { font-size: 15pt; font-weight: 700; line-height: 1.35; padding-right: 45mm; }
    .ib-session { display: flex; justify-content: space-between; align-items: flex-end; margin-top: 9mm; }
    .ib-meta { font-size: 11pt; line-height: 1.7; }
    .ib-cand { display: flex; flex-direction: column; gap: 1.5mm; font-size: 10pt; }
    .ib-cells { display: inline-flex; }
    .ib-cells span { width: 7.5mm; height: 9mm; border: 0.8pt solid #111; margin-left: -0.8pt; }
    .ib-rule { border-top: 0.8pt solid #111; margin: 6mm 0 5mm; }
    .ib-instr-h { font-weight: 700; font-size: 11pt; margin-bottom: 3mm; }
    .ib-instr ul { margin: 0; padding-left: 5mm; list-style: disc; }
    .ib-instr li { margin: 2mm 0; padding-left: 1mm; }
    .ib-disclaimer { margin-top: 22mm !important; font-size: 8.5pt; color: #555; border-top: 0.5pt solid #999; padding-top: 2mm; }
    .ib-sec { margin-bottom: 5mm; break-after: avoid; }
    .ib-sec h2 { font-size: 12pt; font-weight: 700; margin: 5mm 0 4mm; text-align: center; }
    .ib-stopbox { border: 0.8pt solid #111; text-align: center; padding: 2.5mm; width: 92mm; margin: 0 auto !important; }
    .ib-item { display: block; padding: 2mm 0 7mm; }
    .ib-plain { display: grid; grid-template-columns: 9mm 1fr; } .ib-plain .ib-qbody { padding: 0; } .ib-plain .ib-box { grid-column: 1 / -1; margin-top: 4mm; }
    .ib-own-page { padding: 0; }
    .ib-own-page + .ib-own-page, .ib-own-page + .pp-keep, .pp-keep + .ib-own-page { break-before: page; page-break-before: always; }
    .ib-qhead { display: flex; margin-bottom: 3mm; }
    .ib-qhead b { width: 9mm; flex-shrink: 0; }
    .ib-qbody { padding-left: 9mm; }
    .ib-part { display: flex; gap: 3mm; margin-top: 3mm; align-items: baseline; }
    .ib-pl { flex-shrink: 0; min-width: 8mm; }
    .ib-pb { flex: 1; }
    .ib-pm { flex-shrink: 0; margin-left: 6mm; }
    .ib-box { box-sizing: border-box; overflow: hidden; border: 0.8pt solid #111; margin-top: 6mm; padding: 0 5mm; }
    .ib-box div { box-sizing: border-box; height: 8.4mm; border-bottom: 1pt dotted #444; }

    /* ---- ЭШ booklet --------------------------------------------------------
       Measured from the 2026 booklet: Arial 11 pt, a 110 mm question column,
       the rest of the line left for working and figures. */
    .pp-esh { font-size: 11pt; line-height: 1.3; }
    .pp-esh .katex { font-family: ${fonts.math}, KaTeX_Main; }
    .pp-esh .katex :is(.mathnormal, .mathit) { font-family: ${fonts.math}, KaTeX_Math; font-style: italic; }
    .esh-h { font-size: 11pt; font-weight: 700; text-align: center; margin: 0 0 3mm; }
    .esh-formulas { margin: 0 0 0 13mm; padding: 0; list-style: decimal; }
    .esh-formulas li { padding-left: 1.5mm; margin: 0.8mm 0; }
    .esh-formulas .katex-display { margin: 1mm 0; }
    .esh-formulas table { border-collapse: collapse; margin: 1mm auto; }
    .esh-formulas td { border: 0.7pt solid #111; min-width: 18mm; white-space: nowrap; text-align: center; padding: 0.7mm 1mm; }
    .esh-plane-h { margin: 1mm 0 3mm 13mm !important; }
    .esh-plane { display: block; width: 126mm; margin: 0 auto; }
    .esh-luck { text-align: center; margin-top: 7mm !important; }
    .esh-own { text-align: center; font-size: 7.5pt; color: #666; margin-top: 2mm !important; }
    .esh-sec { break-after: avoid; margin-bottom: 4mm; }
    .esh-sec h2 { font-size: 11pt; font-weight: 700; text-align: center; margin: 0 0 3mm; }
    .esh-sec p { text-align: justify; }
    .esh-group { font-size: 11pt; font-weight: 700; text-decoration: underline; margin: 0 0 3mm; }
    .esh-item { display: block; padding: 0 0 4.5mm; }
    .esh-row { display: grid; grid-template-columns: 8mm 102mm 1fr; }
    .esh-q .pp-statement { text-align: justify; }
    .esh-row > .pp-fig, .esh-row > .pp-img { grid-column: 3; justify-self: end; align-self: center; width: auto; height: auto; max-width: 56mm; max-height: 52mm; margin: 0 0 0 4mm; }
    .esh-item .pp-options { margin: 1.5mm 0 0 2mm; gap: 1.2mm 2mm; align-items: center; }
    .esh-item .pp-options li { white-space: nowrap; }
    .esh-item .pp-options li > b { all: unset; margin-right: 1.5mm; }
    .esh-problem { display: block; padding: 0 0 3mm; }
    .esh-stem { display: grid; grid-template-columns: 9mm 1fr; margin-bottom: 2mm; text-align: justify; }
    .esh-steps { padding-left: 9mm; }
    .esh-steps.esh-has-fig { display: grid; grid-template-columns: 1fr 58mm; gap: 4mm; }
    .esh-steps .pp-img, .esh-steps .pp-fig { width: auto; height: auto; max-width: 58mm; max-height: 62mm; margin: 0; justify-self: end; }
    .esh-step { display: grid; grid-template-columns: 7mm 1fr auto; margin: 2.2mm 0; }
    .esh-step .katex-display { margin: 1.5mm 0; }
    .esh-pts { align-self: end; padding-left: 3mm; white-space: nowrap; }
    .esh-work { height: 26mm; }
    .esh-id { display: flex; align-items: center; gap: 3mm; margin: 0 0 4mm; font-size: 10pt; white-space: nowrap; }
    .esh-id .ib-cells span { width: 6mm; height: 7mm; }
    .esh-sheet-h { font-weight: 700; font-size: 11pt; margin: 5mm 0 2mm; }
    .esh-grid { display: flex; justify-content: space-between; gap: 6mm; }
    .esh-grid table { border-collapse: collapse; }
    .esh-grid td { padding: 0.9mm 1.1mm; }
    .esh-gn { font-weight: 700; text-align: right; width: 7mm; font-size: 9.5pt; }
    .esh-bub { display: inline-flex; width: 5.4mm; height: 5.4mm; border: 0.8pt solid #111; border-radius: 50%; align-items: center; justify-content: center; font-size: 7pt; color: #555; }
    .esh-slots { display: grid; grid-template-columns: 1fr 1fr; gap: 3mm 8mm; }
    .esh-slot-row { display: flex; align-items: center; gap: 3mm; flex-wrap: wrap; }
    .esh-slot { display: inline-flex; align-items: center; gap: 1mm; }
    .esh-slot i { font-family: serif; }
    .esh-cell { display: inline-block; width: 6.5mm; height: 7.5mm; border: 0.8pt solid #111; }
    .esh-keygrid { display: grid; grid-template-columns: repeat(6, 1fr); gap: 1.5mm 4mm; font-size: 10pt; }
  `;
}
