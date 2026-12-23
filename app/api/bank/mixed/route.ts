import { NextRequest, NextResponse } from "next/server";
import { getAuthUser } from "@/lib/server-auth";
import { getBankMirrorMn, getBankTopic } from "@/lib/bank-data";
import { MIXED_COUNTS, mixedSet } from "@/lib/bank-payload";
import { practiceTopic } from "@/lib/bank-practice";

// GET /api/bank/mixed?topic=10&units=a,b&count=40&seed=123
//
// One mixed practice set for /math/problem-bank/[topic]/mixed. The page used
// to carry the whole course in both languages (up to 6 MB) and pick in the
// browser. Same gate as the page: any signed-in account.

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

export async function GET(req: NextRequest) {
  // Fail closed: if the session cannot be checked, the answer is "no".
  const user = await getAuthUser(req).catch(() => null);
  if (!user) return NextResponse.json({ error: "Sign in to practise." }, { status: 401 });

  const q = req.nextUrl.searchParams;
  const topic = practiceTopic(getBankTopic(q.get("topic") ?? ""));
  if (!topic) return NextResponse.json({ error: "Not found." }, { status: 404 });
  const asked = (q.get("units") ?? "").split(",");
  const units = topic.units.map((u) => u.id).filter((id) => asked.includes(id));
  const count = Number(q.get("count"));
  const seed = Number(q.get("seed"));
  if (!units.length || !MIXED_COUNTS.includes(count) || !Number.isInteger(seed) || seed < 0 || seed >= 2 ** 32) {
    return NextResponse.json({ error: "Bad request." }, { status: 400 });
  }
  const set = mixedSet(topic, practiceTopic(getBankMirrorMn(topic.slug)), units, count, seed);
  if (!set) return NextResponse.json({ error: "Not enough problems." }, { status: 422 });
  return NextResponse.json(set, { headers: { "Cache-Control": "no-store" } });
}
