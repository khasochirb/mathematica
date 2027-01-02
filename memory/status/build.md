# Status — Build

The single code-writing chat. Owns routes, nav, pages, app logic, migrations,
schema, health probes, `data/`, `scripts/`, the skill graph and items.
Security reviews and gates but never applies.

Supersedes `memory/status/design-and-structure.md` and
`memory/status/content.md`, both of which stay in the repo as history. Write
**only this file**; read all of them. Newest entry at the top.

Design's closing handover (436 lines, `676c4c2`) is the reference document for
routes, the FLAG-010 diagnosis and the 011 verification. Read it before
touching any of those; it is not summarised here.

---

## 2027-01-02 landing page — mode: ship
**Did:** Khas: the landing page graphs looked ugly; after eight graph ideas they asked for the real product and picked layout 1. Hero is now centred over a blue stage with real screens (`components/landing/ProductStage.tsx`, captures in `public/landing`, one set per language). The lower score graph is a real results screen with new text. `lib/score-projection.ts` and its test removed with the graphs.
Then, as asked: new headline (self-learning and practice platform for every level) and a "don't know where to start? take any test" prompt (`components/hub/TakeAnyTest.tsx`) at the end of the landing page and the top of the problem bank.
**Landed where:** branch `claude/grade-6-math-verify-xe1tak`, together with the one-font change. NOT deployed, no migration.
**Checked:** build, tsc, all vitest, mn-terms; looked at 1440, 768, 390 and 360, both languages, dark at 1440.
**Blocked on:** Khas to approve the new Mongolian text and say deploy.
**Others should know:** the captures are pictures: re-capture them when the test, problem bank or results screens change.

## 2027-01-02 07:30 UTC — mode: ship
**Did:** Khas: every visible text outside the maths content in one font, the menu too. Menu now has the size, weight and spacing of the other text; title spacing evened out; arrows, signs and ₮ come from Inter (`lib/ui-font.ts`); the traditional-script footer line is a drawn SVG.
**Landed where:** branch `claude/grade-6-math-verify-xe1tak`. NOT deployed, no migration.
**Checked:** font actually drawn measured on 32 pages: only Inter outside maths content, except one emoji in a testimonial. vitest 1181 + 759, tsc 0, build 0, 64 PDF pages identical to before the redesign.
**Blocked on:** Khas to say deploy.
**Others should know:** nothing that changes their work.

## 2027-01-01 12:00 UTC — mode: ship
**Did:** Design update asked for by Khas. (1) Two fonts on the site: Inter for the interface, the book face for problems. (2) Every test (ЭШ, SAT, IB, course exams, unit tests, placement) is built from `components/test/TestKit.tsx`, and every test list from `TestList.tsx`: same start page, bar, buttons, results. (3) `/math`: grades in one row, subjects in three ordered columns, year-end exams beside their courses.
**Landed where:** branch `claude/grade-6-math-verify-xe1tak` (e68104b); merged to main and DEPLOYED 2 Jan 2027 on Khas's word (c1f466e, dpl_7KxFrwnUSagMpEzSSaQTqDgZ73Ax READY). No migration.
**Checked:** vitest 1181 + 759, tsc 0, build 0, mn-terms clean; all six tests walked start to results in Mongolian at 1280 and 390, and in English dark at 1280; 64 PDF pages pixel-identical to main.
**Blocked on:** nothing. /math, the SAT list and the ЭШ 2025A page checked on the live site; no runtime errors.
**Others should know:** New test pages supply data to the kit and never draw their own buttons, clock or frame (`scripts/verify-test-structure.test.ts`, `scripts/verify-two-fonts.test.ts`). An ЭШ test other than the first past paper now always asks for sign-in at Start; before, the unfiltered list let some through. Placement has no Previous, Flag or question list because it picks each question from the last answer.

## 2026-12-28 00:30 UTC — mode: content
**Did:** 22 older Mongolian lessons corrected through their tables in `i18n/mn-tables/`: «хэв маяг» for pattern is «зүй тогтол» in every form, a driving or running style is «арга барил», one «диаграм» is «диаграмм». No maths changed. `verify:mn-terms` is clean for the first time; it now fails on any ending or capitals of the old word, and on a held-back file.
**Landed where:** merged to main and live, commit `e031cf0`, deployment `dpl_FAQjhHT3BEn2cSziCtxxC79G1ma5` READY, on Khas's yes. Verified live: the Grade 8 lesson script serves «зүй тогтол» and no «хэв маяг», health flags unchanged (008 "unknown" as before), no runtime errors. No migration. Rollback target: `4b6986b`.
**Blocked on:** nothing
**Others should know:** lesson pages load their Mongolian from a script file, so a fetched lesson page only shows English; check the chunk instead.

## 2026-12-27 22:11 UTC — mode: content
**Did:** Integrated Math 3 problem bank rebuilt by kind: 8 units, 1,323 problems, Mongolian and English. This was the last course on the list. Every unit solved by a second checker (0 wrong keys; the trigonometry check was not fully blind, its checker had read the module first), then set a and most replaced kinds solved again, figures, PDFs, overflow and tests checked. With it: the answer checker reads f⁻¹ and g⁻¹ as functions, so g⁻¹(f⁻¹(x)) is no longer accepted for f⁻¹(g⁻¹(x)); the old im3 practice rules are gone.
**Landed where:** merged to main and live, commit `e4f0249`, deployment `dpl_EATueaBdfkX6g4GPBWavTyEmAyfU` READY, on Khas's yes. Verified live: the trigonometry unit serves the new problems, no `check` data in the page, health flags unchanged (008 "unknown" as before), no runtime errors. No migration. Rollback target: `5cf46b6`.
**Blocked on:** nothing
**Others should know:** `npm run verify:mn-terms` still fails, on 18 older lesson files in `data/genmath/` («хэв маяг» for pattern, one «диаграм»); no bank file fails it.

## 2026-12-27 08:42 UTC — mode: content
**Did:** Integrated Math 2 problem bank rebuilt by kind: 9 units, 1,482 problems, Mongolian and English. Every unit solved blind by a second checker (0 wrong keys), then set a and every replaced kind solved again, figures, PDFs, overflow and tests checked. Integrated Math 3 (8 units), the last course, started on the branch.
**Landed where:** merged to main and live, commit `6f362e2`, deployment `dpl_3uhTKDiWZSJz9Fb91DS5xziAz6uL` READY, on Khas's yes. Verified live: the circles unit serves the new problems, no `check` data in the page, health flags unchanged (008 "unknown" as before), no runtime errors. No migration. Rollback target: `249e61a`.
**Blocked on:** nothing
**Others should know:** Integrated Math 3 must not be deployed without Khas's word. A few older lessons still say «хэв маяг» where the banks say «зүй тогтол».

## 2026-12-27 02:31 UTC — mode: content
**Did:** Integrated Math 1 problem bank rebuilt by kind: 9 units, 1,464 problems, Mongolian and English. Every unit solved blind by a second checker (0 wrong keys), then set a and every replaced kind solved again, figures, PDFs, overflow and tests checked. With it: the slope is k in the Mongolian of 254 older problems (nine courses), "trapezoid" in the English of seven older banks (IB keeps "trapezium"), and the answer checker reads lone ≤/≥ and one-line fractions. Integrated Math 2 (9 units) started on the branch.
**Landed where:** merged to main and live, commit `119d422`, deployment `dpl_9ucWYrpdnW7513krwED1RJpjLA1W` READY, on Khas's yes. Verified live: the data unit serves the new problems, no `check` data in the page, health flags unchanged (008 "unknown" as before), no runtime errors. No migration. Rollback target: `6200760`.
**Blocked on:** nothing
**Others should know:** Mongolian variants with slope k carry `"slopeK": true`; the gate in `scripts/i18n/mn_bank.py` uses it. Integrated Math 2 must not be deployed without Khas's word.

## 2026-12-26 13:50 UTC — mode: content
**Did:** Vectors and Matrices problem bank rebuilt by kind: 8 units, 1,317 problems, Mongolian and English. Every unit solved blind by a second checker (0 answer mismatches), then a third re-solved, figures, PDFs, overflow and tests checked. With it: matrix answers typed into a grid of boxes, a named vector has a direction (CB is not BC), a unit may touch its number («2кг»), and the orange lines of figures print orange instead of brown in every course's PDFs. Integrated Math 1 (9 units) started on the branch.
**Landed where:** merged to main and live, commit `5c93160`, deployment `dpl_491fUaTvS3HN43cJJw1zEobM3xGe` READY, on Khas's yes. Verified live: course page shows 1,317, the matrices unit serves the new problems, no `check` data in the page, health flags unchanged (008 "unknown" as before), no runtime errors. No migration. Rollback target: `3b3d430`.
**Blocked on:** nothing
**Others should know:** Integrated Math 1 is on the branch only and must not be deployed without Khas's word. Two lessons of this course still say «хэв маяг» where the banks say «зүй тогтол».

## 2026-12-26 12:20 UTC — mode: content
**Did:** Calculus problem bank rebuilt by kind: 6 units, 990 problems, Mongolian and English. Every unit solved blind by a second checker (0 answer mismatches), then a third re-solved, figures, PDFs, overflow and tests checked. The kit now refuses wrongly lettered parts. Vectors and Matrices (8 units) started on the branch.
**Landed where:** merged to main and live, commit `d0e53f2`, deployment `dpl_7WZ6cQBNnvXck5bLaPg77E97nHTp` READY, on Khas's yes. Verified live: course page shows 990, integrals serves the new problems, no `check` data in the page, health flags unchanged (008 "unknown" as before), no runtime errors. No migration. Rollback target: `87c46dd`.
**Blocked on:** nothing
**Others should know:** the branch adds matrix answers to the answer box (`components/bank/AnswerPrompt.tsx`, `lib/written-answer.ts`); not live until Khas says deploy.

## 2026-12-26 11:08 — mode: content
**Did:** Precalculus problem bank rebuilt by kind: 8 units, 1,329 problems, Mongolian and English. Every unit solved blind by a second checker (0 answer mismatches), then figures, PDFs, overflow and tests checked. Shared graph helpers in `scripts/pb/graph_kit.py`. Calculus (6 units) started on the branch.
**Landed where:** merged to main and live, code commit `a378596`, deployment `dpl_3wfbbUf52drYWx52P7r74PoE8i1G` READY, on Khas's yes. Verified live: course page shows 1,329, conics serves the new problems, no `check` data in the page, health flags unchanged (008 "unknown" as before), no runtime errors. No migration. Rollback target: `a24fa17`.
**Blocked on:** nothing
**Others should know:** `verify:mn-terms` still exits 1 only for «хэв маяг» in old lesson files under `data/genmath/`; the banks are clean.

## 2026-12-26 10:00 UTC — mode: content
**Did:** Probability and Statistics bank rebuilt by kind (12 units, 1,983 problems, MN+EN), every unit solved blind by a second checker, no wrong key; a few impossible or unclear problems replaced. Answer checker: "70%" typed for a key of 70 is shown for comparison instead of marked wrong. The bank gate allows figures made only of dots. Deployed on Khas's yes. Precalculus bank started on the branch.
**Landed where:** production, `ae41233` (dpl_6cntgzqqfGVUVxJBfmbJ9xD2PTqg, READY; live practice page serves the new problems with no `check`, no runtime errors). Roll back to `026016a`. No migrations. Precalculus: branch `claude/grade-6-math-verify-xe1tak` only.
**Blocked on:** nothing. A signed-in PDF download on the live site is still to be tried by Khas.
**Others should know:** Precalculus must not be deployed without Khas's word.

