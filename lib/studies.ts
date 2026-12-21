// Learning studies: declared here, assigned on the server, never chosen by
// the client.
//
// A study is a name and its groups. A student is placed in a group the first
// time the study touches them (assignStudyGroup), uniformly at random, and the
// row in `study_assignments` is never rewritten — so a student stays in the
// same group for the life of the study. Students cannot read their own
// assignment (no grant; migration 019): knowing the group can bias the result.
//
// To run a study: add it to STUDIES, call studyGroup() wherever the two
// versions differ (server side), and the research export carries each
// student's group next to their attempts. Remove nothing from STUDIES once it
// has assigned anyone; mark it `active: false` instead.

import type { SupabaseClient } from "@supabase/supabase-js";
import { randomInt } from "crypto";

export type Study = {
  name: string; // ^[a-z0-9][a-z0-9-]{1,62}$, matched by the table's CHECK
  groups: readonly string[];
  active: boolean;
  /** What it tests, in a sentence, for whoever reads the export. */
  question: string;
};

export const STUDIES: readonly Study[] = [
  // Example, inactive until Khas starts it:
  {
    name: "hints-first-2027",
    groups: ["control", "hint-first"],
    active: false,
    question: "Does offering the first hint before a student answers raise accuracy on the next similar problem?",
  },
];

export function findStudy(name: string): Study | null {
  return STUDIES.find((s) => s.name === name) ?? null;
}

/** Uniform draw; injectable for tests. */
export function drawGroup(study: Study, pick: (n: number) => number = (n) => randomInt(n)): string {
  return study.groups[pick(study.groups.length)];
}

/**
 * The student's group in an active study, assigning one on first touch.
 * Concurrent first touches are safe: the primary key (user_id, study_name)
 * lets one insert win and every caller then reads that row.
 */
export async function studyGroup(admin: SupabaseClient, userId: string, name: string): Promise<string | null> {
  const study = findStudy(name);
  if (!study || !study.active) return null;
  await admin
    .from("study_assignments")
    .upsert({ user_id: userId, study_name: name, study_group: drawGroup(study) }, { onConflict: "user_id,study_name", ignoreDuplicates: true });
  const { data } = await admin
    .from("study_assignments")
    .select("study_group")
    .eq("user_id", userId)
    .eq("study_name", name)
    .maybeSingle();
  return (data?.study_group as string | undefined) ?? null;
}
