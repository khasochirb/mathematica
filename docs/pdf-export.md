# PDF export (worksheets)

A signed-in student can make practice PDFs from the problem bank, or download
a course exam, ЭШ paper, SAT practice test or IB paper, as A4 PDFs.

- **The generator** (`components/pdf/WorksheetBuilder.tsx`) is on the bank hub
  (every subject) and on each subject, unit and mixed-practice page. It asks
  for the topics (one or several), or a mix, or an exam; 1 to 6 different PDFs;
  a layout, the problem bank (40/60/80/100 problems) or a worksheet
  (10/15/20/30); and Mongolian or English.
- **Fixed papers** use `DownloadPdfButton`, under each paper in the course-exam
  and ЭШ test lists, on each SAT test row and next to each IB paper.

## A set of different PDFs (23 Dec 2026)

`lib/worksheet.ts` picks the problems, and the whole set is a pure function of
one random seed (`SetSource` in `lib/pdf/options.ts`: bank, units, style,
count, seed, sheet i of n). Each PDF is its own request; the server works out
the same set each time and prints sheet i. Problem k uses the same form on
every sheet with a different variant, so the sheets match in kind and
difficulty, and no problem repeats anywhere in the set. When a topic is too
small for the number asked for, the dialog offers only what it can fill.

An exam covers every unit, with 2 minutes a problem and a score line. The same
selection drives the on-screen mixed set at `/math/problem-bank/<subject>/mixed`,
where each problem also has its own "another like this" button.

## Practice is write-in; exams have choices (Khas, 23 Dec 2026)

Multiple choice is only for practice tests and exams. Every practice page and
practice PDF asks for a written answer, whatever the bank. `practiceTopic()` in
`lib/bank-practice.ts` turns a bank into its practice version: it drops the
few problems that only make sense with options in view and rewords the "which
of these" ones, in both languages. `lib/written-answer.ts` marks what a
student types; where it cannot settle an answer (a sentence, or an equal value
in another form) the student compares it with the correct one and marks it.
IB papers have no multiple choice at all, so generated IB exams are write-in.

## The problem bank (Khas, 23 Dec 2026)

"A screenshot should be able to include as many problems as possible. Space
efficient but not too packed." The `bank` style is the default practice PDF:
lettered parts (the kinds of problem inside one topic, or the topics of a wider
choice), problems numbered A1, A2, B1, two columns that each flow on their own,
no answer boxes, and every answer on one page at the end. When a part would get
fewer than five problems (SAT has 20 topics) it is one numbered list instead.
The short sheet with answer boxes is still there as "Worksheet".

The unit page on the site has the same parts and numbers (`bankParts()` in
`lib/bank-slots.ts`), so "site B7" in a key is B7 on that page. There a problem
is only its text until it is clicked; then the answer box opens in place.

## Five designs

`Sheet.style` picks one. Practice sets use `bank` or `standard`; a generated exam
and a fixed paper use the design of the real exam.

| style | used for | looks like |
|---|---|---|
| `bank` | the problem bank | lettered navy part headings, two columns, bold `A1.` numbers, about 25 to 40 problems a page, three-column key |
| `standard` | the worksheet, course exams | Khas's booklets: Nimbus Roman text, Computer Modern maths, a centred black subject and navy topic, one column, black number tabs, `Answer:` boxes at the right |
| `sat` | SAT exams and practice tests | a printed Digital SAT booklet: navy banners, black number tabs, square option letters, `Answer:` boxes for SPR, STOP boxes, the formula reference sheet |
| `ib` | IB exams and papers | an IB paper: course/level/paper cover, session-number boxes, instructions, `– 3 –` at the top, `[Maximum mark: N]`, part marks at the right, one Section A question a page with a dotted answer box that fills it, Arial text with Times maths. Written from knowledge of the format: ibo.org refuses automated visitors, so it has NOT been compared with a real paper side by side |
| `esh` | ЭШ papers | measured from the official 2026 booklet (variant A, eec.mn): a formula page with a coordinate plane and no cover, Arial 11 pt, a 110 mm question column with working space and figures beside it, "Бодлого 1 - 12 тус бүр 1 оноотой." group headings, options `A.`–`E.` five or three to a row, section 2 steps with points at the right, headers and footers mirrored on odd and even pages. The answer sheet at the back is ours |

Only the format is followed. No official logo, code or question is copied, and
the IB and ЭШ papers say they are not official publications.

Option letters are square everywhere on the site (`.opt-letter` in
`app/globals.css`) and in every PDF except the ЭШ paper, which prints plain
`A.` as the real booklet does.

Brand: the logo sits in the top-right corner of page 1 (not on ЭШ papers); every page footer
carries `mongolpotential.com`, the header says `Mongol Potential` (or the
section, on full tests). No watermark, on purpose: a tint behind maths
fights the figures and photocopies badly.

A worksheet on one unit written to the problem-bank manual prints under that
unit's part headings; every other one runs straight through, easier first. Where problems carry a `kind`, a sheet
shows every kind once before any comes back with new numbers.
Each answer in the key carries the problem's number on the site (`site #12`)
so its step-by-step solution can be found. There is no "all" option: a unit
holds up to 432 problems, too large and slow for the server's limits. A SAT test prints Module 1 and the harder
Module 2 (nothing adapts on paper).

## The decision: answers, not solutions

A PDF carries **at most an answer key**. The step-by-step solutions stay on
the site, and the answer page has a QR code and link to them. (Khas asked for
a business call on 23 Nov 2026; this is it.)

