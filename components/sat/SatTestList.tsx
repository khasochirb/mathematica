"use client";

import { useEffect, useMemo, useState } from "react";
import TestList, { runState } from "@/components/test/TestList";
import { deriveTestRuns } from "@/lib/test-history";
import usePerformance from "@/lib/use-performance";

export interface SatTestListItem {
  testId: string;
  /** The test's id in the attempt history ("SAT-P1"). */
  historyId: string | null;
  number: number;
  questions: number;
  minutes: number;
}

export default function SatTestList({ tests }: { tests: SatTestListItem[] }) {
  const perf = usePerformance();
  const [mounted, setMounted] = useState(false);
  useEffect(() => setMounted(true), []);
  const runs = useMemo(() => deriveTestRuns(perf.attempts, "sat"), [perf.attempts]);

  return (
    <TestList
      sections={[
        {
          key: "tests",
          rows: tests.map((t) => {
            const last = mounted ? runs.find((r) => r.testId === t.historyId) : undefined;
            return {
              key: t.testId,
              href: `/practice/sat/test/${t.testId}`,
              title: { en: `Test ${t.number}`, mn: `Тест ${t.number}` },
              questions: t.questions,
              minutes: t.minutes,
              state: mounted ? runState(`mp-sat-run:${t.testId}`) : "new",
              score: last ? `${last.correct}/${last.total}` : undefined,
              pdf: { kind: "sat", testId: t.testId },
              pdfLangs: ["en"],
            };
          }),
        },
      ]}
    />
  );
}
