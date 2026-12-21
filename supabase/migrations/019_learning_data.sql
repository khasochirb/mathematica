-- ============================================================
-- 019: learning-data tracking (attempt detail, test results, study
--      sessions, study groups, research consent, skill seed)
-- ============================================================
-- Proposal: docs/learning-data-proposal.md. Owner's call (21 Dec 2026):
-- apply to production as ADDITIVE ONLY before review. Nothing in the
-- production app writes to these columns/tables until the
-- LEARNING_DATA_WRITES switch is turned on (lib/learning-data.ts).
--
-- Shape of every new table (the skill_state pattern, see 017):
--   RLS on; a student may SELECT their own rows; NO client INSERT, UPDATE,
--   DELETE or TRUNCATE grant at all; every write goes through the server
--   with the service role. No policy is left behind a revoked grant
--   (CLAUDE.md rule 4) because no write policy is created in the first place.
--
-- attempts is different: the legacy ЭШ pages still insert from the browser
-- (lib/use-performance.ts). Removing that is a later step. Here the table-
-- level INSERT grant is replaced by a COLUMN-level one on exactly the
-- columns that code writes, so the new research columns below can only be
-- written by the server (rule 5: RLS gates rows, never columns). Existing
-- behaviour is unchanged.
--
-- Additive: no column, row or table is dropped or rewritten. The only
-- constraints touched are two CHECKs, widened (never narrowed).

BEGIN;

-- ---------------------------------------------------------------- skills
-- The hub check only admitted 'eysh' and 'sat'. Problem-bank units are
-- seeded below as skills 'bank.<subject>.<unit>' in hubs general / sat / ib.
ALTER TABLE public.skills DROP CONSTRAINT skills_hub_check;
ALTER TABLE public.skills ADD CONSTRAINT skills_hub_check
  CHECK (hub = ANY (ARRAY['eysh', 'sat', 'ib', 'ap', 'general']));

-- -------------------------------------------------------------- attempts
ALTER TABLE public.attempts
  ADD COLUMN problem_id        text,                 -- stable content id (bank variant id)
  ADD COLUMN skills_secondary  text[],               -- finer skill ids; no FK on purpose
  ADD COLUMN exam              text CHECK (exam IS NULL OR exam = ANY (ARRAY['esh', 'sat', 'ib', 'ap', 'general'])),
  ADD COLUMN difficulty        smallint CHECK (difficulty IS NULL OR difficulty BETWEEN 1 AND 5),
  ADD COLUMN time_spent_ms     integer CHECK (time_spent_ms IS NULL OR time_spent_ms >= 0),
  ADD COLUMN hints_used        smallint CHECK (hints_used IS NULL OR hints_used >= 0),
  ADD COLUMN viewed_solution   boolean,
  ADD COLUMN attempt_number    integer CHECK (attempt_number IS NULL OR attempt_number >= 1),
  ADD COLUMN session_id        uuid,
  ADD COLUMN logged_by         text NOT NULL DEFAULT 'client' CHECK (logged_by = ANY (ARRAY['client', 'server']));

COMMENT ON COLUMN public.attempts.logged_by IS
  'server = written by POST /api/attempt, which recomputes is_correct from the content. Only server rows are research evidence.';

ALTER TABLE public.attempts DROP CONSTRAINT attempts_source_check;
ALTER TABLE public.attempts ADD CONSTRAINT attempts_source_check
  CHECK (source IS NULL OR source = ANY (ARRAY['test', 'drill', 'practice', 'review']));

-- Column-level INSERT for the legacy browser writer; the new columns are server-only.
REVOKE INSERT ON public.attempts FROM authenticated, anon;
GRANT INSERT (user_id, question_id, test_id, user_answer, correct_answer, is_correct, topic, subtopic,
              answered_at, time_spent_seconds, source, context, skill_id, confidence, session_kind, mode)
  ON public.attempts TO authenticated;

