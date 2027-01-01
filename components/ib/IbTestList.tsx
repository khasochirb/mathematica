"use client";

import TestList from "@/components/test/TestList";
import { getIbPaper, listIbPracticeSets } from "@/lib/ib-test";
import { runMarks } from "@/lib/test-history";
import { useIbPaperState } from "@/lib/use-ib-paper-state";

export default function IbTestList() {
  const stateOf = useIbPaperState();
  const sets = listIbPracticeSets();
  return (
    <TestList
      sections={(["sl", "hl"] as const).map((level) => ({
        key: level,
        title: `AA ${level.toUpperCase()}`,
        rows: sets
          .filter((s) => s.level === level)
          .flatMap((s, i) =>
            s.papers.map((p) => {
              const { state, latest } = stateOf(p);
              const marks = latest && runMarks(latest);
              return {
                key: `${p.testId}-${p.paper}`,
                href: `/practice/ib/test/${p.testId}/${p.paper}`,
                title: { en: `Set ${i + 1}, Paper ${p.paper}`, mn: `Багц ${i + 1}, Paper ${p.paper}` },
                questions: getIbPaper(p.testId, p.paper)?.questions.length ?? 0,
                minutes: p.timeMinutes,
                extra: p.calculator ? { en: "Calculator", mn: "Тооны машинтай" } : { en: "No calculator", mn: "Тооны машингүй" },
                state,
                score: marks ? `${marks.earned}/${marks.total}` : undefined,
                pdf: { kind: "ib" as const, testId: p.testId, paper: p.paper as 1 | 2 | 3 },
                pdfLangs: ["en" as const],
              };
            }),
          ),
      }))}
    />
  );
}
