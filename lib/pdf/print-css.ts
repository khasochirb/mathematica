// Print CSS for the worksheet (components/pdf/PrintSheet.tsx). One base, four
// designs on top, keyed by the .pp-<style> class on the root:
//   .pp-sat       Digital SAT booklet: Helvetica-style headings, Times-style
//                 body, navy part banners, black number tabs, answer boxes
//   .pp-standard  every generated worksheet and course exam: ink navy on
//                 white, serif title, hairline rules, hanging numerals
//   .pp-ib        IB exam paper: plain sans, [Maximum mark] headers, part
//                 marks in the right margin, dotted answer lines
//   .pp-esh       ЭШ booklet: serif body, two columns in section I, points
//                 under each number, a bubble answer sheet
//
// The running header and footer live in @page margin boxes, so they repeat
// on every page with no layout tricks. Full tests use named pages (one per
// section) so the header names the section the page belongs to.

import type { Sheet } from "./sheet";

function cssString(s: string): string {
  return `"${s.replace(/\\/g, "\\\\").replace(/"/g, '\\"').replace(/[\r\n]+/g, " ")}"`;
}

export function printCss(sheet: Sheet, fonts: { sans: string; serif: string }, named: boolean): string {
  const { sans, serif } = fonts;
  const mn = sheet.lang === "mn";
  const running =
    sheet.style === "sat"
      ? `${sheet.kicker} — ${sheet.title}`
      : sheet.style === "ib"
        ? [sheet.kicker, sheet.title, sheet.subtitle].filter(Boolean).join(" · ")
        : sheet.style === "esh"
          ? `Математик · ${sheet.subtitle}`
          : [sheet.kicker, sheet.title, sheet.facts?.slice(1).join(" · ")].filter(Boolean).join(" · ");
  const std = sheet.style === "standard";
  const navy = sheet.style === "sat" ? "#22409a" : "#0a74da";
  // Text is the book face everywhere except the IB paper, whose layout is a
  // plain sans throughout.
  const bodyFont = sheet.style === "ib" ? sans : serif;
  const answersLabel = mn ? "Хариу" : "Answers";

  const sectionPages = named
    ? sheet.sections
        .map((s, i) => `@page s${i} { @top-right { content: ${cssString(s.label)}; } }`)
        .concat([
          `@page key { @top-right { content: ${cssString(answersLabel)}; } }`,
          `@page ref { @top-right { content: "Reference"; } }`,
          `@page sheet { @top-right { content: "Хариултын хуудас"; } }`,
        ])
        .join("\n")
    : "";

  const margin = `font-family: ${sans}; font-size: 8.5pt; color: #333;`;

  // The standard sheet runs lighter: hairlines in ink navy, page n / N.
  const rule = std ? "0.4pt solid #9fb0c6" : "0.6pt solid #111";

  return `
    html, body { background: #fff !important; }
    body > header, body header:not(.pp-cover):not(.ib-cover):not(.esh-cover), body footer { display: none !important; }
    main { padding: 0 !important; }
    @page {
      size: A4;
      margin: 17mm 17mm 18mm 17mm;
      @top-left { content: ${cssString(running)}; ${margin} vertical-align: bottom; padding-bottom: 2mm; border-bottom: ${rule}; }
      @top-right { content: "Mongol Potential"; ${margin} vertical-align: bottom; padding-bottom: 2mm; border-bottom: ${rule}; }
      @bottom-center { content: counter(page)${std ? ' " / " counter(pages)' : ""}; ${margin} }
      @bottom-right { content: "mongolpotential.com"; font-family: ${sans}; font-size: 7.5pt; color: #777; }
    }
    @page :first {
      @top-left { content: none; border: 0; }
      @top-right { content: none; border: 0; }
    }
    ${sectionPages}

    .mp-print {
      --fg: #111; --fg-1: #222; --fg-2: #444; --fg-3: #666;
      --bg: #fff; --bg-1: #f4f4f4; --bg-2: #eaeaea; --line: #bbb;
      --accent: #0a74da; --accent-wash: #e8f1fb; --accent-line: #9cc3ee;
      --navy: ${navy};
      font-family: ${bodyFont};
      /* The site's own faces are loaded Latin-only; inside the sheet every
         one of them (headings, figure labels) resolves to the embedded Noto. */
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
    .mp-print :is(h1:not(.mh-title), h2, th, .pp-h2, .pp-banner, .pp-banner *, .pp-num, .pp-box-h, .pp-spr, .pp-spr *, .pp-tag, .pp-name, .pp-name *, .pp-key-sh, .pp-stop b, .pp-table td, .pp-key-n, .pp-corner *, .esh-band, .esh-sec h2, .esh-sheet-h, .esh-gn, .esh-bub, .ib-max, .ib-pm, .mh-kicker, .mh-facts, .mh-facts *, .mh-fill, .mh-fill *, .st-num, .st-options li > b, .st-answer span, .st-lines span, .st-part h2, .st-part h2 *, .st-key-of, .st-topics h3, .st-topics b) { font-family: ${sans} !important; }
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
    /* The figures' orange accent is pale on a black-and-white photocopy. */
    .mp-print .pp-fig [stroke="#e8913c" i] { stroke: #9a4a07 !important; }
    .mp-print .pp-fig [fill="#e8913c" i] { fill: #9a4a07 !important; }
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
    .pp-options li > b { flex-shrink: 0; }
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

    /* ---- standard worksheet ------------------------------------------------ */
    .pp-standard { --ink: #0f2747; --hair: #c9d3e0; font-size: 11pt; line-height: 1.45; }
    .mh { text-align: left; padding: 0; margin-bottom: 3mm; }
    .mh-top { display: flex; justify-content: space-between; align-items: flex-start; gap: 10mm; }
    .mh-kicker { font-size: 9.5pt; font-weight: 700; color: var(--navy); letter-spacing: 0.02em; }
    .mh-title { font-size: 27pt; font-weight: 400; line-height: 1.1; letter-spacing: -0.012em; color: var(--ink); margin: 1.2mm 0 0; text-wrap: balance; }
    .mh-sub { font-size: 10.5pt; font-style: italic; color: #43536a; margin-top: 1.8mm !important; line-height: 1.35; }
    .mh-logo { height: 13mm; width: auto; flex-shrink: 0; display: block; }
    .mh-facts { display: flex; font-size: 9pt; color: #33435a; margin-top: 5mm; padding: 2mm 0; border-top: 1.4pt solid var(--ink); border-bottom: 0.5pt solid var(--hair); }
    .mh-facts span + span { margin-left: 4mm; padding-left: 4mm; border-left: 0.5pt solid #9fb0c6; }
    .mh-fill { display: flex; align-items: flex-end; gap: 2.5mm; font-size: 9pt; color: #33435a; margin-top: 6mm; }
    .mh-fill i { width: 34mm; border-bottom: 0.6pt solid #5b6b80; margin-right: 4mm; }
    .mh-fill i.long { flex: 1; } .mh-fill i.short { width: 14mm; margin-right: 0; } .mh-fill i:last-child { margin-right: 0; }
    .mh-howto { font-size: 10pt; font-style: italic; color: #43536a; margin-top: 5mm !important; }
    .st-part { padding: 5mm 0 1.5mm; break-after: avoid; }
    .st-part h2 { font-size: 11.5pt; font-weight: 700; color: var(--ink); margin: 0; line-height: 1.3; }
    .st-part h2 span { color: var(--navy); margin-right: 3mm; }
    .st-part p { font-style: italic; font-size: 10pt; color: #43536a; margin-top: 0.8mm !important; }
    .st-item { gap: 0; padding: 3.6mm 0 4.2mm; border-top: 0.4pt solid var(--hair); }
    .mh + .pp-sec > .pp-sec-items > .pp-keep:first-child > .st-item:first-child { border-top: 0; }
    .st-item { align-items: baseline; }
    .st-num { width: 10mm; flex-shrink: 0; font-size: 10.5pt; font-weight: 700; color: var(--navy); line-height: 1.45; }
    .st-item .pp-fig { margin: 3mm 0 1mm; max-width: 118mm; }
    .st-item .pp-fig > div { justify-content: flex-start; }
    .st-beside { display: grid; grid-template-columns: minmax(0, 1fr) 66mm; gap: 6mm; align-items: start; }
    .st-beside .pp-fig { margin: 0.5mm 0 0; display: flex; justify-content: flex-end; }
    .st-beside .pp-fig svg { max-height: 46mm; }
    .pp-standard .pp-fig [data-cell] { border-right: 0.8pt solid #0f2747 !important; } .pp-standard .pp-fig [data-cell]:last-child { border-right: 0 !important; }
    .pp-standard .pp-fig [data-cell="on"] { background: #a9c0dc !important; } .pp-standard .pp-fig :has(> [data-cell]) { border-color: #0f2747 !important; background: #fff !important; }
    /* Charts in ink, told apart by pattern, not colour: these get photocopied. */
    .pp-standard .pp-fig rect[rx="4"] { fill: #a9c0dc !important; stroke: #0f2747; }
    .pp-standard .pp-fig [stroke="#3b82f6" i] { stroke: #0f2747; } .pp-standard .pp-fig [fill="#3b82f6" i] { fill: #0f2747; }
    .pp-standard .pp-fig path[stroke="#f97316" i] { stroke: #9a4a07; stroke-dasharray: 6 4; } .pp-standard .pp-fig [fill="#f97316" i] { fill: #9a4a07; }
    .st-options { margin-top: 2.8mm; gap: 2.2mm 6mm; }
    .st-options li { gap: 2.2mm; align-items: center; }
    .st-options li > b { width: 5mm; height: 5mm; border: 0.6pt solid #6b7b90; border-radius: 50%; font-size: 7.5pt; font-weight: 700; color: var(--ink); display: inline-flex; align-items: center; justify-content: center; line-height: 1; }
    .st-answer { display: flex; justify-content: flex-end; align-items: flex-end; gap: 2.5mm; margin-top: 3.5mm; font-size: 8.5pt; color: #43536a; }
    .st-answer i { width: 46mm; border-bottom: 0.6pt solid #5b6b80; }
    .st-lines { font-size: 8.5pt; color: #43536a; margin-top: 3mm; }
    .st-lines i { display: block; height: 7.5mm; border-bottom: 0.6pt solid #9fb0c6; }
    .mp-print.pp-standard h2.pp-key-h { font-size: 22pt; text-align: left; color: var(--ink); font-family: ${serif} !important; font-weight: 400; margin: 0; padding-top: 5mm; line-height: 1.15; }
    .st-key-of { font-size: 9pt; color: #43536a; padding: 1.5mm 0 3mm; border-bottom: 1.4pt solid var(--ink); }
    .pp-standard .pp-key-sec { margin: 0 0 3mm; break-inside: auto; }
    .pp-standard .pp-key-sh { margin-top: 3mm; border: 0; font-size: 9.5pt; }
    .pp-standard .pp-key-list { font-size: 10pt; }
    .pp-standard .pp-key-list li { padding: 1.5mm 0; border-bottom: 0.4pt solid var(--hair); gap: 0; }
    .pp-standard .pp-key-n { width: 9mm; background: none; color: var(--navy); font-size: 9pt; height: auto; justify-content: flex-start; padding: 0; align-items: baseline; }
    .pp-standard .pp-key-list li { align-items: baseline; }
    .st-topics { margin-top: 5mm; break-inside: avoid; font-size: 9.5pt; }
    .st-topics h3 { font-size: 9.5pt; font-weight: 700; color: var(--navy); margin: 0 0 1mm; }
    .st-topics ul { list-style: none; margin: 0; padding: 0; }
    .st-topics li { display: flex; justify-content: space-between; gap: 6mm; padding: 0.9mm 0; }
    .st-topics b { font-weight: 400; font-size: 8.5pt; color: #43536a; text-align: right; }
    .pp-standard .pp-solutions { border: 0; border-top: 0.5pt solid var(--hair); border-radius: 0; padding: 4mm 0 0; color: #33435a; }
    .pp-standard .pp-promo { border: 0; padding: 0; margin-top: 1.5mm !important; color: #5b6b80; }
    .pp-standard .pp-url { color: var(--ink); }

    /* ---- SAT reference sheet ---------------------------------------------- */
    .ref-h { margin-bottom: 6mm; }
    .ref-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 5mm 6mm; }
    .ref-cell { margin: 0; text-align: center; }
    .ref-cell svg { max-height: 26mm; }
    .ref-cell figcaption { font-size: 10pt; margin-top: 1mm; }
    .ref-cap { font-size: 9.5pt; }
    .ref-facts { margin-top: 8mm; border: 0.8pt solid #999; border-radius: 2mm; background: #f4f4f4; padding: 3mm 5mm; font-size: 10pt; }

    /* ---- IB paper ---------------------------------------------------------- */
    .pp-ib { font-size: 10.5pt; }
    .ib-cover { position: relative; margin-bottom: 6mm; }
    .ib-cover { padding-top: 9mm; }
    .ib-course { font-size: 15pt; font-weight: 700; padding-right: 45mm; }
    .ib-level, .ib-paper { font-size: 13pt; margin-top: 1mm; }
    .ib-rule { border-top: 1.4pt solid #111; margin: 5mm 0 4mm; }
    .ib-meta { font-size: 10.5pt; line-height: 1.6; }
    .ib-cand { display: flex; align-items: center; justify-content: flex-end; gap: 4mm; margin-top: 6mm; font-size: 9.5pt; }
    .ib-cells { display: inline-flex; }
    .ib-cells span { width: 6.5mm; height: 8mm; border: 0.8pt solid #111; margin-left: -0.8pt; }
    .ib-instr { margin-top: 9mm; }
    .ib-instr-h { font-weight: 700; font-size: 11pt; margin-bottom: 2mm; }
    .ib-instr ul { margin: 0; padding-left: 5mm; list-style: disc; }
    .ib-instr li { margin: 1.6mm 0; }
    .ib-disclaimer { margin-top: 14mm !important; font-size: 8.5pt; color: #555; border-top: 0.5pt solid #999; padding-top: 2mm; }
    .ib-sec { margin-bottom: 4mm; break-after: avoid; }
    .ib-sec h2 { font-size: 13pt; font-weight: 700; margin: 0 0 2mm; text-align: center; }
    .ib-sec p { font-size: 10pt; margin-bottom: 1.5mm !important; }
    .ib-note { font-style: italic; font-size: 9pt !important; color: #333; }
    .ib-item { display: block; padding: 3mm 0 5mm; border-top: 0.5pt solid #bbb; }
    .ib-qhead { display: flex; justify-content: space-between; margin-bottom: 2mm; }
    .ib-inline { display: flex; gap: 2mm; }
    .ib-inline .ib-qhead { margin: 0; min-width: 6mm; }
    .ib-inline .ib-qbody { flex: 1; padding-left: 0; }
    .ib-max { font-weight: 700; font-size: 10pt; }
    .ib-qbody { padding-left: 7mm; }
    .ib-part { display: flex; gap: 3mm; margin-top: 2mm; align-items: baseline; }
    .ib-pl { flex-shrink: 0; min-width: 8mm; }
    .ib-pb { flex: 1; }
    .ib-pm { flex-shrink: 0; font-weight: 700; font-size: 10pt; }
    .ib-lines { margin-top: 4mm; }
    .ib-lines div { height: 7.5mm; border-bottom: 0.8pt dotted #555; }
    .pp-ib .pp-name { margin-top: 6mm; }

    /* ---- ЭШ booklet -------------------------------------------------------- */
    .esh-cover { position: relative; text-align: center; }
    .esh-band { margin-top: 10mm; font-size: 11pt; font-weight: 700; letter-spacing: 0.12em; border-top: 1.4pt solid #111; border-bottom: 1.4pt solid #111; padding: 2mm 0; }
    .esh-subject { font-size: 30pt; font-weight: 700; letter-spacing: 0.14em; margin: 12mm 0 2mm; }
    .esh-variant { font-size: 14pt; }
    .esh-id { margin: 12mm auto 0; text-align: left; border: 0.8pt solid #111; padding: 4mm 5mm; }
    .esh-id-row { display: flex; align-items: center; gap: 3mm; margin: 2mm 0; font-size: 10.5pt; }
    .esh-id .ib-cells span { width: 7mm; height: 8.5mm; }
    .esh-instr { margin-top: 10mm; text-align: left; }
    .esh-instr-h { font-weight: 700; font-size: 11.5pt; text-align: center; margin-bottom: 3mm; }
    .esh-instr ol { margin: 0; padding-left: 6mm; list-style: decimal; }
    .esh-instr li { margin: 2mm 0; }
    .esh-cover .ib-disclaimer { text-align: left; }
    .esh-sec { margin-bottom: 4mm; break-after: avoid; border: 1pt solid #111; padding: 2mm 4mm; }
    .esh-sec h2 { font-size: 12pt; font-weight: 700; margin: 0; }
    .esh-sec p { font-size: 9.5pt; margin-top: 1mm !important; }
    .esh-cols { column-count: 2; column-gap: 8mm; column-rule: 0.5pt solid #999; }
    .esh-item { padding: 1.5mm 0 3.5mm; }
    .esh-item .pp-num { align-self: flex-start; flex-direction: column; height: auto; padding: 0.6mm 1mm; background: transparent; color: #111; border: 0.9pt solid #111; min-width: 7mm; line-height: 1.15; }
    .esh-item .pp-num small { font-size: 6pt; font-weight: 400; white-space: nowrap; }
    .esh-cols .pp-options { gap: 1.2mm 3mm; }
    .esh-cols .pp-fig, .esh-cols .pp-img { max-width: 100%; }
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