## 2026-12-26 07:05 UTC — mode: content
**Did:** Solid Geometry bank rebuilt by kind (6 units, 993 problems, MN+EN), every unit solved blind by a second checker, no wrong key; one kind had impossible sizes and was replaced before release. Answer checker reads sizes with π or a root and a Mongolian unit. A broken character in the Mongolian cylinders-and-cones lesson fixed. Deployed on Khas's "yes". Probability and Statistics bank started on the branch, with shared diagrams in `scripts/pb/chart_kit.py`.
**Landed where:** production, `51cec16` (dpl_HBWJeJL3YR6bxTzwTkQ3kx1TG8mS, READY; live practice page serves the 165 new sphere problems with no `check`, health flags as before, no runtime errors). Roll back to `c03b837`. No migrations. Probability and Statistics: branch `claude/grade-6-math-verify-xe1tak` only.
**Blocked on:** nothing. A signed-in PDF download on the live site is still to be tried by Khas.
**Others should know:** Probability and Statistics must not be deployed without Khas's word. Some Solid Geometry lessons still say «шоо» and «туяа» where the bank says «куб» and «цацраг».

## 2026-12-26 05:35 UTC — mode: content
**Did:** Trigonometry bank rebuilt by kind (6 units, 990 problems, MN+EN), every unit solved blind by a second checker, no wrong key. Answer checker reads Greek letters, `ktgα`, waves typed without brackets and speeds with their unit. Deployed on Khas's "yes continue". Solid Geometry bank started on the branch; the kit now draws any convex solid to scale with its hidden edges (`poly3_fig`).
**Landed where:** production, `d49ccc0` (dpl_GsLND8CfDbS1mnaX5it4ojGeiCyK, READY; live practice page serves the 165 new problems with no `check`, health flags as before, no runtime errors). Roll back to `116d1ad`. No migrations. Solid Geometry: branch `claude/grade-6-math-verify-xe1tak` only.
**Blocked on:** nothing. A signed-in PDF download on the live site is still to be tried by Khas.
**Others should know:** Solid Geometry must not be deployed without Khas's word.

## 2026-12-25 09:40 UTC — mode: content
**Did:** Geometry bank rebuilt by kind (13 units, 2,154 problems, MN+EN), every unit solved blind by a second checker. The build ran out of memory with it in, so banks are now read from disk when a page needs them (`lib/bank-file.ts`) instead of static imports, and stored one problem per line (`scripts/bank_json.py`; 104 to 60 MB). Answer checker reads geometry names, sums of angles and `=>`. Deployed on Khas's "yes". Trigonometry bank started on the branch.
**Landed where:** production, `dd976d8` (dpl_3HVk3kncrvHvaygRm6AUou2EeCx4, READY; live page and health flags checked, no runtime errors in the first minutes). Roll back to `988ba79`. No migrations. Trigonometry: branch `claude/grade-6-math-verify-xe1tak` only.
**Blocked on:** nothing. A signed-in PDF download on the live site is still to be tried by Khas; it now reads the bank files at run time.
**Others should know:** Security: until this deploy the static browser chunk of `/math/print` held every problem bank with its answers (`PrintSheet`, a client component, imported a helper from `lib/pdf/sheet.ts`). Fixed; `lib/bank-split.test.ts` now follows client imports, and `lib/bank-file.ts` uses `fs`, so a client import fails the build. `next build` peaks near 6 GB instead of 11.

## 2026-12-25 00:10 UTC — mode: content
**Did:** Algebra 2 bank rebuilt by kind (8 units, 1,338 problems, MN+EN), every unit solved blind by a second checker; answer checker now reads root indices, log bases and swapped sides; «эзэлхүүн» spelled one way. Deployed on Khas's "deploy Algebra 2 when ready". Geometry bank started on the branch (figure marks and solids in the kit).
**Landed where:** production, `889ab9e` (dpl_C6zNuEzDGBCqqqs99BJ5NCfqg6yT, READY; live page and health flags checked, no runtime errors). Roll back to `a63b705`. Geometry: branch `claude/grade-6-math-verify-xe1tak` only.
**Blocked on:** nothing
**Others should know:** `next build` now peaks near 11 GB of memory because every bank is a static import; run it alone. Geometry must not be deployed without Khas's word.


## 2026-12-24 23:40 UTC — mode: content
**Did:** rebuilt the Algebra 1 problem bank by kind: 8 units, 1,323 problems, Mongolian and English, each unit solved blind by a separate checker. Answer marking now accepts swapped equation sides, sets without braces, and "all real numbers" for "any number".
**Landed where:** production, commit `7fcfa2c` (deployment `dpl_8Rgss7xFBM3msLrDMmETXNeCmeRG`), rollback target `56b67eb`. Verified live: `/math/problem-bank/algebra-1/inequalities` serves the new problems, no runtime errors in the hour after. No migrations.
**Blocked on:** nothing. Algebra 2 is being written on `claude/grade-6-math-verify-xe1tak`, not deployed.
**Others should know:** `/api/health/flags` still reports `migration_008_student_profiles: unknown`, as before. Signed-in pages were tested locally only.

## 2026-12-24 04:20 — mode: ship
**Did:** deployed the IB SL and HL problem banks and the answer-marking changes (commit 255a4e5), on Khas's request ("start the IB banks and deploy when ready"). Rollback target: 7cb1eaa.
**Landed where:** merged to main; production. No migration.
**Blocked on:** nothing
**Others should know:** signed-in pages were checked locally only.

## 2026-12-24 04:10 — mode: content
**Did:** rebuilt both IB AA banks by kind: SL 5 units, 1,200 problems; HL 5 units, 1,077 problems, English only, British spelling. Generators in `scripts/pb/gib_sl/` and `scripts/pb/gib_hl/`, run with `kind_banks_tutor.py ib-sl|ib-hl`. Each unit was solved blind by a separate checker; no key was wrong. `lib/written-answer.ts` now reads intervals for inequalities, cube roots, cis, `5.07x10^-5`, `cos π/9`, bracketed pairs, and compares very small numbers by relative size. Pairs of named constants are read in the order asked.
**Landed where:** main
**Blocked on:** nothing
**Others should know:** the subject course banks (Algebra, Geometry, Calculus and so on) are the last ones in the old style.

## 2026-12-24 03:20 UTC — mode: ship
**Did:** deployed on Khas's word ("deploy it when the SAT bank is ready"): the SAT problem bank, plus answer checker fixes that apply to every bank: a bare 67 is right for 67%, "8, 0" is right for two values 0 and 8, typed θ is read, a degree sign inside a fraction no longer breaks marking. Grade 12 vectors show a real skill line in place of one stray letter; Grade 8 solutions show "5 = 5" whole. Checked live: /practice/sat/bank/circles serves the new problems, homepage 200, no runtime errors in the last hour, health flags as before.
**Landed where:** production, commit be70bbe, deployment dpl_DfjiN8RRFwCqTt41has6UsyLUy2A. Rollback target: 03d8ccf.
**Blocked on:** nothing
**Others should know:** no migrations, no new routes. Closes the "Blocked on" of the entry below.

## 2026-12-24 03:10 UTC — mode: content
**Did:** SAT problem bank rebuilt by kind: 20 units, 2,643 problems, English with American spelling. Every problem solved by an independent reader without the key; one question had a wrong key as worded and is fixed, the rest were wording and feedback. Generators in scripts/pb/gsat/, built with `kind_banks_tutor.py sat`. SAT exam sheets list number options in ascending order.
**Landed where:** branch claude/grade-6-math-verify-xe1tak, be70bbe.
**Blocked on:** nothing
**Others should know:** bank_kit has an English-only mode (`ENGLISH = True`, `E(...)`) ready for the IB banks, which are next on Khas's word and still in the old style. The unit ids are unchanged, so course links and bank skills hold.

## 2026-12-24 02:35 UTC — mode: ship
**Did:** deployed on Khas's word: the Grade 12 problem bank (1,308 problems), tables that fit their column on every bank page, the wider answer checker, axis names on graphs. Live checks: the Grade 12 list and the vectors page answer 200 with the new content, `/api/bank/mixed` signed out gives 401, no runtime errors. The signed-in walk was done locally, not on production.
**Landed where:** production, commit 7998049, deployment dpl_BSKQgKaFTmQGob5K6hdnghLTXPVT. Rollback target: 55b5cb3.
**Blocked on:** nothing
**Others should know:** no migrations. Closes the "Blocked on" of the entry below. Grades 6 to 12 are now all rebuilt by kind.

## 2026-12-24 02:20 UTC — mode: content
**Did:** Grade 12 problem bank rebuilt by kind: 7 units, 436 kinds, 1,308 problems, both languages. Every problem re-solved by an independent reader without the key; one wrong key (vectors) and one problem with many valid answers (limits) found and fixed, plus wording. The answer checker now reads signed infinity, tg/ctg, and answers that start with f'(x) = or y' =. Graphs can name their axes. Tables wider than their column are set smaller on the bank pages; on live Grade 6, 7 and 9 pages they run into the next problem today. Gates: vitest, tsc, build, verify:bank (37,007 variants); overflow measured on the Grade 6 to 12 unit pages.
**Landed where:** branch claude/grade-6-math-verify-xe1tak, a1d6290. NOT deployed.
**Blocked on:** Khas's word to deploy.
**Others should know:** no migrations, no new routes. The table fix is lib/fit-tables.ts and ships with Grade 12.

## 2026-12-24 01:30 UTC — mode: ship
**Did:** deployed on Khas's word: the Grade 11 complex number wording fix. Checked live, no runtime errors.
**Landed where:** production, commit b955ef3, deployment dpl_31grNfHW57q4T7fSyDc2Y8nZaLyU. Rollback target: e8dad4a.
**Blocked on:** nothing
**Others should know:** closes the "Blocked on" of the entry below. Grade 12 (content mode) started after this, on Khas's word, on the branch; it gets its own entry.

## 2026-12-24 01:20 UTC — mode: ship
**Did:** deployed on Khas's word ("yes" to deploying both): the Grade 11 problem bank (1,275 problems), the faster bank pages and the answer checker fix. Live checks: Grade 11 list, a unit and mixed page answer 200 with the new content; `/api/bank/mixed` signed out gives 401; no runtime errors in the first minutes. The signed-in walk was done locally, not on production.
**Landed where:** production, commit de65194, deployment dpl_F8EiqVsmSzGAAP36uBhp7TRZSAuk. Rollback target: 490d25c.
**Blocked on:** Khas's word to deploy 7d116a4 (branch only): Mongolian grammar in one Grade 11 complex number kind (3 problems) and brackets in four solutions. No answers change; all gates pass, no new `next build` run.
**Others should know:** no migrations. The two entries below say "NOT deployed"; both are live now. FLAG-009, 002, 003 and 012 (text only) are still listed open.

## 2026-12-23 18:35 UTC — mode: content
**Did:** Grade 11 problem bank rebuilt by kind: 7 units, 425 kinds, 1,275 problems, both languages. Every problem re-solved without the key by an independent reader; two impossible trigonometry problems found and fixed. The answer checker marked `-f(x)` right for `f(-x)` and cm² right for cm; both fixed with tests. Old grey figure cards lose their box in the bank (Grades 6 to 8 too). Gates: vitest 1,514, tsc, build, verify:bank.
**Landed where:** branch `claude/grade-6-math-verify-xe1tak`, on top of the page-speed fix. NOT deployed.
**Blocked on:** Khas saying deploy
**Others should know:** no routes or migrations. `verify:mn-terms` still fails on old lesson files only, none in the banks. Orphaned nothing: the old Grade 11 problems were replaced, as in Grades 6 to 10.

## 2026-12-23 19:20 UTC — mode: ship
**Did:** the slow problem bank pages. Every bank page sent the whole course; now the unit list sends names and counts, a unit page its own unit, and mixed practice fetches one set from `GET /api/bank/mixed` (signed-in only). Grade 10 list 197 KB to 14 KB compressed; largest page 6.1 MB to 0.9 MB. Side effect: "similar problem" on the mixed page now stays inside the problem's kind.
**Landed where:** branch `claude/grade-6-math-verify-xe1tak` (b14c430). NOT deployed.
**Blocked on:** Khas saying deploy
**Others should know:** no page routes or migrations. New bank pages must pass topics through `lib/bank-payload.ts` (a test fails otherwise). Security: one new read-only API route, checks the session with `getAuthUser` and fails closed. Grade 11 authoring (content mode) started after this and gets its own entry.

