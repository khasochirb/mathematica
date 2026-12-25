// Reads one problem bank from disk, the first time it is asked for.
//
// SERVER-SIDE ONLY. The banks used to be static JSON imports: every build
// compiled and type-checked all of them at once, and it ran out of memory when
// Geometry grew (Dec 2026). Read from disk they cost the build nothing, a page
// loads only the bank it shows, and client code that reaches this module fails
// the build ("Can't resolve 'fs'") instead of shipping the corpus.
//
// The files travel with the server functions through outputFileTracingIncludes
// in next.config.mjs. scripts/bank_json.py writes them.

import { readFileSync } from "fs";
import { join } from "path";
import type { BankTopic, BankVariant } from "@/lib/problem-bank";

const cache = new Map<string, BankTopic>();

/**
 * `slug` must come from a list in code, never straight from a request.
 * Loading strips each variant's `check` array: it is sympy source for the
 * verify gate, never rendered.
 */
export function readBank(dir: "problembank" | "problembank-mn", slug: string): BankTopic {
  const key = `${dir}/${slug}`;
  const hit = cache.get(key);
  if (hit) return hit;
  const topic = JSON.parse(readFileSync(join(process.cwd(), "data", dir, `${slug}.json`), "utf8")) as BankTopic;
  for (const f of topic.forms) for (const v of f.variants as (BankVariant & { check?: unknown })[]) delete v.check;
  cache.set(key, topic);
  return topic;
}
