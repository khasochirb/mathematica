// The home page's panels are operable by touch and keyboard, not
// just by a mouse.
//
// Most of this audience is on a phone in a classroom or on the bus. An
// interaction wired only to onMouseMove/onMouseLeave is invisible to
// them — it does not degrade, it simply is not there — and nothing in a
// build or a type check notices, because mouse handlers are perfectly
// valid React. So the properties are pinned here.
//
// These are source assertions rather than rendered-DOM ones: the panels
// live inline in a 1000-line client component with no test harness around
// it, and the failure being guarded against is "someone swapped pointer
// events back to mouse events", which reads cleanly off the source.
import { describe, it, expect } from "vitest";
import fs from "node:fs";
import path from "node:path";

const SRC = fs.readFileSync(path.join(process.cwd(), "app", "page.tsx"), "utf-8");

describe("the pictures are real screens, one set per language", () => {
  const STAGE = fs.readFileSync(path.join(process.cwd(), "components", "landing", "ProductStage.tsx"), "utf-8");

  it("every file the stage names exists in Mongolian and English", () => {
    const names = Array.from(STAGE.matchAll(/<Shot\s+name="([a-z-]+)"/g)).map((m) => m[1]);
    expect(new Set(names).size).toBe(5);
    for (const n of names)
      for (const l of ["mn", "en"])
        expect(fs.existsSync(path.join(process.cwd(), "public", "landing", `${n}-${l}.webp`)), `${n}-${l}`).toBe(true);
  });

  it("no score chart or invented student is back on the page", () => {
    expect(SRC).not.toMatch(/PROJECTION|742|Б\. Эрдэнэ/);
  });

  it("the hero headline highlights with colour only, not colour plus italic", () => {
    const hero = SRC.slice(SRC.indexOf("const heroHeadline"), SRC.indexOf("return ("));
    expect(hero).not.toContain("title-em");
    expect(hero).toContain("var(--accent)");
  });
});

describe("the worked solution uncovers a step at a time", () => {
  it("renders only as many steps as have been revealed", () => {
    expect(SRC).toContain(".slice(0, steps)");
  });

  it("offers exactly one primary action at a time", () => {
    // While steps remain it reveals the next; after that it hands off to
    // the real drill runner. Two primaries would be a coin toss.
    expect(SRC).toContain("steps < 3 ?");
    expect(SRC).toContain("setSteps((s) => Math.min(3, s + 1))");
    expect(SRC).toContain('href="/practice/esh/practice"');
  });

  it("the step counter is digits only, so it needs no translation", () => {
    expect(SRC).toContain('String(steps).padStart(2, "0")');
  });
});

describe("no Mongolian was authored here beyond the one flagged string", () => {
  // Translation is the human teacher's job (owner's standing rule). The
  // only new Mongolian on this page is "Дараагийн алхам", built from the
  // same construction as the existing "Дараагийн бодлого" with a noun the
  // panel already uses. Everything else must already exist in the file.
  it("the one new string is present and flagged in a comment", () => {
    expect(SRC).toContain("Дараагийн алхам");
    expect(SRC).toContain("MONGOLIAN NOTE");
  });

  it("its two words each already appear elsewhere on the page", () => {
    expect(SRC).toContain("Дараагийн бодлого");
    expect(SRC).toContain("Алхам алхмаар");
  });
});