CREATE INDEX attempts_user_problem_idx ON public.attempts (user_id, problem_id) WHERE problem_id IS NOT NULL;
CREATE INDEX attempts_user_skill_time_idx ON public.attempts (user_id, skill_id, answered_at);

-- -------------------------------------------------------- study_sessions
CREATE TABLE public.study_sessions (
  id                  uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id             uuid NOT NULL REFERENCES public.profiles (id) ON DELETE CASCADE,
  started_at          timestamptz NOT NULL DEFAULT now(),
  ended_at            timestamptz NOT NULL DEFAULT now(),   -- last activity; a session ends after 30 idle minutes
  problems_attempted  integer NOT NULL DEFAULT 0
);
CREATE INDEX study_sessions_user_idx ON public.study_sessions (user_id, ended_at DESC);
ALTER TABLE public.attempts
  ADD CONSTRAINT attempts_session_id_fkey FOREIGN KEY (session_id) REFERENCES public.study_sessions (id) ON DELETE SET NULL;

-- ---------------------------------------------------------- test_results
CREATE TABLE public.test_results (
  id           uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id      uuid NOT NULL REFERENCES public.profiles (id) ON DELETE CASCADE,
  test_id      text NOT NULL,
  exam         text NOT NULL CHECK (exam = ANY (ARRAY['esh', 'sat', 'ib', 'ap', 'general'])),
  score        numeric NOT NULL CHECK (score >= 0),
  max_score    numeric NOT NULL CHECK (max_score > 0),
  skill_scores jsonb NOT NULL DEFAULT '{}'::jsonb,   -- { skill_id: { "score": n, "max": n } }
  duration_ms  integer CHECK (duration_ms IS NULL OR duration_ms >= 0),
  session_id   uuid REFERENCES public.study_sessions (id) ON DELETE SET NULL,
  created_at   timestamptz NOT NULL DEFAULT now(),
  CHECK (score <= max_score)
);
CREATE INDEX test_results_user_idx ON public.test_results (user_id, created_at DESC);

-- ----------------------------------------------------- study_assignments
-- Random, fixed per study: one row per (student, study), drawn by the server
-- at first exposure and never rewritten. NOT readable by the student —
-- knowing your group can bias the study.
CREATE TABLE public.study_assignments (
  user_id      uuid NOT NULL REFERENCES public.profiles (id) ON DELETE CASCADE,
  study_name   text NOT NULL CHECK (study_name ~ '^[a-z0-9][a-z0-9-]{1,62}$'),
  study_group  text NOT NULL,
  assigned_at  timestamptz NOT NULL DEFAULT now(),
  PRIMARY KEY (user_id, study_name)
);

-- ------------------------------------------------------ research_consent
-- One row per decision, never updated: the latest row is the current answer.
-- Without a granted latest row a student keeps their own stats but is left
-- out of every research export.
CREATE TABLE public.research_consent (
  id          uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id     uuid NOT NULL REFERENCES public.profiles (id) ON DELETE CASCADE,
  granted     boolean NOT NULL,
  version     text NOT NULL,          -- consent text version, lib/consent.ts
  decided_at  timestamptz NOT NULL DEFAULT now(),
  decided_by  text NOT NULL DEFAULT 'student_with_parent' CHECK (decided_by = ANY (ARRAY['student_with_parent', 'parent']))
);
CREATE INDEX research_consent_user_idx ON public.research_consent (user_id, decided_at DESC);

-- ------------------------------------------------------------ privileges
ALTER TABLE public.study_sessions    ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.test_results      ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.study_assignments ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.research_consent  ENABLE ROW LEVEL SECURITY;

REVOKE ALL ON public.study_sessions, public.test_results, public.study_assignments, public.research_consent
  FROM anon, authenticated;
GRANT SELECT ON public.study_sessions, public.test_results, public.research_consent TO authenticated;