- **The solutions are what brings students back.** On the site a wrong
  answer gets a diagnosis, hints and a solution one step at a time. Paper
  can't do any of that. An answer key is enough to mark a worksheet. When a
  student is wrong, the QR code sends them to where they actually learn,
  which is also where the Academy invitation and activity tracking live.
- **A PDF travels.** Worksheets get forwarded, printed in bulk and handed out
  by other tutors. Full solutions would give away the most expensive part of
  the product, as a ready-made course, to people who never visit the site.
- **Shorter files.** A 40-problem unit with full solutions is 3–4× the pages.

To change it, add `"solutions"` to `answers` in `lib/pdf/options.ts` and
render `steps`/`explanation` in `components/pdf/PrintSheet.tsx`.

## How it works

```
the dialog (client) ── POST /api/pdf {source, lang, answers, space, nameLine}
                                   │  1. login required (lib/server-auth), else 401
                                   │  2. options parsed strictly (lib/pdf/options.ts), else 400
                                   │  3. source must exist (lib/pdf/sheet.ts), else 404
                                   │  4. 40 exports / account / hour, else 429
                                   │  5. signs /math/print?<options>&t=<HMAC, 10 min>
                                   ▼
             headless Chromium (lib/pdf/render.ts) opens /math/print, waits for
             window.__READY__ (fonts, KaTeX, images), page.pdf() → attachment
                                   │  on failure: 503 + a signed link; the dialog
                                   ▼  offers "Open printable version" → window.print()
```

- **`/math/print`** (`app/math/print/page.tsx`) renders the worksheet from
  the same static data the site uses. Without a valid, unexpired token it is
  a 404, so it is never a way round the sign-in wall. The token signs the
  exact canonical query, so an edited URL fails too.
- **The token key** is `PDF_PRINT_SECRET` if set, otherwise a SHA-256
  derivation of the service-role key with a fixed label. The service-role key
  itself never leaves the server and is not the HMAC key.
- **Numbering.** Sets are numbered 1..N and print `site #` in the key, the
  problem's place on the browse page (`lib/bank-slots.ts`), with that page's
  option order (`seededOptionOrder(v, v.id)`). Exams use authored order; ЭШ, SAT and IB papers
  their own numbers (ЭШ Section 2 as `2.1.1`).
- **Fonts:** Nimbus Roman and Nimbus Sans, the faces in Khas's booklets, from
  `assets/fonts/nimbus/` (licence in that folder: AGPL v3 with an exception for
  embedding in documents). Tinos and Arimo stand behind them for any missing
  glyph. KaTeX is already Computer Modern; IB and ЭШ papers take their maths
  letters and digits from Nimbus Roman, as the real ones use a Times-like
  face. Every non-maths element is forced onto these fonts, because the
  server's Chromium has no system fonts. The site's practice and test
  questions use the same Nimbus Roman (`lib/book-font.ts`).
- **Running header and footer** come from CSS `@page` margin boxes (Chromium
  131+): title top-left and `Mongol Potential` top-right (from page 2), page
  number bottom-centre, `mongolpotential.com` bottom-right. SAT tests use
  named pages, so the top-right names the module. IB and ЭШ papers replace the
  margin boxes with their exam's own.

## Changing the layout

All print styling is `printCss()` in `lib/pdf/print-css.ts`, one base plus a
block per design:

- page size, margins, running header/footer: the `@page` rule
- working space under each problem: `.pp-with-space .pp-space { height }`
- answer key columns: `.pp-key-list { column-count }`
- figure size: `.pp-fig { max-width }`, `.pp-img { max-height }`
- SAT navy / site blue: `--navy`

Markup and wording (covers, banners, items, answer sheet, key, the Academy
line) are in `components/pdf/PrintSheet.tsx`; the SAT reference sheet is
`components/pdf/SatReferenceSheet.tsx`. Check a change locally:

```bash
PDF_PRINT_SECRET=dev npx next dev -p 3921
# sign a URL with lib/pdf/token.ts (same secret) and open it, or call
# renderPdf() from lib/pdf/render.ts; it uses /opt/pw-browsers/chromium
# (or CHROME_PATH) when not on Vercel.
```

## Deployment notes

- `@sparticuz/chromium@131.0.1` and `puppeteer-core@23.11.1` are kept
  external and traced into `/api/pdf` (`next.config.mjs`,
  `experimental.outputFileTracingIncludes`). The function runs on Node
  (`runtime = "nodejs"`, `maxDuration = 60`). The project is on Node 22.
- **Preview deployments** are behind Vercel login, so the server renderer
  cannot open the preview's print page unless "Protection Bypass for
  Automation" is enabled (`VERCEL_AUTOMATION_BYPASS_SECRET`). Without it,
  previews fall back to the browser print dialog. Production is not affected.
- The rate limit is in memory, per server instance. It stops a runaway loop,
  not a determined abuser.
- No watermark: the material is free since 23 Nov 2026, and printing a
  minor's email on a file meant to be shared is the privacy problem the
  watermark was supposed to prevent.
- No storage cache: renders take a few seconds, and caching would need a
  bucket and a migration. Revisit if `/api/pdf` shows up in usage.

Tests: `lib/pdf/pdf-export.test.ts` (parsing, token, numbering, the four
designs' models, IB mark totals, ЭШ points, and the route's
401/400/404/429/503 paths).