## 2026-12-23 17:35 UTC — mode: ship
**Did:** deployed on Khas's word ("Deploy both"): the tidied ЭШ, SAT, IB, courses and problem bank pages, and the Grade 10 bank by kind (1284 problems).
**Landed where:** production. `59219bb..afacd4e`, deployment `dpl_3nNFdwyG2P2WVibt2PQYegDt6HHi` READY. Live pages fetched: the three hubs, /math, /math/problem-bank, bank 10 and one of its units. No runtime errors in 3 hours. Gates: vitest 1492/1492, tsc 0, build, verify:bank, verify:genmath, 54 ЭШ files with 0 errors.
**Blocked on:** nothing
**Others should know:** no migrations. Found, not fixed: `/math/problem-bank/[topic]` sends every problem of the course to the browser (1 to 2 MB of HTML) though it only shows unit titles and counts. It predates this deploy. Signed-in pages were not checked on production.

## 2026-12-23 16:00 UTC — mode: ship
**Did:** Khas asked for the hub and courses pages to be tidied. ЭШ, SAT and IB now share one skeleton (progress, three doors: course / problem bank / practice PDFs, then the tests once). Removed on Khas's call: the general-maths card on SAT, the tests buttons, the coming-soon block on ЭШ. Also removed the same general-maths card from IB's Learn page. /math and /math/problem-bank are grouped by grade, subject and integrated year. Fixed on the way: Integrated Math 3 was described as three units (it has eight), the bank counted test-only problems, the ЭШ drill opened on a disabled choice.
**Landed where:** branch `claude/grade-6-math-verify-xe1tak` (8b45315). NOT deployed. Grade 10 by kind is on the same branch, also not deployed.
**Blocked on:** Khas saying deploy
**Others should know:** no routes added or removed, no migrations. `components/hub/HubKit.tsx` owns the skeleton and `lib/hub-consistency.test.ts` pins it. The ЭШ practice page moved to `components/esh/EshPractice.tsx`. New Mongolian labels are mine, written inline.

## 2026-12-23 15:00 UTC — mode: content
**Did:**
- Grade 10 problem bank rewritten by kind: 7 units, 428 kinds, 1284 problems, both languages (`scripts/pb/g10/`).
- Every problem solved again from the Mongolian by a reader who did not write it (12 of them not fully blind): no wrong key. Feedback and wording fixed.
- Found and fixed a hang: `pickSheets` looped forever when a part had a level outside 1..3. No published grade had one; `bank_kit.Part` now refuses it and `lib/worksheet.test.ts` covers it.
- Checked: verify:bank, 1489 vitest, tsc, build; 14 booklets (7 units, two languages) measured for overflow, the Mongolian ones looked at. Not looked at: signed-in unit pages.
**Landed where:** branch `claude/grade-6-math-verify-xe1tak` (d52cdfa). Not on main, not deployed. No migration.
**Blocked on:** Khas's word to deploy Grade 10.
**Others should know:** Grades 11 and 12 not started; Khas asked for the next grade only.

## 2026-12-23 14:25 UTC — mode: ship
**Did:**
- Deployed the Grade 6, 7 and 9 problem banks, shared figure and `MathText` fixes, small Grade 8 wording fixes, and answer-checker changes. Khas gave the word.
- Before it: every problem in Grades 6, 7 and 9 was solved again from the Mongolian by a reader without the key. One wrong key and one false worked solution found and fixed, plus feedback and wording.
- Answer checker: a bare number is accepted when the key carries a unit; an unfinished form listed as a mistake (45/100) is now marked wrong.
- Gates: verify:bank, 1474 vitest, tsc, build, verify:genmath, verify-practice-test --all-esh.
**Landed where:** main c7995c4, production `dpl_Ffyki8HGaet3oMtwSGs8qg91KoTc` READY. `/api/health/flags` and `/math/problem-bank` checked, no runtime errors in the hour. Not checked: signed-in pages. Rollback point 2bd5401. No migration.
**Blocked on:** nothing.
**Others should know:** Khas cannot read every problem, so the independent check is the review for Mongolian content. Grade 10 is being written on the branch and is not in this deploy.

## 2026-12-23 13:00 UTC — mode: content
**Did:**
- Grade 6 problem bank rewritten by kind: 10 units, 575 kinds, 1725 problems. Grade 9: 7 units, 410 kinds, 1230 problems. Both languages (`scripts/pb/g6/`, `scripts/pb/g9/`).
- Shared drawing code: line names outside the grid, point letters clear of lines, readable axis numbers, no dashes under factor-tree numbers. `MathText`: `|-3|` spacing, an opening quote stays with its formula. These touch every grade.
- Checked: verify:bank, 1468 tests, tsc, build; a 60-problem PDF of all 17 units measured for overflow and looked at in Mongolian. Not looked at: the signed-in unit pages on the site.
**Landed where:** branch `claude/grade-6-math-verify-xe1tak` (8d9ab64). Not on main, not deployed. No migration.
**Blocked on:** Khas reading the Mongolian of Grades 6, 7 and 9, then the word to deploy.
**Others should know:** Khas said stop at Grade 9. Do not start 10, 11 or 12 without a new word; this replaces the order in the entry below.

## 2026-12-23 11:58 UTC — mode: content
**Did:**
- Grade 7 problem bank rewritten by kind: 7 units, 397 kinds, 1191 problems, both languages (`scripts/pb/g7/`, run by `scripts/pb/kind_banks_tutor.py`).
- Figures: circles, arcs and polygons in geometry drawings, plain squared paper, larger chart labels. Bank PDF tables wider than their column are printed smaller (they ran into the next column).
- Checked: verify:bank, 1432 tests, tsc, build; 23 PDFs measured for overflow, the 100-problem booklets and the 40-problem unit sheets looked at.
- Grade 6 (10 units) started; not finished.
**Landed where:** branch `claude/grade-6-math-verify-xe1tak` (41a6af5). Not on main, not deployed. No migration.
**Blocked on:** Khas reading the Grade 7 Mongolian, then the word to deploy.
**Others should know:** order after Grade 6 is 9, 10, 11, 12, the separate courses, then SAT and IB in English.

## 2026-12-23 11:26 UTC — mode: ship
**Did:**
- Deployed on Khas's word ("it's good to deploy"), which also approved the waiting Mongolian: practice PDF generator, write-in practice, SAT/IB/ЭШ paper designs, dense problem bank layout, Grade 8 rewritten by kind, Algebra 2 radicals, footer.
- Production checked: deployment READY, `/api/health/flags` answers, problem bank pages serve the new Grade 8 content, no runtime errors in the first minutes.
- NOT checked on production: making a PDF while signed in (needs an account; checked locally only).
**Landed where:** production, 5f85225..9947e40 (`dpl_ELFj8yoeKFf2VhYb75y49fDAVzc8`). Rollback point: 5f85225. No migration.
**Blocked on:** nothing.
**Others should know:** next is a content session on the same branch: the other grades and courses rewritten by kind, Grade 7 first. It stays off main until Khas says deploy.

## 2026-12-23 10:58 UTC — mode: content
**Did:**
- Khas confirmed the bank PDF design: the 100-problem Grade 8 sheet (lettered parts, blue headings). Treat that layout as settled.
- 40-problem sheets of one topic had dropped the part headings; they keep them now (`MIN_PART` 4 in `lib/pdf/sheet.ts`). Sheets tighten slightly when that saves a page.
- One linear functions problem printed only "?" in Mongolian; fixed, and the generator and `verify:bank` now fail on a missing question.
- Gates: vitest 1416/1416, tsc, build, verify:bank. Sheets rendered and viewed.
**Landed where:** branch `claude/grade-6-math-verify-xe1tak` (9b07c0c). NOT deployed. No migration.
**Blocked on:** Khas: the deploy word, and approval of the new Mongolian.
**Others should know:** nothing new.

## 2026-12-23 07:34 UTC — mode: content
**Did:**
- Grade 8 problem bank: the six remaining units rewritten by kind (real numbers, exponents, roots, linear functions, systems, scatter plots). 322 kinds, three number sets each, 966 problems, MN and EN. A sheet shows every kind once before repeating one.
- Small code changes the content needed: coordinate-plane figure, kind-aware picking (`lib/worksheet.ts`), lone `<` `>` `=` accepted as a typed answer, level columns per page in bank PDFs, short formulas no longer break across lines (site-wide, `MathText`), and figure-shape and "worded question" checks in `verify:bank`.
- Gates: vitest 1416/1416, tsc, build, verify:bank, verify:exams, verify:genmath, `mn_bank.py check` on all six. After the last text fix (one full stop) only the bank gates and four bank test files were re-run. Unit pages walked locally with a stand-in sign-in, not a real account. verify:mn-terms still fails on old «хэв маяг» hits in `data/genmath/`.
**Landed where:** branch `claude/grade-6-math-verify-xe1tak` (c3d12d5). NOT deployed. No migration.
**Blocked on:** Khas: the deploy word, and approval of the new Mongolian problems and UI wording.
**Others should know:** only Grade 8 and Algebra 2 radicals have rich problems; every other course still repeats one sentence with new numbers. How to write a unit by kind is in the `problem-bank-authoring` skill.

## 2026-12-23 06:35 UTC — mode: ship
**Did:**
- Problem bank relaid out after Khas's two finals-review PDFs: lettered parts, A1/A2 numbering, side by side. New PDF style `bank` (40/60/80/100 problems, default); the 10-30 sheet with answer boxes is now "Worksheet".
- Unit and mixed pages on the site use the same parts and numbers (`bankParts()` in `lib/bank-slots.ts`; `buildSlots` is gone). A problem opens in place when clicked.
- Gates: vitest 1400/1400, tsc, build. After that run only one print-CSS line changed (build, tsc and the PDF tests re-run). Walked locally with a stand-in sign-in.
**Landed where:** branch `claude/grade-6-math-verify-xe1tak` (7f51a97). NOT deployed. No migration.
**Blocked on:** Khas: the deploy word, and approval of the new Mongolian wording.
**Others should know:** content gap: outside Grade 8 linear equations and Algebra 2 radicals, a part is mostly one sentence with new numbers, which the denser layout makes obvious. Needs a content session.

## 23 Dec 2026 05:45 UTC — mode: ship
**Did:**
- Practice is write-in everywhere (bank, runner, mixed, SAT/IB topic practice, practice PDFs). Multiple choice only in tests and exams. `lib/bank-practice.ts` makes the practice version of a bank, `lib/written-answer.ts` marks typed answers; unclear ones the student compares and marks (`self_marked`).
- Square option letters on every test page and PDF (ЭШ PDF prints plain `A.` like the real booklet). Practice and test questions in Nimbus Roman.
- ЭШ PDF rebuilt from the official 2026 booklet (eec.mn, variant A, layout only). IB PDF redone from knowledge of the format: ibo.org refuses automated visitors, so NOT compared with a real paper. On-screen IB test page unchanged.
- Fixed: SAT problems with a data table printed raw `| a | b |` text (72 strings in the bank, 13 in lessons; live on production until deploy). Fixed about 24 problems that had two correct choices.
- Gates: vitest 1399/1399, tsc, build, verify:bank, verify:genmath pass. verify:mn-terms fails only on hits in files this work did not touch. Walked locally with a stand-in sign-in, not a real account.
**Landed where:** branch `claude/grade-6-math-verify-xe1tak` (ed8d5b6). NOT deployed. No migration.
**Blocked on:** Khas: the deploy word, and approval of the new Mongolian wording.
**Others should know:** new personal cloud environment "mathematica" allows eec.mn and ibo.org. Nimbus fonts are AGPL v3 with a document-embedding exception (`assets/fonts/nimbus/`).

