export const dynamic = "force-dynamic";

// POST /api/attempt — log one submitted answer to the learning-data log.
//
// The browser reports what the student did; the verdict, skill, exam and
// difficulty come from the content on the server (lib/learning-data.ts).
// Rows land in `attempts` with logged_by = 'server', the only rows the
// research export reads. Until LEARNING_DATA_WRITES is on in production this
// answers 202 { logged: false } and writes nothing.

import { NextRequest, NextResponse } from "next/server";
import { createAdminClient } from "@/lib/supabase";
import { getAuthUser } from "@/lib/server-auth";
import { learningWritesEnabled, parseBankAttempt, recordBankAttempt } from "@/lib/learning-data";

export async function POST(req: NextRequest) {
  const user = await getAuthUser(req);
  if (!user) return NextResponse.json({ error: "Unauthorized" }, { status: 401 });

  let body: unknown;
  try {
    body = await req.json();
  } catch {
    return NextResponse.json({ error: "Bad request" }, { status: 400 });
  }
  const input = parseBankAttempt(body);
  if (!input) return NextResponse.json({ error: "Bad request" }, { status: 400 });

  if (!learningWritesEnabled()) return NextResponse.json({ logged: false }, { status: 202 });

  const result = await recordBankAttempt(createAdminClient(), user.id, input);
  if (!result.logged) return NextResponse.json({ logged: false, error: result.reason }, { status: result.status });
  return NextResponse.json(result);
}
