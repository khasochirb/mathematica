"use client";

import { HubTestRows } from "@/components/hub/HubKit";
import { useIbPaperState } from "@/lib/use-ib-paper-state";
import { listIbPracticeSets } from "@/lib/ib-test";
import { runMarks } from "@/lib/test-history";

// The hub's list of practice exams: a row per set, a button per paper, ticked
// (with the last mark) once sat. The Tests tab keeps the detailed cards.
export default function IbHubTests({ level }: { level: "sl" | "hl" }) {
  const paperState = useIbPaperState();
  const sets = listIbPracticeSets().filter((s) => s.level === level);
  return (
    <HubTestRows
      rows={sets.map((set, i) => ({
        key: set.testId,
        title: { en: `Set ${i + 1}`, mn: `Багц ${i + 1}` },
        actions: set.papers.map((p) => {
          const { state, latest } = paperState(p);
          const marks = latest ? runMarks(latest) : null;
          return {
            href: `/practice/ib/test/${p.testId}/${p.paper}`,
            label: `Paper ${p.paper}`,
            aria: `${set.label}, Paper ${p.paper}`,
            done: state === "done" || !!latest,
            score: marks ? `${marks.earned}/${marks.total}` : undefined,
          };
        }),
      }))}
    />
  );
}