## 2026-12-23 03:05 — mode: ship

**Did:**
- Practice PDF generator (hub, subject, unit, mixed pages): topics, mix or exam; 1-6 different PDFs; 10-30 problems; MN or EN. No problem repeats within a set.
- On-screen mixed practice at `/math/problem-bank/<subject>/mixed` (nested, no new top-level route), regenerate button on each problem.
- New worksheet design; geometry labels no longer sit on lines (shared diagram component, so lessons change too).
- «Үгэн бодлого» is now «өгүүлбэртэй бодлого» everywhere, enforced by `mn_terms.py` (a small content fix Khas ordered, carried in this ship session). Stars removed from the Grade 8 sample pack (v2).
**Checked:** tsc, vitest 1275/1275, verify:bank, verify:genmath, build; signed-in walk on a production build against a local stand-in for auth. Real Supabase sign-in not exercised. `verify:mn-terms` still fails on the older «хэв маяг» hits only.
**Landed where:** branch `claude/grade-6-math-verify-xe1tak` at `f561121`. Not merged, not deployed. No migration.
**Blocked on:** Khas: read the new Mongolian UI/PDF wording, then the deploy word.
**Others should know:** PDF limit is 40 per account per hour (was 20). `/api/pdf` source kind `bank` is replaced by `set` (docs/pdf-export.md).

## 2026-12-23 02:26 — mode: content
**Did:** Built the sample topic pack the owner asked for ("Build Grade 8 sample"): `topic-packs/G8-ALG-04/`, Grade 8 linear equations in Mongolian. Seven PDFs: topic sheet, practice set (26), quiz (12), problem bank (97), and worked solutions for the last three. Rebuild steps are in `topic-packs/README.md`.
- An independent solver without the key matched every answer (97 bank, 26 practice, 12 quiz, 10 pre-check).
- It also found wording faults in the live bank unit. 22 problems reworded in the generator (the commit message says 23; 22 is right). No answers changed.
- `verify:bank`, tsc and vitest 1246/1246 pass.

**Landed where:** the branch @ `5049691`. NOT deployed; production still has the old bank wording.

**Blocked on:** the owner: corrections to the sample before any other topic is built, and review of the Mongolian.

**Others should know:** Grade placement was not checked against the official Grade 8 curriculum (no copy found; the repo has grades 10-12 only). The PDFs are files only: no route serves them.

## 2026-12-23 02:00 — mode: ship (migration)
**Did:** Applied `018_contact_messages.sql` to production on the owner's "Add contact table", via `apply_migration` (ledger `20261223015109 contact_messages`). The contact form now has somewhere to store messages.
- Verified: `anon` and `authenticated` are refused SELECT and INSERT (42501); `service_role` can insert. Test rolled back, 0 rows.

**Landed where:** the table is applied to production. The matching code is on the branch @ `f5bdf43`, NOT deployed: `contact_messages` in `SERVER_USER_TABLES`, a health sentinel, FLAG-011 closed. tsc and vitest 1246/1246 pass.

**Blocked on:** the owner: a deploy word for that small commit; a test message through the live form (not tested end to end).

**Others should know:** until it deploys, account deletion still removes these rows through the FK cascade; it just does not count them in its check. Messages are stored, not emailed, so someone has to read the table.

## 2026-12-23 01:50 — mode: ship (deploy)
**Did:** Deployed the polish pass on the owner's "Deploy now".
- Range: `37a2c2b..ac6a03e` → READY (`dpl_DDeQiAKH5PZQH1gUqTmzJGbJv1Yx`).
- Rollback point: `dpl_2jtBwYhVHU1Za9Y2KdUhgC16NApR` (37a2c2b).

**Verified on production:** home renders; `/practice/esh/progress` and `/practice/sat/progress` reach their reports; a new ЭШ figure is served; `/api/health/flags` shows 019, 020 and 022 applied; no runtime errors in the past hour, though the new build had only just gone live. Not checked signed in: lessons, PDF download, the first logged attempt.

**Landed where:** main = production = branch @ `ac6a03e`, plus this entry.

**Blocked on:** the owner: footer Mongolian approval; FLAG-011 (contact form).

**Others should know:** supersedes "NOT deployed" in the entry below. 020's false "missing" is resolved.

## 2026-12-23 01:40 — mode: content, then ship fixes (owner asked for one polish pass over both)
**Did:**
- Bank: signs, coefficients and degrees typeset properly (3,920 variants) by a post-pass, `scripts/pb/tidy.py`. EN and MN regenerated.
- PDFs: diagrams print complete, no stranded headings, tidier answer keys.
- Course exams: answer letters balanced; all 15 rebuilt EN and MN.
- ЭШ practice: 18 missing figures drawn (`scripts/test-figures/esh-practice-missing.py`). 1B Q33 had a wrong key (D, now E). 5B Q27, 7A Q34 and 3B Q20 were ambiguous and are fixed. Past-paper subtopics are in Mongolian.
- Site walk (148 routes, EN and MN) found, now fixed: the three Progress tabs and `/eysh-analytics` crashed (redirects moved to `next.config.mjs`); grade 10-12 lesson, practice and test pages ignored Mongolian; unit descriptions showed raw `$...$`; the problem card overflowed on phones.

**Landed where:** branch `claude/grade-6-math-verify-xe1tak` @ `1bbe670`, pushed. NOT deployed. The crashes above are still live in production until it is.
- Gates: tsc, vitest 1246/1246, verify:bank, verify:genmath, verify:ptest --all-esh (0 errors), verify:exams, build. 90 fixed pages re-walked with a mocked sign-in: 0 flagged.
- The link crawl (0 broken) ran before the site-walk fixes. `verify:mn-terms` fails on older lesson wording, not on this work.

**Blocked on:** the owner: the deploy word; approval of the footer's Mongolian in `lib/i18n/chrome.ts` (written, gated as unapproved).

**Others should know:**
- `LEARNING_DATA_WRITES` is set in Vercel, but no logged row has been seen in production yet.
- Known, not done: SAT key has D correct 14% of the time; about 37 one-line ЭШ solutions; SAT/IB hubs and grades 2-4 are English in Mongolian mode; no page behind `/math/problem-bank/{sat,ib-sl,ib-hl}` (nothing links there).

## 2026-12-22 01:00 — mode: ship (deploy)
**Did:** Deployed on the owner's "deploy".
- Range: `d37fbef..b817592` → READY (`dpl_EiffU7JzrJiy1s8yvodKqDfxw9FF`).
- Rollback point: `dpl_EFPMG4BJ481N1RLNN1BqNzuBqGv1` (d37fbef).
- What shipped: PDF booklet fonts, the Algebra 2 radicals rebuild, the learning-data code and the 022 fixes.
- Learning-data writes stay OFF until `LEARNING_DATA_WRITES=on`.

**Verified on production:**
- The home page renders.
- `/api/consent` returns 401 when signed out.
- `/api/health/flags`: 019 and 022 applied.
- No runtime errors in the 2 hours after the deploy.

**Found:**
- `/api/health/flags` reports 020 "missing". The seed itself is complete: 207 rows (177 general, 20 sat, 10 ib).
- The cause was the sentinel's threshold of 180 general rows. It is fixed on the branch @ `8f673fe` and ships with the next deploy.

**Landed where:** main = production @ `b817592`. Branch is one commit ahead (`8f673fe`, sentinel fix).

**Blocked on:**
- The owner: set `LEARNING_DATA_WRITES=on` (Production), then redeploy. The redeploy carries `8f673fe`.
- Then Build verifies one logged row end to end.

**Others should know:**
- The radicals rebuild is live and still awaits the owner's content review.
- FLAG-011 (018) remains open.

## 2026-12-21 05:10 — mode: ship (continued)
**Did:**
- Security review of the learning data. The Security chat was not running, so an independent reviewer subagent did it at the owner's request.
- Result: 0 critical, 0 high, 4 medium, 3 low.
- All seven fixed: migration 022 `learning_data_hardening` plus app changes. Details are in FLAG-013 and commit `ec379ca`.

**Landed where:**
- 022 is applied to production via `apply_migration`. It was dry-run and rolled back first, then exploit-probed as a student: every attack was refused with 42501, and the legacy insert still works.
- The code is on branch `claude/grade-6-math-verify-xe1tak` @ `ec379ca`, NOT on main.
- Gates: tsc OK, vitest 1246/1246, build OK.

**Blocked on:**
- The owner, to read the Mongolian consent text.
- Then `LEARNING_DATA_WRITES=on` (FLAG-012).

**Others should know:**
- Writes now default OFF everywhere, previews included, because previews share the production DB.
- Self-service "erase everything" now sweeps `study_sessions`, `test_results` and `study_assignments`.
- New bank units need a reseed: `lib/learning-data.test.ts` fails until `gen_skill_seed.py` output lands in a new migration.
- Security chat: please re-check 022 when you next run.

## 2026-12-21 03:45 — mode: ship (same session as the content entry below; switched on the owner's call "Switch this session")
**Did:**
- Learning-data tracking, from the cross-session request the owner allowed (proposal: `docs/learning-data-proposal.md`).
- Migrations 019 `learning_data`, 020 `seed_bank_skills` (207 bank-unit skills) and 021 `attempts_grant_insert_id`, applied to production with `apply_migration`. They are additive only. The owner chose this ("Additive on production") after staging could not be restored because of the free-plan 2-project limit.
- Problem-bank answers are graded and logged on the server: `POST /api/attempt`, `lib/learning-data.ts`, with 30-min idle sessions.
- Consent: `GET/POST /api/consent` and a consent panel on /dashboard/settings. The student ticks it with a parent. Native Mongolian text, version `2026-12-21.mn1`.
- `lib/studies.ts` assigns each student a fixed random group (the example study is inactive).
- `scripts/learning/research-export.mjs` exports salted-hash ids for consented students only; the salt is discarded after each export.
- 17 new tests.

**Regression, caught and fixed:**
- 019's column-level INSERT grant on `attempts` left out `id`, which broke the anonymous-practice upsert on sign-in.
- 021 restored the grant minutes later, and a probe confirmed the fix.
- Nothing was lost: production's last attempt is from 23 Sep.

**Landed where:**
- Migrations: applied to production (FLAG-013 records it, with the exploit probes).
- Code: branch `claude/grade-6-math-verify-xe1tak` @ `841303f`, NOT main. The preview build writes (VERCEL_ENV=preview).
- Gates: tsc clean, vitest 1243/1243, build OK, verify:bank OK.

**Blocked on:**
- The owner, for review and the Mongolian consent wording.
- Security, to review 019's grants, policies and the SECURITY DEFINER export functions.
- After that, `LEARNING_DATA_WRITES=on` in Production (FLAG-012).

**Others should know:**
- Security:
  - `attempts` client INSERT is now a column list, so `logged_by` cannot be forged.
  - The new tables have no client write grants.
  - `study_assignments` has no client grant at all.
- Legacy analytics in `lib/use-performance.ts` now read `logged_by='client'` only.
- FLAG-011 (018) is still unapplied; the ledger gap is deliberate.

## 2026-12-21 — mode: content (opened as ship; recorded honestly below)

The session began as **ship** work on the PDF typefaces, then Khas asked to
rebuild the problem bank, which is content. Both are on the branch and neither
is deployed. They are kept in separate commits so either can be rolled back
alone.

