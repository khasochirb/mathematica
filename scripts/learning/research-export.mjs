#!/usr/bin/env node
// Anonymised research export (learning-data request, 21 Dec 2026).
//
//   SUPABASE_URL=... SUPABASE_SERVICE_ROLE_KEY=... node scripts/learning/research-export.mjs [outDir]
//
// Run on the owner's machine only. The service-role key never goes in the
// repository, a Vercel variable the client can see, or a chat.
//
// What comes out: two CSVs, attempts and test results, for students whose
// LATEST consent decision is "yes" to a consent text version still listed in
// research_consent_versions (migrations 019 + 022 do that filter in the
// database, not here). Self-marked answers are left out: they are the
// student's own word, not evidence.
//
// How far the anonymisation goes, stated honestly:
//   - Students appear as a salted SHA-256 of their internal id. The salt is
//     random per export and never written anywhere, so two exports cannot be
//     joined on the student column (a study that follows one cohort over time
//     takes ONE export at the end, not several stitched together).
//   - There are no absolute timestamps: day_index and seconds_from_first count
//     from each student's first exported event, so a row cannot be matched back
//     to the database on (time, problem).
//   - No name, email, phone or raw user id is in either output.
//   - It is still pseudonymous data about minors, not anonymous data: a small
//     cohort, a rare problem or a known study group can narrow a row down to a
//     person. Keep the files off shared drives, share only aggregates outside
//     the team, and delete them when the study ends.
//
// The output directory is gitignored (research-exports/). Never commit it.

import { createClient } from "@supabase/supabase-js";
import { randomBytes } from "node:crypto";
import { mkdirSync, writeFileSync } from "node:fs";
import { join } from "node:path";

const url = process.env.SUPABASE_URL ?? process.env.NEXT_PUBLIC_SUPABASE_URL;
const key = process.env.SUPABASE_SERVICE_ROLE_KEY;
if (!url || !key) {
  console.error("Set SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY in the environment (never in a file in this repo).");
  process.exit(1);
}

const outDir = process.argv[2] ?? "research-exports";
const salt = randomBytes(32).toString("hex");
const db = createClient(url, key, { auth: { persistSession: false } });
const PAGE = 1000;

async function fetchAll(fn) {
  const rows = [];
  for (let from = 0; ; from += PAGE) {
    const { data, error } = await db.rpc(fn, { salt }).range(from, from + PAGE - 1);
    if (error) throw new Error(`${fn}: ${error.message}`);
    rows.push(...data);
    if (data.length < PAGE) return rows;
  }
}

function cell(v) {
  if (v === null || v === undefined) return "";
  const s = typeof v === "object" ? JSON.stringify(v) : String(v);
  return /[",\n\r]/.test(s) ? `"${s.replace(/"/g, '""')}"` : s;
}

function toCsv(rows) {
  if (rows.length === 0) return "";
  const cols = Object.keys(rows[0]);
  return [cols.join(","), ...rows.map((r) => cols.map((c) => cell(r[c])).join(","))].join("\n") + "\n";
}

const stamp = new Date().toISOString().slice(0, 19).replace(/[:T]/g, "-");
mkdirSync(outDir, { recursive: true });
for (const [fn, name] of [
  ["research_export_attempts", "attempts"],
  ["research_export_tests", "test_results"],
]) {
  const rows = await fetchAll(fn);
  const file = join(outDir, `${stamp}_${name}.csv`);
  writeFileSync(file, toCsv(rows));
  console.log(`${name}: ${rows.length} rows -> ${file}`);
}
console.log("Salt discarded. These files cannot be linked back to accounts or to other exports.");
