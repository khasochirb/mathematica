-- 022_learning_data_hardening.sql — fixes from the security review of 019–021
-- (21 Dec 2026). Additive: one column, one table, one function; the two
-- export functions are replaced (their result columns change, so DROP+CREATE).
--
-- M1  attempts.self_marked: a self-marked open answer is the student's own
--     word. It is kept for the student's stats and never exported as evidence.
--     Note what server grading does and does not prove: the answer key is in
--     the browser, so a picked/typed answer is validated, not proven honest.
-- M2  log_bank_attempt(): attempt numbering, the session bump and the insert
--     run in ONE transaction under a per-student advisory lock, with a
--     per-student per-minute cap that holds even when the edge limiter
--     (Upstash) is not configured.
-- M4  research_consent_versions: only a "yes" to an ACCEPTED text version
--     counts. Changing the wording means a new CONSENT_VERSION, added here.
--     If the change is material, also DELETE the old version's row: every
--     "yes" given to the old words then stops counting until re-asked.
-- L5  Exports carry no absolute timestamps: day_index and seconds_from_first
--     are measured from the student's first exported event, so a row cannot
--     be joined back to attempts on (answered_at, problem_id).
-- L6  Exports are ORDER BY'd, so paging with .range() is stable.
-- N8  search_path = public, pg_temp on every SECURITY DEFINER function.
--
-- Client grants on attempts are unchanged: self_marked is not in the column
-- list, so a browser insert always gets the default (false) and is
-- logged_by='client' anyway, which the export ignores.

BEGIN;

-- M1 -------------------------------------------------------------------------
ALTER TABLE public.attempts ADD COLUMN IF NOT EXISTS self_marked boolean NOT NULL DEFAULT false;

-- M4 -------------------------------------------------------------------------
CREATE TABLE public.research_consent_versions (
  version     text PRIMARY KEY CHECK (version ~ '^[0-9]{4}-[0-9]{2}-[0-9]{2}\.[a-z]{2}[0-9]+$'),
  accepted_at timestamptz NOT NULL DEFAULT now(),
  note        text
);
ALTER TABLE public.research_consent_versions ENABLE ROW LEVEL SECURITY;
REVOKE ALL ON public.research_consent_versions FROM anon, authenticated;
INSERT INTO public.research_consent_versions (version, note)
VALUES ('2026-12-21.mn1', 'First text: student reads and ticks with a parent or guardian (lib/consent.ts).');

-- M2 -------------------------------------------------------------------------
CREATE OR REPLACE FUNCTION public.log_bank_attempt(
  p_user uuid, p_row jsonb, p_idle_seconds integer, p_per_minute integer
) RETURNS TABLE (status text, attempt_number integer)
LANGUAGE plpgsql SECURITY INVOKER SET search_path = public, pg_temp AS $$
DECLARE
  v_recent  integer;
  v_n       integer;
  v_session uuid;
BEGIN
  PERFORM pg_advisory_xact_lock(hashtextextended('log_bank_attempt:' || p_user::text, 0));

  SELECT count(*) INTO v_recent FROM attempts a
   WHERE a.user_id = p_user AND a.logged_by = 'server' AND a.answered_at > now() - interval '60 seconds';
  IF v_recent >= p_per_minute THEN
    RETURN QUERY SELECT 'rate_limited'::text, NULL::integer;
    RETURN;
  END IF;

  SELECT count(*) + 1 INTO v_n FROM attempts a
   WHERE a.user_id = p_user AND a.problem_id = p_row->>'problem_id';

  UPDATE study_sessions s SET ended_at = now(), problems_attempted = s.problems_attempted + 1
   WHERE s.id = (SELECT id FROM study_sessions
                  WHERE user_id = p_user AND ended_at >= now() - make_interval(secs => p_idle_seconds)
                  ORDER BY ended_at DESC LIMIT 1)
  RETURNING s.id INTO v_session;
  IF v_session IS NULL THEN
    INSERT INTO study_sessions (user_id, started_at, ended_at, problems_attempted)
    VALUES (p_user, now(), now(), 1) RETURNING id INTO v_session;
  END IF;

  INSERT INTO attempts (
    user_id, question_id, problem_id, user_answer, correct_answer, is_correct, self_marked,
    topic, subtopic, context, skill_id, skills_secondary, exam, difficulty,
    time_spent_ms, time_spent_seconds, hints_used, viewed_solution,
    attempt_number, source, session_id, logged_by
  ) VALUES (
    p_user, p_row->>'problem_id', p_row->>'problem_id', p_row->>'user_answer', p_row->>'correct_answer',
    (p_row->>'is_correct')::boolean, coalesce((p_row->>'self_marked')::boolean, false),
    p_row->>'topic', p_row->>'subtopic', p_row->>'context',
    -- an unseeded unit logs with no skill rather than failing the FK
    (SELECT k.id FROM skills k WHERE k.id = p_row->>'skill_id'),
    CASE WHEN jsonb_typeof(p_row->'skills_secondary') = 'array'
         THEN ARRAY(SELECT jsonb_array_elements_text(p_row->'skills_secondary')) END,
    p_row->>'exam', (p_row->>'difficulty')::smallint,
    (p_row->>'time_spent_ms')::integer, (p_row->>'time_spent_seconds')::integer,
    (p_row->>'hints_used')::smallint, (p_row->>'viewed_solution')::boolean,
    v_n, p_row->>'source', v_session, 'server'
  );

  RETURN QUERY SELECT 'logged'::text, v_n;