**Did:**
- **Ship (`72e5fb5`):** PDF typefaces now match Khas's tutoring booklets: Tinos for text, Arimo for headings, Computer Modern (KaTeX) for maths. A unit written in lettered parts now prints part by part, with Challenge last and each part's instruction under its banner.
- **Content (`02f8f97`):** Algebra 2 «Radicals & Rational Exponents» rebuilt to the `problem-bank-authoring` manual.
  - The 6 generated templates are replaced by 94 original, bilingual problems in parts A–I plus Challenge.
  - Every wrong option carries a misconception tag and a why-wrong line, and every answer is checked by sympy.
  - Source: `scripts/pb/a2_radicals/` (with `kit.py`). Builder: `scripts/pb/a2_radicals_tutor.py`, registered in `TUTOR_BUILDERS`.
- **New variant flag `printOpen`:** such a problem prints as a write-in with an answer box. On the site it stays multiple choice.
- **Gates:** tsc OK, vitest 1226/1226, verify:bank all checks passed, `mn_bank.py check` 0 errors, build EXIT 0. All 2,720 maths segments of the unit render in KaTeX with throwOnError. EN and MN PDFs rendered and inspected.

**Landed where:** branch `claude/grade-6-math-verify-xe1tak` only. Not deployed.

**Blocked on:**
- Khas reviewing the radicals unit against the booklet he sent.
- Khas choosing the next units to rebuild (Precalculus for Anar? SAT?).

**Others should know:**
- Why the rebuild: a site unit had ~6 templates, all multiple-choice, so a 40-problem PDF repeated each template about 7 times.
- The rebuild runs unit by unit (~200 units), so it spans many sessions.
- New problems must be original. Never reuse numbers or equations from Khas's uploaded booklets.
- `algebra2.py` still generates the old forms of this unit. `build_problembank.py` overwrites them only because the tutor builder runs after it, so do not drop that line from `TUTOR_BUILDERS`.

---

## 2026-12-14 — mode: ship

**Did:**
- **PDF downloads fixed:** the dialog defaulted to "all" (up to 432 problems per unit), which was too heavy for the server renderer. Worksheets are now 10/20/40 problems (default 20), taken in the same order the site shows; "all" is gone.
- **Four print designs** (`lib/pdf/print-css.ts`, `components/pdf/PrintSheet.tsx`):
  - SAT booklet: navy part banners, number tabs, Answer boxes, Module 1/2 with STOP, and a self-drawn reference sheet.
  - IB-style paper: candidate boxes, `[Maximum mark]`, dotted answer lines, and a "not produced or endorsed by the IB" disclaimer. No IB logo.
  - ЭШ: cover page, two columns, points per item, and a bubble answer sheet.
  - Standard: redesigned for the course banks.
- Logo and name sit in the page corner (no watermark), and working space is kept.
- New downloads for SAT practice tests (`SatTestList`) and IB papers (`IbPracticeSets`).
- **Gates:** tsc clean, vitest 1224/1224, build passes. A full corpus of 454 PDFs was rendered against the production build with 0 KaTeX errors (max 2.7s, max 872 KB).

**Landed where:** deployed on Khas's word ("deploy"): `5110d3a..d7b25b6` pushed to main. Production deployment `dpl_GxN6r4sqN59Y7uXV3zPFmFQwDiMK`. No migration.

**Blocked on:** a real logged-in production download still needs Khas's check (the session proxy blocks the live domain). Earlier blockers below are unchanged.

**Others should know:** `PdfSource` gained `sat` and `ib` kinds. Bank `count` is a number from `COUNT_CHOICES`, and `"all"` returns 400.

## 2026-11-23 — mode: ship

**Did:**
- **Free site, login kept** (Khas: "Free, but login required"): `lib/course-access.ts` grants every topic, exam and bank unit to any logged-in user; Premium button, badges, locks and plan picker removed; progress routes require login only; AI quota is one limit of 30/day for everyone (Khas may want a different number). Webhook, activation routes, schema untouched.
- **Activity tracking:** `components/ActivityTracker.tsx` writes `page_view` (deduped 10 min) and 5-minute `heartbeat` events for logged-in users into the existing `events` table; `scripts/sql/activity-report.sql` reports per numbered account, no emails. No migration.
- **Tutoring split:** "1-on-1 Tutoring" renamed Online Tutoring / «Онлайн хичээл», for students abroad only. New `/academy` page (Khas's explicit request, so a new top-level route by his call) for Mongol Potential Academy, the in-person centre: ЭШ, SAT, olympiad prep from grade 6, group and one-on-one, address, three phones, prices on request. Header, mobile nav, footer, contact form wired.
- Also shipped from earlier this branch: natural-Mongolian lesson pilot (Algebra 1 linear equations), problem-bank tutoring UI (hints, diagnosis, step solutions, Check only after an answer), Grade 8 linear equations bank rebuilt to the problem-bank-authoring manual (97 problems), voice gate, review export.
- **Gates at ff32ec3:** tsc clean, vitest 1206/1206, verify-genmath clean, verify-problembank clean, build passes.

**Landed where:** deployed to production 23 Nov 2026 on Khas's word ("deploy"): `ff32ec3` pushed to main.

**Later 23 Nov:** PDF export deployed on Khas's word ("deploy"): `af2be6e` → `dpl_K5GTXefhXv3R1cHGnBcmEfq2puaj` READY, no runtime errors. Worksheets for bank units, course exams and ЭШ papers via POST /api/pdf + signed /math/print + @sparticuz/chromium; answer key only, solutions stay on the site (docs/pdf-export.md). A real logged-in download on production has not been exercised by Build yet (the session's proxy blocks the live domain).

**Blocked on:** Khas: feedback on the Grade 8 bank sample before the format is rolled out; centre photos; go-ahead for "invite to the centre at key moments" (after test/placement results, after a bank part, home banner).

**Others should know:** `/academy` is a new top-level route. `/tutoring` is online-for-abroad only and keeps its +1 number on purpose. Paywall code paths (subscription status, activation) still exist but nothing gates on them.

---

## 2026-10-29 — mode: content

**Did:**
- **Problem bank in Mongolian, every subject from grade 6 up** (19 subjects): per-unit tables `i18n/bank-tables/<corpus>/<unit>.mn.json` → `scripts/i18n/mn_bank.py assemble` → `data/problembank-mn/` + generated `lib/bank-data-mn.ts`. The gate holds maths, digits, maths-only options and option order fixed. Bank pages merge by id via `localizeTopic` (now keyed unit+id; `lib/bank-mn-localize.test.ts`).
- **Lessons:** Precalculus and Integrated 1–3 mirrors complete. Integrated course hub title/intro/spine localize (`CourseDef.titleMn/introMn`).
- **Course exams:** all 15 papers in Mongolian, generated from the bank by variant id (`scripts/i18n/mn_exams.py`, `i18n/exam-meta.mn.json`, `lib/course-exam-mn.ts`); runner and list chrome localized.
- **Placement:** runner bilingual; course placement from the bank mirror; grade placement (6–12, geometry) in `i18n/placement-tables/` with a vitest gate.
- **Fixed live bugs:** 12 Integrated 1 explanations rendered "imes" (`\times` lost its backslash in `scripts/pb/integrated_1_more.py`); mn_numerals «100-наар» → «100-гаар»; mn_ground selftest control was real words.
- **Gates at 793418e:** verify-genmath clean, mn_skeleton 155 sound, verify-problembank clean, vitest 1210/1210, tsc clean, next build passes. Vercel preview READY.

**Landed where:** **deployed to production 29 Oct 2026 on Khas's word** ("approved", confirmed "Deploy now"): `f2c7fd8` → `dpl_DC4EQ2VCTxR7F9V49NS1ZfZoQvWL` READY, aliased to www.mongolpotential.com. Pre-flight: verify-genmath, verify-problembank, verify-ptest --all-esh (0 errors), tsc, vitest 1210/1210, build. Prod checked: Integrated 3 bank page serves the Mongolian mirror (200); no runtime errors in the first hour. Outgoing diff touched no API, migration, auth or contact-form file (FLAG-011 unaffected). Branch and main identical after the deploy.

**Follow-up 29 Oct:** a Mongolian-mode scan found English left on the /math landing, the problem-bank index, the grade 10–12 and named-course hubs, the Integrated exams card and named-course unit pages; all localized, and the scan of 38 hub/unit pages plus 76 deep routes now finds no English runs (gated lesson/practice pages checked through their shared chrome, not in a logged-in browser). vitest 1210/1210, build passes.

**Voice-string waiver (Khas, 29 Oct 2026):** this session drafted Mongolian VOICE text that `docs/MONGOLIAN.md` reserves for Khas (hub/course intros, landing blurbs, exam and placement intros and feedback, bank intro, Premium lock text). Asked whether to strip it, Khas chose **keep them, rule waived** for this batch. The rule itself is unchanged for future work.

**Blocked on:** Khas: preview approval and deploy word; voice/chrome strings (exam + ~30 placement labels); term calls in `memory/mn-review/rewrite-findings-2026-10-28.md` (on the branch).

