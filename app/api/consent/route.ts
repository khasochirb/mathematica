export const dynamic = "force-dynamic";

// GET  /api/consent — the student's current research-consent decision.
// POST /api/consent { granted, version } — record a new decision.
//
// Decisions are appended, never updated (migration 019): the latest row is
// the answer and the history stays. The client cannot write the table
// itself; this route is the only writer, and it only accepts the consent
// text version currently shown (lib/consent.ts), so a stored "yes" always
// points at the words that were actually read.

import { NextRequest, NextResponse } from "next/server";
import { createAdminClient } from "@/lib/supabase";
import { getAuthUser } from "@/lib/server-auth";
import { CONSENT_VERSION, type ConsentState } from "@/lib/consent";
import { learningWritesEnabled } from "@/lib/learning-data";

export async function GET(req: NextRequest) {
  const user = await getAuthUser(req);
  if (!user) return NextResponse.json({ error: "Unauthorized" }, { status: 401 });
  const { data, error } = await createAdminClient()
    .from("research_consent")
    .select("granted, version, decided_at")
    .eq("user_id", user.id)
    .order("decided_at", { ascending: false })
    .limit(1)
    .maybeSingle();
  if (error) return NextResponse.json({ error: "Unavailable" }, { status: 503 });
  const consent: ConsentState = data ? { granted: data.granted, version: data.version, decidedAt: data.decided_at } : null;
  return NextResponse.json({ consent, currentVersion: CONSENT_VERSION, writable: learningWritesEnabled() });
}

export async function POST(req: NextRequest) {
  const user = await getAuthUser(req);
  if (!user) return NextResponse.json({ error: "Unauthorized" }, { status: 401 });
  let body: { granted?: unknown; version?: unknown };
  try {
    body = await req.json();
  } catch {
    return NextResponse.json({ error: "Bad request" }, { status: 400 });
  }
  if (typeof body.granted !== "boolean" || body.version !== CONSENT_VERSION) {
    return NextResponse.json({ error: "Bad request" }, { status: 400 });
  }
  if (!learningWritesEnabled()) return NextResponse.json({ saved: false }, { status: 202 });
  const { data, error } = await createAdminClient()
    .from("research_consent")
    .insert({ user_id: user.id, granted: body.granted, version: CONSENT_VERSION, decided_by: "student_with_parent" })
    .select("granted, version, decided_at")
    .single();
  if (error) return NextResponse.json({ error: "Write failed" }, { status: 500 });
  const consent: ConsentState = { granted: data.granted, version: data.version, decidedAt: data.decided_at };
  return NextResponse.json({ saved: true, consent });
}