END
$$;
REVOKE ALL ON FUNCTION public.log_bank_attempt(uuid, jsonb, integer, integer) FROM PUBLIC, anon, authenticated;
GRANT EXECUTE ON FUNCTION public.log_bank_attempt(uuid, jsonb, integer, integer) TO service_role;

-- M4 + L5 + L6 + N8: the exports ------------------------------------------------
DROP FUNCTION public.research_export_attempts(text);
DROP FUNCTION public.research_export_tests(text);

CREATE FUNCTION public.research_export_attempts(salt text)
RETURNS TABLE (
  student text, problem_id text, skill_id text, skills_secondary text[], exam text, difficulty smallint,
  is_correct boolean, time_spent_ms integer, hints_used smallint, viewed_solution boolean,
  attempt_number integer, source text, session text, study_groups jsonb,
  day_index integer, seconds_from_first integer
)
LANGUAGE sql STABLE SECURITY DEFINER SET search_path = public, pg_temp AS $$
  WITH latest AS (
    SELECT DISTINCT ON (user_id) user_id, granted, version
    FROM research_consent ORDER BY user_id, decided_at DESC
  ), consented AS (
    SELECT l.user_id FROM latest l
    JOIN research_consent_versions v ON v.version = l.version
    WHERE l.granted
  ), events AS (
    SELECT a.user_id, a.answered_at AS t FROM attempts a
     WHERE a.logged_by = 'server' AND NOT a.self_marked
    UNION ALL
    SELECT t.user_id, t.created_at FROM test_results t
  ), origin AS (
    SELECT user_id, min(t) AS t0 FROM events GROUP BY user_id
  )
  SELECT encode(extensions.digest(salt || a.user_id::text, 'sha256'), 'hex'),
         a.problem_id, a.skill_id, a.skills_secondary, a.exam, a.difficulty,
         a.is_correct, a.time_spent_ms, a.hints_used, a.viewed_solution,
         a.attempt_number, a.source,
         CASE WHEN a.session_id IS NULL THEN NULL ELSE encode(extensions.digest(salt || a.session_id::text, 'sha256'), 'hex') END,
         (SELECT coalesce(jsonb_object_agg(s.study_name, s.study_group), '{}'::jsonb)
            FROM study_assignments s WHERE s.user_id = a.user_id),
         (a.answered_at::date - o.t0::date),
         floor(extract(epoch FROM a.answered_at - o.t0))::integer
  FROM attempts a
  JOIN consented c ON c.user_id = a.user_id
  JOIN origin o ON o.user_id = a.user_id
  WHERE a.logged_by = 'server' AND NOT a.self_marked AND length(salt) >= 16
  ORDER BY 1, 16, 2
$$;

CREATE FUNCTION public.research_export_tests(salt text)
RETURNS TABLE (student text, test_id text, exam text, score numeric, max_score numeric,
               skill_scores jsonb, duration_ms integer, study_groups jsonb,
               day_index integer, seconds_from_first integer)
LANGUAGE sql STABLE SECURITY DEFINER SET search_path = public, pg_temp AS $$
  WITH latest AS (
    SELECT DISTINCT ON (user_id) user_id, granted, version
    FROM research_consent ORDER BY user_id, decided_at DESC
  ), consented AS (
    SELECT l.user_id FROM latest l
    JOIN research_consent_versions v ON v.version = l.version
    WHERE l.granted
  ), events AS (
    SELECT a.user_id, a.answered_at AS t FROM attempts a
     WHERE a.logged_by = 'server' AND NOT a.self_marked
    UNION ALL
    SELECT t.user_id, t.created_at FROM test_results t
  ), origin AS (
    SELECT user_id, min(t) AS t0 FROM events GROUP BY user_id
  )
  SELECT encode(extensions.digest(salt || t.user_id::text, 'sha256'), 'hex'),
         t.test_id, t.exam, t.score, t.max_score, t.skill_scores, t.duration_ms,
         (SELECT coalesce(jsonb_object_agg(s.study_name, s.study_group), '{}'::jsonb)
            FROM study_assignments s WHERE s.user_id = t.user_id),
         (t.created_at::date - o.t0::date),
         floor(extract(epoch FROM t.created_at - o.t0))::integer
  FROM test_results t
  JOIN consented c ON c.user_id = t.user_id
  JOIN origin o ON o.user_id = t.user_id
  WHERE length(salt) >= 16
  ORDER BY 1, 10, 2
$$;

REVOKE ALL ON FUNCTION public.research_export_attempts(text) FROM PUBLIC, anon, authenticated;
REVOKE ALL ON FUNCTION public.research_export_tests(text)    FROM PUBLIC, anon, authenticated;
GRANT EXECUTE ON FUNCTION public.research_export_attempts(text) TO service_role;
GRANT EXECUTE ON FUNCTION public.research_export_tests(text)    TO service_role;

COMMIT;
