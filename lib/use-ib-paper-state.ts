"use client";

import { useEffect, useMemo, useState } from "react";
import { runState } from "@/components/test/TestList";
import { ibPaperSourcePrefix, type IbPaperMeta } from "@/lib/ib-test";
import { deriveTestRuns, type TestRun } from "@/lib/test-history";
import usePerformance from "@/lib/use-performance";

/**
 * Where the student stands on each IB paper. `state` is the sitting on this
 * device; `latest` is the last marked one from the synced attempt history,
 * which survives a new device.
 */
export function useIbPaperState() {
  const perf = usePerformance();
  const [mounted, setMounted] = useState(false);
  useEffect(() => setMounted(true), []);
  const runs = useMemo(() => deriveTestRuns(perf.attempts, "ib"), [perf.attempts]);

  return (p: IbPaperMeta): { state: "new" | "open" | "done"; latest: TestRun | null } => {
    if (!mounted) return { state: "new", latest: null };
    const prefix = ibPaperSourcePrefix(p.testId, p.paper);
    return {
      state: runState(`mp-ib-run:${p.testId}:p${p.paper}`),
      latest: (prefix && runs.find((r) => r.testId === prefix)) || null,
    };
  };
}
