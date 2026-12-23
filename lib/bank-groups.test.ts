import { describe, it, expect } from "vitest";
import { BANK_GROUPS } from "./bank-groups";
import { ESH_BANKS } from "./esh-banks";
import { courseLadderManifest } from "./bank-manifest";

describe("the problem bank page's groups", () => {
  it("list every course bank exactly once", () => {
    const listed = BANK_GROUPS.flatMap((g) => g.slugs);
    expect([...listed].sort()).toEqual(courseLadderManifest().map((t) => t.slug).sort());
  });

  it("the ЭШ hub lists only banks that exist", () => {
    const known = new Set(courseLadderManifest().map((t) => t.slug));
    for (const s of ESH_BANKS) expect(known.has(s), s).toBe(true);
  });
});