**Others should know:** that findings file lists English source errors found during the rewrite (not fixed in English) and duplicate LESSON ids (im2-u8-*, im3-u4-p13..15, im3 trig p13..15). Ship work for a later session: fix those English errors, renumber duplicate ids (detaches history, Khas's call), notation pass (tg, intervals), negative-bracket pass.

---

## 2026-10-27 11:20 UTC — mode: ship

(This session ran content first. Khas's "continue" on 27 Oct switched it to ship; it did no further authoring after the switch.)

**Did:**
- **All 122 Mongolian drafts assembled** into generated mirrors. Each draft becomes a table at `i18n/mn-tables/<corpus>/<slug>.mn.json`, and `scripts/i18n/mn_slots.py` turns it into `data/genmath/<corpus>-mn/<slug>.json`. Tables are keyed by JSON path and carry `overrides` for any rescaled `check[]` and currency.
- **Registration is generated:** `scripts/i18n/mn_register.py` writes a `MN-MIRRORS` block in each course module. The named courses and the ЭШ course now pass `lang` through to localized unit and lesson getters.
- **Widgets localized:**
  - money in ₮ through `lib/money.ts`
  - DealCompare
  - StepProof (Given/Prove)
  - ConditionalFlip
  - CongruentTriangles (the buttons show ТТТ/ТӨТ/ӨТӨ/ӨӨТ/ГК; the config keys stay SSS etc.)
  - four graph widgets
- **Gates:**
  - mn_skeleton: 122 sound
  - verify-genmath: clean
  - tsc: passes
  - vitest: 925/925
  - next build: passes

**Landed where:** branch `claude/grade-6-math-verify-xe1tak` at `c27e30a`, with a Vercel preview building from it. **Nothing deployed.**

**Blocked on:** Khas, who approves the preview per grade or course. 6bj (the ЭШ solid-geometry crash) still waits for his word.

**Others should know:**
- **Mongolian written at assembly that Khas has not reviewed:**
  - solid-geometry `lines-and-planes-in-space`: 21 practice and test strings. The draft's practice items no longer matched the English, so the agent wrote them.
  - solid-geometry: the recap bullets of cylinders-and-cones, spheres and lines-and-planes, because the drafts gave titles only.
  - a few widget axis and figure labels in other topics.
- **One answer check changed:** in prob-stats permutations, practice/3 and testYourself/1 had their words replaced, so their checks now assert the Mongolian answers.
- **English bugs still open:** pile 0t lists them. Assembly added two more: solid-geometry cross-sections lesson 4 step 2 has two correct options, and `sg62-t2` asks for the "surface" but the answer is the lateral surface.

---

## 2026-10-27 (later) — mode: content

**Did:**
- **Grades 6–8 rewritten:** 24 drafts in `memory/mn-drafts/{6,7,8}-*.md`. Khas said "start from 6th grade; grades 2–4 are dropped". That settles MONGOLIAN.md Group 4 as **redo**. All 24 pass `mn_draft_check.py`, about 2,900 numeric assertions are verified, and none coins a term. **The rewrite now covers everything from grade 6 up: 122 drafts.**
- **Round 5 applied** (`b808559`), and the decision page republished with round 6: 10 cross-grade word picks.
- **Review pile 0t:** the launch plan, the five items Build must fix before assembly, and every finding from the 24 helpers.

**Landed where:** branch `claude/grade-6-math-verify-xe1tak` (latest `f99f503`). Nothing deployed.

**Blocked on:** Khas, for 6bj only. He answered round 6 the same day, and it is applied in `f0900cb` (pile 0t). The decision page has nothing open.

**Others should know — NEXT SESSION IS SHIP MODE (Khas, 27 Oct):** assemble all 122 drafts into the `*-mn` mirrors on the working branch, and send Khas a **private preview link** to approve per grade or course. Deploy only on his word. Read pile 0t first. Do these before running `--fix` on anything: `mn_terms.py` maps scatter plot to dot plot's word; the ₮ `check[]` lines; the English widgets; the four live questions with two correct answers; and the live grade 6 east/left bug.

---

## 2026-10-27 — mode: content

**Did:**
- **Applied Khas's 27 Oct rulings to all 98 drafts.** These are round 3 (13 word pairs) and round 4 (60 new words, 47 OK as drafted). Highlights: «квадрат зэрэгт дэвшүүлэх», «$x$/$y$ тэнхлэг», «нээгддэг», trig «амплитуд», «дотоод/гадаад солбисон хоёр өнцөг», bin «интервал», «таатай», «бөмбөлөг/зүрх», pyramid «хажуу талсын өндөр», «перпендикулярын суурь», «Коши–Шварц», «Галилей», «үет бутархай». Named tests are now «шалгуур». The whispering gallery is removed. Every draft passes `mn_draft_check.py`.
- **Decision page republished** (claude.ai/artifact/Y4xkjVZeUheuTWESszomNg). Its "Needs you" tab has 7 explained questions where Khas asked for context.
- **Review pile 0s:** the full ruling table, what is still open, and the live-mirror conflicts listed below.

**Landed where:** branch `claude/grade-6-math-verify-xe1tak` (latest `ee53951`). Nothing deployed.

**Blocked on:** Khas, for 6bj, the HIGH live bug from 6 Oct, which is still unanswered. (His 7 open words were answered the same day and applied in `b808559`: «нийт дэх эзлэх хувь», «казиногийн ашгийн хувь», «сүүл», «ойролцоо», «эллипсийн тодорхойлолт»; «шалгуур» and «бараг тэнцүүлэх» kept. Pile 0s has the details. The decision page has nothing open.)

**Others should know:** the live mirrors now disagree with the rulings, which is ship work for a later session. They are `7-mn` «квадратлах» ×10, «сахир» ×6, «Галилео», «тохирох үр дүн»; and `8-mn` «квадрат зэрэгт өргөх» ×3, «зэрэгт өргөх» ×6, «зэргийн дүрэм» ×2, «үелсэн бутархай» ×4. Pile 0s has the details.

---

## 2026-10-06 — mode: content

**Did:**
- **Drafted 78 and 79:** `9/linear-models-and-variation` and `9/data-distributions`. **Grade 9 is now fully drafted (7/7).** Every number was re-computed by script, and both drafts pass `mn_draft_check.py`.
- **Grade 10 is complete:** drafts 80–83 (`polynomials-and-factoring`, `quadratic-equations`, `probability-and-counting`, `radicals-and-rational-exponents`). They were written by parallel agents to a fixed brief, and I gated and spot-checked each one. Between them, 768 numeric assertions were verified.
- **Grade 11 is complete:** drafts 84–87 (`functions-and-transformations`, `statistics-and-data`, `trigonometry-and-the-unit-circle`, `polynomial-functions`), with 581 verified assertions. Their English errors are in 6bh.
- **Grade 12 and the last four topics:** drafts 88–98 are done (grade 12 ×7, `algebra-2/sequences-and-series`, `solid-geometry` ×3). **The non-ЭШ queue is fully drafted: 98 drafts in all.**
- **Slope is now $k$:** approved ruling 2a was applied to four grade 9/12 drafts that still used $m$. No English `check[]` uses a bare $m$.
- **Decision page, round 3:** the 6bg word splits are on the same page as clickable cards (claude.ai/artifact/Y4xkjVZeUheuTWESszomNg), waiting on Khas.
- **Review pile 6bg:** seven word splits between the shipped grade 6–8 mirrors and the ЭШ drafts, each needing one line from Khas.
- **Review pile 6bh:** the English errors found in drafts 78–83.

**Landed where:** branch `claude/grade-6-math-verify-xe1tak` (latest `152aef8`). Nothing deployed.

**Blocked on:** nothing.

**Others should know (Build, ship mode):**
- **HIGH, LIVE, review pile 6bj:** all 24 solid-geometry recap steps store their lines under `bullets`, but `LessonPlayer.tsx:1405` reads `step.points.map`. The last step of every solid-geometry lesson should therefore throw, including three live ЭШ units. Confirmed by code reading, not yet in a browser. The fix is to rename the field in the six JSON files.
- **6bi:** the i18n walker skips a teach step's `body` and a recap's `bullets`. All 12 teach bodies in the live `algebra-1-mn/quadratic-equations` are English.
- **6bc family:** `TangentGraph`, `AreaGraph` and `ConicGraph` hard-code English labels.
- **New review pile item 6bf.** The English writes the KaTeX thousands brace `{,}` outside maths in **37 strings across 13 files**, including the live `7-mn/sampling-and-statistics`, so students see "$1{,}400". The fix is one scripted replacement outside `$…$`, then regenerating that mirror.
- **One stray escaped dollar** in `9/data-distributions` lesson 5: "\$302-minute".
- **One wrong English claim** in `dd4-we2`: it says the median is "center-right", but it is exactly centred.
- **6bc again:** the `9/linear-models` `rateMeter` carries English labels in its config.
- **Bin-word split for Khas:** grade 6's shipped histogram word is «интервал», and the ЭШ drafts use the ministry's «завсар». This is draft 79's Notes 2.

---

## 2026-10-05 — mode: content

**Did:**
- **Built the decision page.** Khas asked for a clickable page instead of a document, so I published one with a database, which only Khas can see: claude.ai/artifact/Y4xkjVZeUheuTWESszomNg. Round 1 is answered: 107 choices, read back from the page.
- **Applied every round-1 ruling to all 76 drafts:**
  - tg/ctg/arctg;
  - $C_n^r$ / $A_n^r$;
  - identity matrix $E$;
  - «тэгш хэм» for reflection;
  - «дараалсан хувиргалт»;
  - «босоо өнцөг»;
  - «онцгой утга»;
  - «эзэлхүүн»;
  - grade-6 plot names;
  - extraneous solutions described in words, with no coined name;
  - «гишүүнчлэн үржүүлэх чанар»;
  - «нумд тулсан»;
  - the «гарцаагүй бөгөөд хүрэлцээтэй нөхцөл» construction for *if and only if*;
  - «пропорционал»;
  - FOIL, PEMDAS and CPCTC kept with a gloss;
  - money keeps its decimal point;
  - 22 of Khas's own replacement words.
- **Gate.** All 76 drafts pass `mn_draft_check.py`.
- **Checker change.** `mn_draft_check.py` now exempts `\$` prices from the decimal-comma check, because Khas undid 2b.
- **Drafted** 72–75 (vector/matrix unit 1) and 76 (`9/inequalities-and-absolute-value`), the first draft in the non-ЭШ queue.
- **Fixed** «скаляр үржвэр» to «тоон үржвэр» where it meant scalar multiple (8 places).
- **Recorded everything** in `memory/mn-review-pile.md` §0r.
- **Round 2 answered and applied to all 76 drafts:**
  - English term once, at its first use in each topic (5a);
  - «битүү цэг / онгорхой цэг» for markers;
  - the БАГ/ИХэр and ХАТҮ memory aids dropped;
  - «хараат бус» for probability independence;
  - perm p4 «НАРАН»;
  - «дундаж шугам» and «огтлол» keep both meanings.
- **Round-1 leftovers fixed:** a case-insensitive sweep found capitalised forms the first pass had missed (midline ×11, tolerance ×5, «УГСРАА», `kI`, one fact title, one iff), plus four typos.
- **Drafted 77**, `9/inequalities-in-two-variables`, with the rulings applied from the start.

**Landed where:** branch `claude/grade-6-math-verify-xe1tak` (latest `b0f3c5b`). Nothing deployed, and nothing touches production.

**Blocked on:** nothing. Next in the queue: grade 9 `data-distributions`, `linear-models-and-variation`, then grades 10–12.

- **6ab, for Build (ship mode):** Khas chose to teach SD dividing by $n$ first, with $n - 1$ mentioned once. That changes the English `prob-stats/describing-data` lesson 4 answers and `check[]`. The plan is in review pile §0r, and draft 48 follows once the English changes.

**Others should know (Build, ship mode, later):**
- **6bd (new).** FactCard renders key-fact formulas as raw LaTeX: 417 English cards in grades 2–4, 6 and 9–12, plus 4 in the live `6-mn`.
- **6bc (new).** Widget prose is never walked by the i18n pipeline, so English shows inside the live `6-mn` and `7-mn` `compositeArea`.
- **6ba (new).** Cayley–Hamilton appears in 8 exam-bank questions and is taught nowhere.
- **Production mirrors still carry spellings that are now ruled against:** «пропорциональ» ×97, both volume spellings, «хэт утга» and «цэгэн график». Fix these with an `mn_terms.py` sweep, not by hand.
- **The 6q merge and the 6h English clean-up** are ship work, both approved by Khas.

---

## 2026-09-23 — mode: content

**Did:** Mongolian rewrite, ЭШ-first queue, as Markdown drafts in
`memory/mn-drafts/` (rewrite, not translation, per `docs/MONGOLIAN.md`).
76 drafts now, 68 of them feeding the ЭШ course. **ЭШ coverage, re-measured
against `lib/esh-course.ts`: 72 of 72 units, 14 of 14 topics. The ЭШ course
is fully covered** (counting shipped mirrors). Комбинаторик, Магадлал,
Өгөгдлийн шинжилгээ, Функц ба график and Тригонометр closed this week;
Анализын эхлэл (6/6) and Вектор ба матриц (8/8) today. Also backfilled the
`buildsOn` string into 42 drafts and topic title/blurb into 4 (the dump never
printed `buildsOn`, though the apply walker requires it). Every draft passes
`scripts/i18n/mn_draft_check.py` and every numeric claim was re-computed.
Open questions for Khas are in `memory/mn-review-pile.md`, the only place
they live. **Its new section 0 ranks the whole pile**: rulings by how much
text each moves, applied calls that need only a yes, and a ship-mode list for
Build ordered by how many students see each problem. Start there. The non-ЭШ
queue has begun (`9/inequalities-and-absolute-value`, draft 76).

**Landed where:** branch `claude/grade-6-math-verify-xe1tak` (last commit
`23556f3`). Drafts only: nothing applied to `data/genmath/*-mn`, nothing
merged, nothing deployed, no migrations.

**Blocked on:** Khas's review of the pile. The rulings that gate the most
text: 6aa (coin and dice vocabulary, «орхих» / «тоотой тал» vs the drafts'
«шидэх» / «зураас»), 6ab (the ЭШ divides by $n$, our SD lesson teaches
$n - 1$), 6ac (dot plot vs scatter plot naming), 6ae (*bias* = «хазайлт»
beside «стандарт хазайлт»), 6af (open/closed dots), 6aj («пропорционал» vs
«пропорциональ»), and **6ak (`\tan` vs «tg»), which must be settled before
any trigonometry ships** because it changes LaTeX inside answer options. New
from the vectors-and-matrices unit: **6az** (the bank writes the identity
matrix as $E$, never $I$; my lean is $E$ throughout the Mongolian) and **6bb**
(composition: the ministry's «дараалсан хувиргалт» or the dictionary's
«угсраа хувиргалт»).

**Others should know:** ship-mode findings, written down and not done:

- **6ai** — five ЭШ spine entries in `lib/esh-course.ts` (`live()`'s fourth
  argument) render **English** `buildsOn` text under the Mongolian label
  «Тулгуур сэдэв нь:». Also: make `mn_topic_dump.py` print `buildsOn` and make
  `mn_draft_check.py` require the three topic-level strings.
- **6ah** — `algebra-2/polynomial-functions` teaches ministry 12.2б/12.2в/10.2д,
  which are mapped to `algebra-1/polynomials-and-factoring` (teaches none of
  them); and three wrong facts in its live English (the "97%" claim, a box
  with "one physical answer" that has two, a bracket that "almost never"
  factors and in fact never does).
- **6z** — six live ЭШ practice solutions in `data/questions/` defer to "the
  corpus" instead of solving; three teach a wrong method or wrong data.
- **6ad** — `prob-stats/distributions-and-position` lesson 6 concept 3 says
  «памятlets» in live English: the only mixed-script word in 212 files.
- **6j, 6af, 6ag** — ЭШ units claiming ministry codes they do not teach.
- **6h, 6aj–6ap** — 27–28 leaked authoring notes in live English, most in
  question *statements*; one (`dp-l2-t1`) with a wrong solution too. Every
  one inside a drafted topic is written clean in its draft.
- **6am, 6an, 6ao** — three ministry items the trigonometry units claim and
  never teach: sector area (11.6б), sec/csc/cot (12.6а), the auxiliary-angle
  formula (12.6б/г).
- **6ap** — `mn_draft_check.py` should also fail on mixed-script words (a
  sweep found one Latin «a» inside a Mongolian word in an older draft).
- **6aq–6av** — calculus mapping audit, all six units: **nine ministry codes
  are claimed by a calculus unit and taught nowhere** (12.7г, 11.9и, 11.9м,
  12.8б/д/е, 11.10и/к, 12.8ж), so the untaught-codes list asserted by
  `lib/esh-course.test.ts` does not report them; taught codes sit one unit
  behind where they are taught. Re-map units 1–6 in one pass. Two of the
  gaps are examined: implicit differentiation (4 bank questions) and
  partial fractions (2); and 16 of the bank's 36 integral questions use a
  linear inner function the course never shows. Also one false fact in live English: `the-derivative` lesson 2
  states "f ↗ ⟺ f′ > 0" (fails for x³, which the same lesson teaches).
- **6bd — the largest live bug in the pile.** `components/lesson/FactCard.tsx`
  sends `fact.latex` through `MathText`, which typesets only `$...$`. The grade
  routes 2–12 store most facts as bare LaTeX, so **417 English key-fact cards**
  (grades 2–4, 6, 9–12) and 4 in the live `6-mn` mirror show raw source like
  `y = a \cdot b^x`. One line fixes most of it: typeset the whole string when
  it has no `$`. Grade 9's seven cards also carry literal `\u2192` escapes
  that need the real characters. Found by reading the code; one page load
  confirms it.
- **6bc — live English inside two shipped Mongolian pages.** `mn_walk.py`
  translates widget config only through `WIDGET_PROSE`, which omits six kinds
  whose config holds visible prose (`stepProof` 23, `congruentTriangles` 6,
  `treeDiagram` 5, `conjectureTest` 4, `compositeArea` 3, `conditionalFlip`
  1). Two are already live: `6-mn/geometry-area-volume` and
  `7-mn/geometry-scale-and-circles` render `compositeArea` labels and captions
  in English («rectangle 6×4», «L-shaped room: 24 + 6 = 30 m²»). Add the
  paths, translate, regenerate.
- **6ba — the exam's Cayley–Hamilton questions are taught nowhere.** Eight
  bank questions (every 2023 and 2024 variant) are solved with
  A² − (tr A)A + (det A)E = O; the skill graph has `cayley-hamilton`; no unit
  teaches the trace or the theorem. Natural home: `determinants-and-inverses`
  lesson 2, in English first.
- **6aw — the ЭШ spine lists `vector-arithmetic` as unit 1 and
  `vectors-and-coordinates` as unit 2**, but arithmetic depends on
  coordinates (and the home spine has them the other way round). Swap
  `live(1)` and `live(2)`.
- **6ax, 6ay, 6az, 6ba, 6bc** — false or stale claims in live English: a
  section-formula tip that is backwards (6ax); "the capstone" on a unit that
  two more units follow (6ba); "the trillionth Fibonacci number in
  microseconds" (6az); three mixed-script typos in `data/questions/` (6ay);
  an overclaim about elimination (6bc). Also 12.5г is half-taught and
  examined (6ay).
- Nothing here touches auth, RLS or student data.

---

## 2026-09-04 04:20 UTC — mode: ship

**Did:** Visual polish pass across the whole site on the owner's request
("upgrade the design, don't change it entirely, premium like big tech /
new startups"). Structure, routes, nav and copy untouched; only the visual
layer. One `.btn` system (top-lit gradient primary, lift/press on every
variant), top-lit `.card-edit` with hover lift, depth tokens per theme
(`--hi`, `--shadow-*`, `--glow`, `--glass`, `--card-grad`), dot-grid + orb
hero atmosphere, `data-reveal` scroll reveal (fails open, reduced-motion
off), glass header pill with segmented theme/lang control, footer with
accent hairline. Hubs pick it up through HubKit/HubTabs. Fixed six
hardcoded rgba colours that broke the light theme (auth error banners,
/math gold chip, badge-warn/danger, card-glass). Removed dead legacy CSS
utilities (zero call sites).

**Landed where:** branch `claude/website-design-upgrade-174y3l`, commit
`4dc5c60`. **Not merged, not deployed** — owner asked to see a preview
first. Vercel preview:
`imathhub-git-claude-web-eeea05-khas-ochir-bayarjargals-projects.vercel.app`
(SSO-protected; owner must be logged into Vercel to view).

**Blocked on:** owner review of the preview. Merge to main only on "deploy".

**Others should know:**

- `.btn-primary` used to be defined twice — once in `@layer components`
  (px-6 py-3 rounded-xl, from the old design) and once unlayered. The
  layered one is gone; anything that looked like a big pill button was
  getting its size from the unlayered `.btn` anyway.
- `a.card-edit:hover` and `button.card-edit:hover` now lift and take an
  accent border in CSS. `app/math/page.tsx`'s `cardHover` inline handlers
  are a no-op object left in place so the call sites did not change.
- New primitives available to anyone: `.card-accent`, `.icon-tile`,
  `.rule-fade`, `.rule-accent`, `.bg-dots`, `.orb`, `.glass`,
  `.display-grad`, `.link-draw`, `.btn-lg`, `.side-link`, and the
  `data-reveal` attribute (optional `--reveal-delay`).
- Verified: tsc clean, 879 vitest green, `next build` green, Playwright
  screenshots of home/about/tutoring/contact/esh/sat/math/sign-in in both
  themes and mobile.

---

## 2026-08-26 08:45 UTC — mode: content

**Did:** Opened the Mongolian programme. Committed `docs/MONGOLIAN.md` (Khas's
standing programme — read it with `CLAUDE.md` at the start of every session
from now on). Started group 0, the vocabulary: swept the corpus to 622 maths
terms plus 37 operational terms the title-driven sweep had missed, parsed all
184 ЭШ skill names out of `011_seed_esh_graph.sql` (every `name_mn` NULL,
strands 76/60/23/20/5 matching Khas's figures), and built
`scripts/i18n/mn_ground.py` to check every provenance label against the source
it claims.

**Landed where:** branch `claude/grade-6-math-verify-xe1tak` —
`7bf6dba` (programme), `b5e28d6` (grounding checker), `c126dea` (ЭШ bank as
evidence). Nothing deployed; nothing Mongolian is wired.

**Blocked on:** Khas — group 0 ends in a hard stop for glossary approval, and
nothing downstream can start until the terms are locked. Group 2 (voice) and
group 3 (lesson prose) are blocked by design.

**Others should know:**

- **The mode rule is dropped.** Khas dropped it explicitly on 26 Aug. This
  entry is marked `content` for legibility, not because the rule still binds.

- **The grounding checker's failure mode is grounding too much, and it is
  silent.** Its first version matched stems as raw substrings and reported all
  100 glossary terms as present in the grade 10–12 ministry standard —
  including "tip" and "tree diagram", which are primary-school concepts. It
  passed a smoke test at the time. `--selftest` now asserts in both directions
  (out-of-scope terms absent, core terms present) and is wired into
  `npx vitest run` via `scripts/verify-mn-ground.test.ts`. If you touch the
  matcher, that test is the one that matters.

- **`data/questions/` is the best Mongolian evidence on the site and was being
  ignored.** 20 real ЭШ past papers, 4,543 Mongolian strings, ~449k characters,
  Mongolian-FIRST rather than translated. It is now part of the shipped corpus
  the checker reads. Anyone reasoning about Mongolian terminology should reach
  for it before the translated mirrors.

- **The 25 shipped MN mirrors can be walked in lockstep with their English.**
  `mn_walk.py`'s `pure_math()` skips any string with no Latin letters, which on
  the Mongolian side is every translated string — so a naive parallel walk
  desyncs. With a script-symmetric predicate all 25 align exactly, yielding
  14,003 EN→MN string pairs. That is reusable evidence, not a one-off.

- **58 of the 184 skill names are imperative clauses** ("Solve a quadratic by
  factoring"). They are descriptive, not persuasive, so they are not voice —
  but it does raise a live style question for Khas: should skill labels follow
  the ministry's verbal-noun pattern («…-ыг мэдэх, хэрэглэх») or be pure noun
  phrases? It affects all 184 and belongs in the group-0 question list.

- **Group 0 is complete and awaiting approval.** 659 terms (622 corpus + 37
  operational) and all 184 ЭШ skill names, in `data/i18n/`. Question list in
  `memory/mn-group0-questions.md`. 508 rows are quoted verbatim from a named
  source; 99 are genuinely novel; 171 are low confidence.

- **Eleven terminology bugs are live in shipped Mongolian**, found while
  checking proposals against what the site already says. Section A of the
  question list. They are independent of the approval decision: absolute value
  ships three ways, "reflect" uses a word absent from the ministry standard
  across a whole unit, and "spread" and "distribution" are the same word inside
  one sentence.

- **The glossary contradicts the ministry on "tree diagram".** The standard
  covers it three times (10.15б, 11.13д, 12.15а) and calls it «модны схем»;
  `mn-translation`'s glossary says «мод диаграм». Same shape as the
  тэнцэтгэл бус/биш correction. It surfaced only after the grounding checker
  learned to require phrase adjacency — before that, «модны» in one objective
  and «диаграмм» in another were being stitched into a false match.

- **The rewrite gate exists now: `scripts/i18n/mn_skeleton.py`.** It was the
  true blocker for group 3 — `mn_apply.py` asserts string parity, so the first
  rewritten topic would have failed it for being correct. Structure is
  enforced (lesson count/slugs/order, problem ids, step kind sequences,
  option counts, correctIndex, check[] presence, CYR-IN-MATH); prose never is.
  All 25 shipped mirrors pass. `npm run verify:mn-skeleton`.

- **Single-asterisk emphasis is a live display bug in BOTH languages.**
  MathText renders `**bold**` only (`MathText.tsx:24`), so a single `*` reaches
  the reader literally — **1,032 English strings** against 36 Mongolian,
  including IB markscheme annotations like `*(A1 A1)*`. It is advisory in the
  gate rather than fatal, because failing on a pre-existing English habit would
  make it red from birth. Nobody has recorded this before.

- **There are two registers in production and nobody declared the line.**
  Grade 7 is pure «чи» (0 formal). Grade 8 is «та»-dominant in its teaching
  prose (40 strings). The app UI is formal throughout (73 across 31 files).
  Grade 6's 55 formal hits are 47 instances of ONE completion template plus 8
  prose strings — not a re-register. May well be deliberate; it is not written
  down. `memory/mn-group1-audits.md` §1.

- **Runtime string composition: 53 sites, 2 certain bugs.** `lib/ratings.ts`
  builds `${u.title}-ийг эзэмших` where the accusative must agree with the
  title's final vowel and 215 titles can reach it; the chrome batch's
  `Factors of `/`Multiples of ` are the same class. 46 sites are safe (number +
  uninflected noun). Two need a Mongolian-speaker call, not a code one.

- **Nine chrome strings moved to Khas's voice pile** and are marked
  `src: "VOICE"` with `mn: ""` in `lib/i18n/chrome.ts`. My earlier Mongolian
  for them is withdrawn. 82 labels stay.

- **Judge long labels differently from short terms.** A six-word skill name is
  COMPOSED from source vocabulary, not quoted from it. Without that split, 99
  legitimate compositions read as overclaims. Anyone extending
  `mn_ground.py` should keep that distinction.

## 2026-08-17 08:30 UTC — mode: ship

**Did:** Finished `CLAUDE.md` as the master (two-chat ownership, one mode per
session). Removed the `/practice` landing and retargeted the home page's four
primary CTAs, which all pointed at it. Moved contact details to Ulaanbaatar.
Found and fixed BOTH lead forms silently discarding submissions. Wrote
migration 018 for the contact backlog — **written, not applied**.

**Landed where:** merged to main and deployed. Production is `29925f0`.
Migration 018 is on main and **not applied to production** — FLAG-011.

**Blocked on:** **MCP approval.** `apply_migration`, `execute_sql` and the
Vercel URL fetch all return `MCP tool call requires approval`, which arrives
as a tool error, not a prompt — this session is non-interactive, so nothing
can reach the owner to click. I own migrations now and still cannot apply
one. Everything else this session was unblocked; the next database task is
not.

**Others should know:**

- **SECURITY — your deletion-inventory gate caught a real mistake of mine,
  and I want that on the record.** I gave `contact_messages.user_id`
  `ON DELETE SET NULL`, reasoning that erasing an account should not destroy
  a conversation. Wrong: the row holds the sender's name, email and message
  body, so nulling the link would have unlinked the account and left every
  piece of personal data behind — an erase that erases nothing anyone cares
  about. `verify-account-delete-inventory` rejected it before it shipped. It
  is `CASCADE` now, matching `premium_waitlist`, and registered in
  `SERVER_USER_TABLES`. The table is RLS-on with no policy AND grants revoked
  from `anon`/`authenticated`, both locks per the rule, asserted inside the
  migration's own post-conditions.

- **TWO FORMS WERE LOSING LEADS, in the same shape, and neither could be
  seen from outside.** The contact form's submit handler was
  `await new Promise(r => setTimeout(r, 1000))` followed by the success
  screen — no request, no storage. Every message ever sent through that page
  was discarded while its sender was thanked. And `/api/waitlist` ran its
  upsert, discarded the result, and returned `success: true` unconditionally,
  so a failed Premium purchase request was indistinguishable from a
  successful one. **That is why "premium_waitlist has 2 rows since May"
  cannot be read either way** — the modal does call the API and the table is
  correct, so the row count alone cannot separate "nobody asked" from "every
  request failed". Both now check and surface their errors.

- **The `events` table is the outstanding cross-check.**
  `select name, count(*) from events where name in ('purchase_request',
  'upgrade_modal_opened') and created_at > '2026-05-31' group by name;`
  Events with no matching waitlist rows would prove requests were lost.

- **Contact details are now split on purpose, and it will look like a bug.**
  `+976 8862 7927` leads in the footer and on the contact page — the
  Ulaanbaatar centre is the local business and Google cross-checks that
  number against the Business Profile. `/tutoring` keeps
  `+1 (415) 981-8165` because 1-on-1 lessons are the online business sold
  across timezones. Two numbers, deliberately, with a comment on the constant
  saying so. Do not "fix" the tutoring page to match the footer.

- **`hello@mongolpotential.com` replaced `imathhub@gmail.com`** in its three
  places (contact page, footer ×2). Privacy and terms already used the new
  address; there is no structured data or email template anywhere holding a
  stale one. `khasochir@uni.minerva.edu` and the WhatsApp number on
  `/tutoring` are untouched at the owner's instruction.

- **The Mongolian SLA string was deliberately left without a timezone.**
  Adding one is Mongolian copy, and Mongolian copy is written by a human
  teacher, never translated by me. Queued for that pass alongside the
  diagnostic rewrite.

- **FLAG-010's filter hypothesis was wrong, and the misleading field was
  mine.** `details.filter` printed `hub=eysh`, which is not a PostgREST
  filter — a reader took it for the query and concluded the syntax was the
  root cause. The query was always right: `.eq("hub","eysh")` serialises to
  `hub=eq.eysh`, proved by building the request and reading its URL. The
  field now prints what goes on the wire. **FLAG-010 still has no root
  cause** — the endpoint read that would give it one is blocked with
  everything else.

- **The Vercel deployment API lies about `state`.** It reported `BUILDING`
  for 30–45 minutes on three deploys today that had each finished in under
  four. I called one of them stalled and had to retract it. Do not diagnose a
  deploy from `state` alone; `lambdaRuntimeStats` appearing in the response
  is the reliable tell that it is nearly done, and the alias list flipping to
  `www.mongolpotential.com` is proof it landed.

## 2026-08-17 06:45 UTC — mode: ship

**Did:** Took the handover from Design and structure. Reported the nav state
(nothing left to undo — Design's last commit already reversed the cut), wrote
the two rule changes and the rule-1 amendment into the working copy, cancelled
the `topics`/`problems` drop in writing, and shipped the FLAG-010 honesty fix
so the health probe reports what it saw instead of a bare verdict.

**Landed where:** branch `claude/grade-6-math-verify-xe1tak`. Not deployed —
no deploy was requested.

**Blocked on:** **production database access.** The Supabase MCP needs
interactive approval and this session is non-interactive, so
`select count(*) from skills;` could not run and the new endpoint output could
not be fetched from production. I have never applied a migration and could not
prove I can. Nothing this session required it, but the next thing that does
will stop dead. Needs an interactive session or standing approval.

**Others should know:**

- **SECURITY — four things changed under you.**
  1. **Design and structure is closed.** I am now the only chat that writes
     code, and the chat that applies migrations. Your review-and-gate role is
     unchanged; you still never apply.
  2. **The navigation cut is reversed** (Khas's call). IB, AP, the topic
     courses and the grade courses stay in navigation permanently and get
     upgraded one at a time. Architecture rules 4 and 7 were rewritten and
     rule 1 amended — see `CLAUDE.md` § Product rules for the verbatim text.
  3. **`/api/health/flags` changed shape.** `details` was `key → "42501"`, a
     flat string map; it is now `key → { code, rowCount, unfilteredRowCount,
     expectedAtLeast, message, table, column, filter, migration }`. `checks`
     is untouched, so `scripts/verify-flags.mjs`'s pass/fail is unaffected —
     but its *printing* was reading `details[key]` as a string and would have
     rendered `[object Object]`; that is fixed in the same commit. Any other
     consumer you know of needs the same look.
  4. **The endpoint now returns raw PostgREST messages** on non-applied
     probes, unauthenticated. I judged this within the existing rationale —
     these sentinels only ever touch table and column names, which is schema
     metadata, the same reasoning that already makes the endpoint public, and
     the probe stays HEAD-only so no row ever transits. But it is a widening
     of a public surface and it is your call, not mine. Say the word and I
     will gate `details` behind a header or an env flag.

- **011 is applied but NOT in the migration ledger, and that is a second
  false negative.** From Design's handover: it was applied with `execute_sql`
  rather than `apply_migration`, so no row was written to
  `supabase_migrations.schema_migrations`. Combined with FLAG-010, **both**
  mechanical checks for 011 currently read "never ran" and both are wrong —
  which is precisely the shape `CLAUDE.md` rule 1 warns about ("verify by row
  count or the ledger, never by the file existing"), except here the ledger is
  the thing lying. Writing that ledger row is mine to do and is blocked on
  database access. Until it exists, the only trustworthy evidence that 011 ran
  is Design's content hash: `md5(skill ids) = 332919b9…`,
  `md5(edge pairs) = 58cdc43a…`, both file-equals-db.

- **FLAG-010 is now honest, not yet fixed.** That was the instruction and the
  distinction matters: pass/fail logic is byte-for-byte the same, and a test
  (`"pass/fail logic is UNCHANGED"`) pins every verdict so that a later
  threshold change has to be deliberate. What changed is that a non-"applied"
  verdict must now carry its evidence. On the next production read, the same
  `"missing"` will come with `rowCount`, `unfilteredRowCount`,
  `expectedAtLeast` and the raw message — which separates the three causes
  that currently collapse into one word: the probe saw zero rows, or it saw
  184 and the floor is wrong, or `hub=eysh` matched nothing while the table is
  full. **The endpoint has not been re-read from production** (see Blocked
  on), so FLAG-010 stays OPEN and the diagnosis is still Design's, untested.

- **The `topics` / `problems` drop is cancelled in writing.**
  `010_skill_graph.sql` §5 still contains a commented-out drop that tells the
  reader to "uncomment as its own migration (011)". Two traps in that: 011 is
  taken by the ЭЕШ seed, and the Stream B sign-off it waits on no longer
  exists as a chat. I did not edit 010 — it is applied, and applied files are
  not rewritten after the fact — so the cancellation is recorded in
  `supabase/migrations/NUMBERING.md`. `topics`=13, `problems`=20, `streaks`=2
  are live and load-bearing: the legacy course pages run on them until each
  door is migrated.

- **`/docs/plan/` still does not exist in this repository.** Checked again
  today against every branch on `origin`. `01-ARCHITECTURE.md` and
  `04-WORK-ORDERS.md` are owner-held. The two rewritten rules are therefore in
  `CLAUDE.md`, which that file itself designates as the working copy, with a
  note recording the two corrections the owner still needs to make in their
  own copy — including that its "Dropped — all zero rows" section names three
  tables that hold live rows and currently reads as an instruction to delete
  real data.

- **`CLAUDE.md` on `origin/main` is still the four-chat version** (`550fd74`).
  It does not mention ship/content modes, does not close Design, and lists
  IB/AP under "Not building, by decision (until 2027)". I worked from Khas's
  message, not the file, and have amended the product rules. The ownership
  table and the mode protocol still need writing by whoever holds the master.

- **Grades 2–4 remain out of navigation, and I left them there.** That is a
  separate and older owner call (2026-08-13, "elementary is the last thing we
  worry about"), not part of the Phase 0 cut being reversed. `ALL_GRADES` in
  `lib/genmath-spines.ts` marks 1–5 inactive. If "the grade courses all stay
  live" was meant to include them, it is one line plus the catalog section —
  say so and it is a ten-minute job.

- Nav state as found, before I changed anything: **nothing was left to undo**,
  and I reached that independently before reading Design's handover — the two
  reports agree route for route, including the no-sitemap finding.
  All four hubs are in the header, `/math` links the twelve topic and
  integrated courses plus every active grade, `/practice/ib` links its three
  courses, and `data/unpublished-routes.json` is down to `/practice/session`
  alone — so nothing carries `noindex` any more except that one route, which
  is correct (its tables were dropped by 010; it would throw on load). The one
  real finding is that **there is no sitemap and no robots.txt anywhere in the
  repo** — no `app/sitemap.ts`, no `public/sitemap.xml`. So "missing from the
  sitemap" is true of every route on the site equally, and always has been.
  Nothing was cut from a sitemap that never existed. Building one is new work,
  not an undo, so I have not done it.
