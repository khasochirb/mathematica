"use client";

import { useState, useEffect } from "react";
import Link from "next/link";
import { ChevronRight } from "lucide-react";
import useESHProgress from "@/lib/use-esh-progress";
import { getPreviousYearTests, getTestInfo, getAllTestsCombined, type TestInfo } from "@/lib/esh-questions";
import { ESH_BANKS } from "@/lib/esh-banks";
import { useAuth } from "@/lib/auth-context";
import { useLang } from "@/lib/lang-context";
import {
  HubShell,
  HubHeader,
  HubProgressBanner,
  HubActionGrid,
  HubSection,
  HubTestRows,
  Ht,
  type HubActionCardDef,
  type HubTestRow,
} from "@/components/hub/HubKit";

const VARIANT_MN: Record<string, string> = { A: "А", B: "Б", C: "В", D: "Г" };

const PAST = getPreviousYearTests();
const PRACTICE = getAllTestsCombined().filter((t) => t.isPracticeSet);

// "2025A" → 2025 + A, "3B" → 3 + B: one row per year or test, its variants as
// buttons, instead of a card for each of the 34 papers.
function grouped(tests: TestInfo[]): { group: string; tests: TestInfo[] }[] {
  const out: { group: string; tests: TestInfo[] }[] = [];
  for (const t of tests) {
    const group = t.key.slice(0, -1);
    const last = out[out.length - 1];
    if (last?.group === group) last.tests.push(t);
    else out.push({ group, tests: [t] });
  }
  return out;
}