CREATE POLICY study_sessions_select_own   ON public.study_sessions   FOR SELECT TO authenticated USING (auth.uid() = user_id);
CREATE POLICY test_results_select_own     ON public.test_results     FOR SELECT TO authenticated USING (auth.uid() = user_id);
CREATE POLICY research_consent_select_own ON public.research_consent FOR SELECT TO authenticated USING (auth.uid() = user_id);
-- study_assignments: no grant, no policy. Server only.

-- ------------------------------------------------------- research export
-- Anonymised: a per-export salted hash replaces the user id; no name,
-- username, email or phone is ever selected. Only students whose LATEST
-- consent row is granted, and only server-logged attempts. Callable by the
-- service role only (Khas's export script), never by a client.
CREATE OR REPLACE FUNCTION public.research_export_attempts(salt text)
RETURNS TABLE (
  student text, problem_id text, skill_id text, skills_secondary text[], exam text, difficulty smallint,
  is_correct boolean, time_spent_ms integer, hints_used smallint, viewed_solution boolean,
  attempt_number integer, source text, session text, study_groups jsonb, answered_at timestamptz
)
LANGUAGE sql STABLE SECURITY DEFINER SET search_path = public AS $$
  WITH consented AS (
    SELECT DISTINCT ON (user_id) user_id, granted
    FROM research_consent ORDER BY user_id, decided_at DESC
  )
  SELECT encode(extensions.digest(salt || a.user_id::text, 'sha256'), 'hex'),
         a.problem_id, a.skill_id, a.skills_secondary, a.exam, a.difficulty,
         a.is_correct, a.time_spent_ms, a.hints_used, a.viewed_solution,
         a.attempt_number, a.source,
         CASE WHEN a.session_id IS NULL THEN NULL ELSE encode(extensions.digest(salt || a.session_id::text, 'sha256'), 'hex') END,
         (SELECT coalesce(jsonb_object_agg(s.study_name, s.study_group), '{}'::jsonb)
            FROM study_assignments s WHERE s.user_id = a.user_id),
         a.answered_at
  FROM attempts a JOIN consented c ON c.user_id = a.user_id AND c.granted
  WHERE a.logged_by = 'server' AND length(salt) >= 16
$$;

CREATE OR REPLACE FUNCTION public.research_export_tests(salt text)
RETURNS TABLE (student text, test_id text, exam text, score numeric, max_score numeric,
               skill_scores jsonb, duration_ms integer, study_groups jsonb, created_at timestamptz)
LANGUAGE sql STABLE SECURITY DEFINER SET search_path = public AS $$
  WITH consented AS (
    SELECT DISTINCT ON (user_id) user_id, granted
    FROM research_consent ORDER BY user_id, decided_at DESC
  )
  SELECT encode(extensions.digest(salt || t.user_id::text, 'sha256'), 'hex'),
         t.test_id, t.exam, t.score, t.max_score, t.skill_scores, t.duration_ms,
         (SELECT coalesce(jsonb_object_agg(s.study_name, s.study_group), '{}'::jsonb)
            FROM study_assignments s WHERE s.user_id = t.user_id),
         t.created_at
  FROM test_results t JOIN consented c ON c.user_id = t.user_id AND c.granted
  WHERE length(salt) >= 16
$$;

REVOKE ALL ON FUNCTION public.research_export_attempts(text) FROM PUBLIC, anon, authenticated;
REVOKE ALL ON FUNCTION public.research_export_tests(text)    FROM PUBLIC, anon, authenticated;
GRANT EXECUTE ON FUNCTION public.research_export_attempts(text) TO service_role;
GRANT EXECUTE ON FUNCTION public.research_export_tests(text)    TO service_role;

COMMIT;

-- The skill seed (one row per problem-bank unit) is applied separately as
-- 020_seed_bank_skills.sql, generated by scripts/learning/gen_skill_seed.py,
-- because it is data, it is long, and it is idempotent (ON CONFLICT DO NOTHING).
