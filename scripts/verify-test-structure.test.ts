// Every test has the same structure and the same buttons (owner, 1 Jan 2027),
// because every test page renders components/test/TestKit.tsx. A page that
// draws its own clock, its own Start or its own question list fails here.
import { describe, expect, it } from "vitest";
import { existsSync, readFileSync, readdirSync } from "node:fs";
import { join } from "node:path";

const ROOT = join(__dirname, "..");
const read = (f: string) => readFileSync(join(ROOT, f), "utf8");

const RUNNERS = {
  "ЭШ": "app/practice/esh/test/[testId]/page.tsx",
  SAT: "app/practice/sat/test/[testId]/page.tsx",
  IB: "app/practice/ib/test/[testId]/[paper]/page.tsx",
  "course exam": "components/course/ExamRunner.tsx",
  "unit test": "components/test/UnitTest.tsx",
};
const RESULTS = { ...RUNNERS, "ЭШ": "app/practice/esh/test/[testId]/results/page.tsx" };
const LISTS = {
  "ЭШ": "app/practice/esh/test/page.tsx",
  SAT: "components/sat/SatTestList.tsx",
  IB: "components/ib/IbTestList.tsx",
  "course exam": "components/course/ExamList.tsx",
};
const ALL = Array.from(new Set([...Object.values(RUNNERS), ...Object.values(RESULTS), "components/placement/PlacementRunner.tsx"]));

describe("one structure for every test", () => {
  it.each(Object.entries(RUNNERS))("%s starts and runs on the kit", (_, f) => {
    expect(read(f)).toContain("<TestIntro");
    expect(read(f)).toContain("<TestSitting");
  });
  it.each(Object.entries(RESULTS))("%s results are the kit's", (_, f) => {
    expect(read(f)).toContain("<TestResults");
  });
  it.each(Object.entries(LISTS))("%s list is the shared one", (_, f) => {
    expect(read(f)).toContain("<TestList");
  });
  it("only the kit draws a clock, and no test page brings its own frame", () => {
    for (const f of ALL) {
      expect(read(f), f).not.toMatch(/TestTimer|role="dialog"|fixed inset-0|sticky top/);
    }
  });
  it("test pages have no Start, Next, Finish or Flag of their own", () => {
    for (const f of ALL) {
      expect(read(f), f).not.toMatch(/>\s*\{?(?:t\()?"?(?:Start|Next|Previous|Finish|Flag|Эхлэх|Дараах|Өмнөх|Дуусгах|Тэмдэглэх)"?[,)}\s<]/);
    }
  });
  it("every unit test route goes through UnitTest", () => {
    const routes = (readdirSync(join(ROOT, "app/math"), { recursive: true }) as string[]).filter((f) => /\]\/test\/page\.tsx$/.test(f));
    expect(routes.length).toBeGreaterThan(20);
    for (const f of routes) expect(read(join("app/math", f)), f).toMatch(/<UnitTest|<CourseTestPage/);
    expect(read("components/course/CourseShell.tsx")).toContain("<UnitTest");
  });
  it("the pieces it replaced are gone", () => {
    for (const f of ["components/esh/QuestionNavigator.tsx", "components/esh/Section2Results.tsx", "components/ib/IbPracticeSets.tsx"]) {
      expect(existsSync(join(ROOT, f)), f).toBe(false);
    }
  });
});
