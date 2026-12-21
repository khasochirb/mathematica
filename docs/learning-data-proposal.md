# Learning-data tracking — proposal (21 Dec 2026)

Status: **proposal, nothing built.** Request relayed from Khas's other chat:
measure student performance and run small learning studies in 2027.
Written by Build after reading the production schema read-only.

## What production holds today (real row counts, 21 Dec)

| Table | Rows | Relevance |
|---|---|---|
| `profiles` | 30 | the students (all minors are possible) |
| `attempts` | 121 (3 users) | already the per-answer log; has `skill_id`, `source`, `session_kind`, `mode`, `time_spent_seconds`, `test_id` |
| `section2_attempts` | 109 | ЭШ Section 2 per-slot answers, already has `session_id`, points |
| `skills` | 184 | the skill graph; `hub` is limited to `eysh` / `sat` |
| `skill_state` | 0 | mastery table, never written yet |
| `events` | 139 | free-form analytics events |
| `refinement_loop_sessions` | 9 | a tutoring flow, not a study session |

Five findings that shape the design:

1. **The problem bank writes nothing to the database.** Bank answers
   (`lib/use-bank-work.ts`) live in the browser's localStorage only. The bank is
   where most practice now happens, so today it is invisible to any study.
2. **No attempt has been recorded since 23 Sep 2026**, and **0 of 121 attempts
   carry a `skill_id`.** Architecture rule 2 ("every attempt writes `skill_id`")
   is not yet true in production.
3. **Attempts are inserted from the browser** (`lib/use-performance.ts`), and
   `authenticated` still holds INSERT on `attempts`. The request asks for
   server-side logging, which is also what the cybersecurity manual wants: a
   client can currently write any `is_correct` it likes. Moving the write to the
   server and revoking the grant (and the policy with it, rule 4) closes that.
4. **Bank skill ids are not in `skills`.** The new bank uses ids such as
   `a2.exponent-laws`. `skills` holds 184 ЭШ/SAT ids and its `hub` check admits
   no IB, AP or general course. Tagging needs the graph widened first.
5. **There is no safe preview database.** Vercel previews use the production
   Supabase keys, and the staging project (`mongol-potential-staging`) is paused.
   A preview link that exercises new tables means either unpausing staging, a
   Supabase branch, or applying the migrations to production (additive only).
   That is Khas's call (see "Decisions" below).

## Proposed fit — extend, don't duplicate

The request's eight items map onto what exists like this. Extending `attempts`
keeps rule 6 (one mastery module reading one log) and keeps the 121 existing
rows usable.

| # | Asked for | Proposal |
|---|---|---|
| 1 | Skill tags on problems | **In content, not the DB.** Problems live in `data/` JSON, not in a table. Add `skill` (primary), `skills2` (optional secondary), `exam[]`, `difficulty 1–5` to every bank variant / test question; back-fill by a script per bank, gated by `verify:bank`. Widen `skills.hub` to `ib`, `ap`, `general` and seed the course skill ids. |
| 2 | `problem_attempt` | **Extend `attempts`**: add `problem_id` (stable content id), `exam`, `difficulty`, `hints_used`, `viewed_solution`, `attempt_number`, `session_id`, `time_spent_ms`; widen `source` to `practice / review / test` (map `drill`→`practice`). Written only by a new `POST /api/attempt` route that recomputes `is_correct` from the content on the server. Bank, tests and placement all call it. |
| 3 | `test_result` | New table: `id, user_id, test_id, exam, score, max_score, skill_scores jsonb, duration_ms, created_at`. Written by the server at test submit. |
| 4 | `session` | New table `study_sessions`: `id, user_id, started_at, ended_at, problems_attempted`. Opened by the server on the first attempt after 30 min idle, closed lazily. (`refinement_loop_sessions` stays separate: it is a tutoring flow.) |
| 5 | `study_group` | New table `study_assignments`: `user_id, study_name, group, assigned_at`, primary key `(user_id, study_name)` so assignment is fixed per study; group drawn server-side at first exposure. Studies declared in code (`lib/studies.ts`) so a study cannot be invented from the client. |
| 6 | Parent consent | New table `research_consent`: `user_id, granted boolean, version, decided_at, decided_by`. History kept (one row per decision; latest wins). No consent = included in own stats, excluded from exports. Mongolian text written natively (not translated) and versioned in code; English gist as given. |
| 7 | Research export | A `security definer` function / server script returning a view keyed by a **salted hash of user_id per export**, no names, emails, phones, usernames or display names; rows only for users whose latest consent is `granted`. Run by Khas, never exposed as a public route. |
| 8 | RLS | Every new table: RLS on, `select` where `auth.uid() = user_id`, **no client insert/update/delete grants at all** (writes only via the server with the service role). `study_assignments` not readable by the student (knowing your group can bias a study). |

Nice-to-have (per-skill accuracy and time trends, test score history): reads
over `attempts` and `test_result`, shown in the existing Progress tab (rule 3),
so no new route (rule 4).

## Order of work (each step its own commit, migrations numbered 019+)

1. Migration 019: extend `attempts`, create `test_results`, `study_sessions`,
   `study_assignments`, `research_consent`, RLS + grants; widen `skills.hub`.
   Raise an ops flag in `memory/flags.md`. **Security reviews the RLS before it
   is applied.**
2. `POST /api/attempt` + server-side session handling; move every client
   insert onto it; then revoke the client INSERT grant and its policy.
3. Back-fill skill / exam / difficulty tags in the content, gate in `verify:bank`.
4. Consent screen (parent-facing, Mongolian first) and the export script.
5. Progress-tab trends.

## Decisions for Khas

- **Preview database:** unpause staging (cleanest), use a Supabase branch, or
  apply the additive migration to production before review?
- **Mode:** this is ship work. The session that received it was a content
  session (the bank rebuild), so CLAUDE.md wants it run as its own ship session.
- **Name:** the request uses the retired long form of the exam name; the site's convention is «ЭШ». Proposal
  uses `esh` in data and ЭШ in text.
- **Who gives consent:** the account belongs to the student; the request wants
  *parent* consent. Is a checkbox the student ticks "with a parent" enough, or
  does a parent need their own confirmation (e.g. a link sent to a parent's
  phone)? This decides the consent flow.
