-- ============================================================
-- 021: put `id` back in the browser's INSERT columns on attempts
-- ============================================================
-- 019 replaced the table-level INSERT grant with a column list and left out
-- `id`. lib/use-performance.ts migrates a signed-out student's practice on
-- sign-in with `upsert(rows, { onConflict: "id", ignoreDuplicates: true })`,
-- which sends its own ids, so that migration failed between 019 and this.
-- Found by reading the code the same session, applied minutes after 019;
-- no write is known to have been lost (the anon queue retries on failure).
GRANT INSERT (id) ON public.attempts TO authenticated;
