"use client";

import { Suspense, useEffect, useState } from "react";
import { useRouter, useSearchParams } from "next/navigation";
import { HubHeader, HubShell, Ht } from "@/components/hub/HubKit";
import TestList, { type TestListRow } from "@/components/test/TestList";
import { getAllTests, getPreviousYearTests, getTestInfo, type TestInfo } from "@/lib/esh-questions";
import { getTestSection2, section2Problems } from "@/lib/esh-section2";
import { ESH_MINUTES } from "@/lib/esh-test-access";
import useTestSession from "@/lib/use-test-session";

// Every ЭШ test: the past papers, then the practice tests. `?type=` narrows
// the page to one family ("premium" is the old name of the practice tests, and
// bookmarks still carry it); `?test=2025A` is an old link to one test.
function EshTests() {
  const params = useSearchParams();
  const router = useRouter();
  const sessions = useTestSession();
  const [mounted, setMounted] = useState(false);
  useEffect(() => setMounted(true), []);

  const wanted = getTestInfo(params.get("test") ?? "")?.key.toLowerCase();
  useEffect(() => {
    if (wanted) router.replace(`/practice/esh/test/${wanted}`);
  }, [wanted, router]);

  const type = params.get("type");
  const past = getPreviousYearTests();
  const practice = getAllTests();

  const row = (test: TestInfo): TestListRow => {
    const latest = mounted ? sessions.getLatestSession(test.key) : undefined;
    const open = mounted && !!sessions.getActiveSessionForTest(test.key);
    const href = `/practice/esh/test/${test.key.toLowerCase()}`;
    return {
      key: test.key,
      href: latest && !open ? `${href}/results?session=${latest.id}` : href,
      title: test.label,
      questions: test.data.length + section2Problems(getTestSection2(test.key) ?? []).length,
      minutes: ESH_MINUTES,
      state: open ? "open" : latest ? "done" : "new",
      score: latest?.score ? `${latest.score.accuracy}%` : undefined,
      pdf: { kind: "esh", testKey: test.key },
      pdfLangs: ["mn"],
    };
  };

  const sections = [
    { key: "previous", title: { en: "Past papers", mn: "Өмнөх жилийн тестүүд" }, rows: past.map(row) },
    { key: "practice", title: { en: "Practice tests", mn: "Дадлага тестүүд" }, rows: practice.map(row) },
  ].filter((s) => !type || s.key === (type === "premium" ? "practice" : type));

  return (
    <HubShell>
      <HubHeader
        back="/practice/esh"
        eyebrow={{ en: "ЭШ Math", mn: "ЭШ Математик" }}
        title={{ en: "Tests", mn: "Тестүүд" }}
        statsLine={
          <Ht
            text={{
              en: `${past.length} past papers · ${practice.length} practice tests · ${ESH_MINUTES} minutes each`,
              mn: `Өмнөх жилийн ${past.length} тест · ${practice.length} дадлага тест · тус бүр ${ESH_MINUTES} минут`,
            }}
          />
        }
      />
      <TestList sections={sections} />
    </HubShell>
  );
}

export default function EshTestsPage() {
  // useSearchParams needs a boundary for the static prerender.
  return (
    <Suspense fallback={null}>
      <EshTests />
    </Suspense>
  );
}