// The ЭШ hub. Same skeleton as SAT and IB — see components/hub/HubKit.tsx.
// The tests are Mongolian by design; the labels follow the language toggle.
export default function ESHHubPage() {
  const [mounted, setMounted] = useState(false);
  const progress = useESHProgress();
  const { isAuthenticated } = useAuth();
  const { lang } = useLang();
  useEffect(() => setMounted(true), []);

  const taken = mounted ? progress.totalTestsTaken : 0;

  // Best score per paper, shown on its button.
  const best: Record<string, number> = {};
  if (mounted) {
    for (const s of progress.completedSessions) {
      best[s.testKey] = Math.max(best[s.testKey] ?? 0, s.score?.accuracy ?? 0);
    }
  }

  const cards: HubActionCardDef[] = [
    {
      href: "/practice/esh/topics",
      title: { en: "ЭШ Math course", mn: "ЭШ математикийн курс" },
      subtitle: {
        en: "5 main topics, 14 subtopics, each with its share of the past papers.",
        mn: "5 үндсэн сэдэв, 14 дэд сэдэв. Сэдэв бүр шалгалтын хэдэн хувийг эзэлдгийг харуулна.",
      },
      role: "course",
    },
    {
      href: "/practice/esh/practice",
      title: { en: "Problem bank", mn: "Бодлогын сан" },
      subtitle: {
        en: `${ESH_BANKS.length} collections by subject and grade, and drills on past ЭШ questions.`,
        mn: `Сэдэв, ангиар ангилсан ${ESH_BANKS.length} цуглуулга, мөн ЭШ-ын бодлогоор хийх дасгал.`,
      },
      role: "drill",
    },
    {
      href: "/practice/esh/practice#pdf",
      title: { en: "Practice PDFs", mn: "Дасгалын PDF" },
      subtitle: {
        en: "Choose topics and download up to six different sheets to print.",
        mn: "Сэдвээ сонгоод, өөр өөр бодлоготой 6 хүртэл PDF татаж хэвлэнэ.",
      },
      role: "worksheets",
    },
  ];

  const rows = (tests: TestInfo[], type: "previous" | "practice"): HubTestRow[] =>
    grouped(tests).map(({ group, tests: variants }) => ({
      key: group,
      title: type === "previous" ? { en: group, mn: `${group} он` } : { en: `Test ${group}`, mn: `Тест ${group}` },
      actions: variants.map((t) => {
        const letter = t.key.slice(-1);
        const score = best[t.key];
        return {
          href: `/practice/esh/test?type=${type}&test=${t.key}`,
          label: { en: letter, mn: VARIANT_MN[letter] ?? letter },
          aria: t.label,
          done: score !== undefined,
          score: score !== undefined ? `${score}%` : undefined,
        };
      }),
    }));

  // Signed-out visitors reach the report through sign-in.
  const report = isAuthenticated ? "/analytics" : `/sign-in?next=${encodeURIComponent("/analytics")}`;
  const signInNote = mounted && !isAuthenticated;

  return (
    <HubShell>
      <HubHeader
        eyebrow={{ en: "University entrance exam", mn: "Элсэлтийн ерөнхий шалгалт" }}
        title={{ en: "ЭШ Math", mn: "ЭШ Математик" }}
        statsLine={
          <Ht
            text={{
              en: `${PAST.length} past papers · ${PRACTICE.length} practice tests · 5 main topics`,
              mn: `Өмнөх жилийн ${PAST.length} тест · ${PRACTICE.length} дадлага тест · 5 үндсэн сэдэв`,
            }}
          />
        }
      />

      <HubProgressBanner
        href={report}
        eyebrow="Progress"
        title={{ en: "Your ЭШ performance", mn: "Таны ЭШ-ын гүйцэтгэл" }}
        subtitle={
          taken > 0
            ? {
                en: `${progress.averageAccuracy}% average over ${taken} ${taken === 1 ? "test" : "tests"}`,
                mn: `${taken} тест бодсон · дундаж ${progress.averageAccuracy}%. ${progress.practiceRecommendation}`,
              }
            : {
                en: "Your score and weakest topics, once you've taken a test",
                mn: "Нэг тест бодсоны дараа таны оноо, сул сэдвүүд энд гарна.",
              }
        }
        cta="See the full report"
      />

      <HubActionGrid cards={cards} />

      <HubSection
        id="past-papers"
        title={{ en: "Past papers", mn: "Өмнөх жилийн тестүүд" }}
        note={{
          en: "The real exams, 100 minutes each, with a worked solution for every question. Choose a year and a variant.",
          mn: "Жинхэнэ шалгалтын тестүүд. Тест бүр 100 минут, бодлого бүр бодолттой. Он, хувилбараа сонгоно уу.",
        }}
        link={{ href: "/practice/esh/test", label: { en: "Printable tests", mn: "Хэвлэх хувилбар" } }}
      >
        <HubTestRows rows={rows(PAST, "previous")} />
      </HubSection>

      <HubSection
        id="practice-tests"
        title={{ en: "Practice tests", mn: "Дадлага тестүүд" }}
        note={
          signInNote
            ? {
                en: "Written in the exam's format, 100 minutes each. Free with an account.",
                mn: "ЭШ-ын хэлбэрээр бэлдсэн, тус бүр 100 минутын тестүүд. Бүртгүүлсэн хүн бүрт үнэгүй.",
              }
            : {
                en: "Written in the exam's format, 100 minutes each.",
                mn: "ЭШ-ын хэлбэрээр бэлдсэн, тус бүр 100 минутын тестүүд.",
              }
        }
      >
        <HubTestRows rows={rows(PRACTICE, "practice")} />
      </HubSection>

      {mounted && progress.completedSessions.length > 0 && (
        <HubSection title={{ en: "Your recent tests", mn: "Сүүлд бодсон тестүүд" }}>
          <div className="card-edit overflow-hidden">
            {progress.completedSessions.slice(0, 5).map((s, i) => (
              <Link
                key={s.id}
                href={`/practice/esh/test/${s.testKey.toLowerCase()}/results?session=${s.id}`}
                className="flex items-center gap-4 px-5 py-3 transition-colors hover:opacity-90"
                style={{ borderTop: i === 0 ? "none" : "1px solid var(--line)" }}
              >
                <div className="flex-1 min-w-0">
                  <div className="text-[15px]" style={{ color: "var(--fg)", fontWeight: 500 }}>
                    {getTestInfo(s.testKey)?.label ?? s.testKey}
                  </div>
                  {s.completedAt && (
                    <div className="tabular text-[12.5px] mt-0.5" style={{ color: "var(--fg-3)" }}>
                      {new Date(s.completedAt).toLocaleDateString(lang === "mn" ? "mn-MN" : "en-GB")}
                    </div>
                  )}
                </div>
                <span className="tabular" style={{ fontSize: 16, color: "var(--fg)" }}>
                  {s.score?.accuracy || 0}%
                </span>
                <ChevronRight className="w-4 h-4" style={{ color: "var(--fg-3)" }} />
              </Link>
            ))}
          </div>
        </HubSection>
      )}
    </HubShell>
  );
}
