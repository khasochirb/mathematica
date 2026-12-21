# PDF export (worksheets)

A signed-in student can download any problem-bank unit, course exam, ЭШ
paper, SAT practice test or IB paper as an A4 PDF. The button sits next to
the unit title on bank pages, under each paper in the course-exam and ЭШ test
lists, on each row of the SAT test list and next to each IB paper.

## Four designs (Dec 2026)

Khas sent three SAT booklets as the target look and asked for IB and ЭШ to
follow their own exam papers. `Sheet.style` picks one:

| style | used for | looks like |
|---|---|---|
| `sat` | SAT bank units, SAT practice tests | a printed Digital SAT booklet: bold title, navy subtitle, parts table, navy part banners, black number tabs, `Answer:` boxes for SPR, Module banners with directions, STOP boxes, the formula reference sheet |
| `ib` | IB bank units, IB papers | an IB paper: course/level/paper cover, candidate-number boxes, instructions, `[Maximum mark: N]`, part marks `[2]` in the right margin, dotted answer lines in Section A. The cover says it is a Mongol Potential paper in the IB format, not produced or endorsed by the IB; no IB logo or wording copied |
| `esh` | ЭШ papers | the ЭШ booklet: cover with name and registration boxes and instructions, I хэсэг in two columns with points under each number, II хэсэг with boxed slots, a bubble answer sheet (Хариултын хуудас) |
| `standard` | every other bank unit and course exam | the SAT booklet structure in the site's blue, sans throughout |

Brand: the logo sits in the top-right corner of page 1; every page footer
carries `mongolpotential.com`, the header says `Mongol Potential` (or the
section, on full tests). No watermark, on purpose: a tint behind maths
fights the figures and photocopies badly.

Bank worksheets take the site's first N problems (10/20/40, default 20) and
group them into parts by level, easier to harder. Each answer in the key
carries the problem's number on the site (`site #12`) so its step-by-step
solution can be found. **There is no "all" option any more:** a unit holds up
to 432 problems, and those PDFs were what failed in production (too large and
slow for the server's limits). A SAT test prints Module 1 and the harder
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
DownloadPdfButton (client) ── POST /api/pdf {source, lang, answers, space, nameLine}
                                   │  1. login required (lib/server-auth), else 401
                                   │  2. options parsed strictly (lib/pdf/options.ts), else 400
                                   │  3. source must exist (lib/pdf/sheet.ts), else 404
                                   │  4. 20 exports / account / hour, else 429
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
- **Numbering.** Bank units pick from the browse page's order
  (`lib/bank-slots.ts`, shared with `BankBrowser`) with its option shuffle
  (`seededOptionOrder(v, v.id)`), are numbered 1..N through the parts, and
  print `site #` in the key. A unit written to the problem-bank manual
  (every form has a lettered `part`) prints part by part instead: A, B, …,
  Challenge last, each part's one-line instruction under its banner, and an
  even share of each part spread along its ramp, easiest and hardest included. Exams use authored order; ЭШ, SAT and IB papers
  their own numbers (ЭШ Section 2 as `2.1.1`).
- **Fonts:** Tinos (a Times face) for text and Arimo (a Helvetica face) for
  headings, tabs and boxes, both Latin + Cyrillic (Ө ө Ү ү), embedded via
  `next/font`. They match Khas's tutoring booklets (pdfTeX: Nimbus Roman,
  Nimbus Sans, Computer Modern maths; KaTeX is already Computer Modern). The
  IB paper alone keeps Arimo for its text, as a plain sans paper. Every non-maths element
  is forced onto them, including figure labels and the Cyrillic fallback spans
  inside KaTeX, because the server's Chromium has no system fonts.
- **Running header and footer** come from CSS `@page` margin boxes (Chromium
  131+): title top-left and `Mongol Potential` top-right (from page 2), page
  number bottom-centre, `mongolpotential.com` bottom-right. Full tests (SAT
  test, IB paper, ЭШ) use named pages, one per section, so the top-right
  names the section ("Module 1", "Section B", "Хариу").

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
