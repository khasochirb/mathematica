import { describe, it, expect } from "vitest";
import fs from "node:fs";
import path from "node:path";

// STANDING OWNER REQUIREMENT, direction corrected 2026-08-01: the ЭШ hub's
// ORIGINAL design is the reference, and SAT and IB are built to match IT —
// wide shell, bordered stats header, accent progress banner, icon action
// cards (components/hub/HubKit.tsx). An earlier pass flattened ЭШ into a
// simpler row-link style instead; the owner rejected that. This test keeps
// all three hubs on the kit and keeps the reference direction honest.

const ROOT = path.resolve(__dirname, "..");

const HUBS = [
  { name: "ЭШ", file: "app/practice/esh/page.tsx" },
  { name: "SAT", file: "app/practice/sat/page.tsx" },
  { name: "IB", file: "app/practice/ib/page.tsx" },
];

describe("hub landing pages share the ЭШ design idiom", () => {
  for (const hub of HUBS) {
    const src = fs.readFileSync(path.join(ROOT, hub.file), "utf8");

    it(`${hub.name} hub builds on HubKit`, () => {
      expect(src).toMatch(/from\s+["']@\/components\/hub\/HubKit["']/);
      for (const piece of ["<HubShell>", "<HubHeader", "<HubProgressBanner", "<HubActionGrid"]) {
        expect(src, `${hub.name}: missing ${piece}`).toContain(piece);
      }
    });

    it(`${hub.name} hub does not hand-roll the shell`, () => {
      // Drift signature: a page-local width container instead of HubShell.
      expect(src, `${hub.name}: page-local max-w container`).not.toMatch(
        /className="[^"]*max-w-(3xl|5xl)[^"]*mx-auto/,
      );
    });
  }

  it("the kit itself keeps the ЭШ dimensions (wide shell, card grid)", () => {
    const kit = fs.readFileSync(path.join(ROOT, "components/hub/HubKit.tsx"), "utf8");
    expect(kit, "HubShell must stay max-w-5xl (the ЭШ width)").toContain("max-w-5xl");
    expect(kit, "three doors sit in one row").toContain("md:grid-cols-3");
  });

  it("every hub has the same three doors: course, problem bank, practice PDFs", () => {
    const need: Record<string, string[]> = {
      "app/practice/esh/page.tsx": ["/practice/esh/topics", "/practice/esh/practice", "/practice/esh/practice#pdf"],
      "app/practice/sat/page.tsx": ["/practice/sat/learn", "/practice/sat/bank", "/practice/sat/bank#pdf"],
      "app/practice/ib/page.tsx": ["/practice/ib/learn", "/practice/ib/bank", "/practice/ib/bank#pdf"],
    };
    for (const [file, hrefs] of Object.entries(need)) {
      const src = fs.readFileSync(path.join(ROOT, file), "utf8");
      for (const href of hrefs) {
        expect(src, `${file} lost its ${href} door`).toContain(`href: "${href}"`);
      }
      expect(src.match(/role: "(course|drill|worksheets)"/g), file).toEqual([
        'role: "course"',
        'role: "drill"',
        'role: "worksheets"',
      ]);
    }
    // IB's three courses sit one step behind its course door.
    const learn = fs.readFileSync(path.join(ROOT, "app/practice/ib/learn/page.tsx"), "utf8");
    for (const href of ["/math/ib-sl", "/math/ib-hl", "/math/ib-ai-sl"]) expect(learn).toContain(href);
  });

  it("no hub repeats its tests as a button, sells unbuilt features, or leaves for the general courses", () => {
    // Owner, 23 Dec 2026: "why do we have sat tests button but the tests are
    // down there anyways?", "remove the coming soon thingy", "it leads to the
    // general math section. why would it be on the sat section".
    for (const hub of HUBS) {
      const src = fs.readFileSync(path.join(ROOT, hub.file), "utf8");
      expect(src, `${hub.name}: a tests card above the test list`).not.toMatch(/role: "(tests|past-papers)"/);
      expect(src, `${hub.name}: coming-soon block`).not.toMatch(/COMING_SOON|ComingSoon|Удахгүй/);
      expect(src, `${hub.name}: general-maths card`).not.toMatch(/href: "\/math"/);
      expect(src, `${hub.name}: test list`).toMatch(/<HubTestRows|<IbHubTests/);
    }
    const learn = fs.readFileSync(path.join(ROOT, "app/practice/ib/learn/page.tsx"), "utf8");
    expect(learn).not.toMatch(/href: "\/math"/);
  });

  it("no course lesson surface mounts the AI tutor", () => {
    // Owner decision 2026-08-01: the AI explains missed EXAM problems (the
    // ЭШ RefinementLoop) and routes to practice — it does not chat inside
    // course lessons. LessonPlayer must stay tutor-free.
    const player = fs.readFileSync(
      path.join(ROOT, "components/genmath/interactive/LessonPlayer.tsx"),
      "utf8",
    );
    expect(player).not.toMatch(/from\s+["']@\/components\/tutor\/TutorPanel["']/);
    // ...and the post-exam surface KEEPS it.
    const loop = fs.readFileSync(path.join(ROOT, "components/esh/RefinementLoop.tsx"), "utf8");
    expect(loop).toMatch(/from\s+["']@\/components\/tutor\/TutorPanel["']/);
  });
});
