"use client";

import { Suspense, useEffect, useMemo, useState } from "react";
import { useParams, useRouter, useSearchParams } from "next/navigation";
import Link from "next/link";
import EshFigure from "@/components/esh/EshFigure";
import Section2Problem from "@/components/esh/Section2Problem";
import SimilarQuestionsPanel from "@/components/esh/SimilarQuestionsPanel";
import {
  Options,
  QuestionText,
  ResultNote,
  Solution,
  TestLoading,
  TestResults,
  useT,
  type ReviewItem,
} from "@/components/test/TestKit";
import useTestSession from "@/lib/use-test-session";
import { TOPIC_LABELS, canonicalizeTopic, getTestInfo, getTestQuestions } from "@/lib/esh-questions";
import { getTestSection2, gradeSection2, gradeSection2Subproblem, section2FlagNumber, section2Problems } from "@/lib/esh-section2";
import { ESH_MINUTES, eshTestListHref } from "@/lib/esh-test-access";
import { getStudyTarget } from "@/lib/exam-study-map";
import { getSkillStudyTarget, skillLabel } from "@/lib/skill-study-map";
import { pickAutoTriggerSkill } from "@/lib/refinement-loop";
import useRefinementLoop from "@/lib/use-refinement-loop";
import { useAuth } from "@/lib/auth-context";

function Results() {
  const testKey = (useParams().testId as string).toUpperCase();
  const sessionId = useSearchParams().get("session") || "";
  const router = useRouter();
  const { t, mn } = useT();
  const sessions = useTestSession();
  const { user } = useAuth();
  const loop = useRefinementLoop();
  const [mounted, setMounted] = useState(false);
  useEffect(() => setMounted(true), []);

  const info = getTestInfo(testKey);
  const home = { href: eshTestListHref(info) };
  const questions = useMemo(() => getTestQuestions(testKey), [testKey]);
  const section2 = useMemo(() => getTestSection2(testKey) ?? [], [testKey]);
  const session = mounted ? sessions.getSession(sessionId) : undefined;
  const ready = session?.status === "completed";

  useEffect(() => {
    if (mounted && !ready) router.replace(home.href);
  }, [mounted, ready, router, home.href]);

  // The one Section 1 skill most worth practising now.
  const next = useMemo(
    () =>
      session
        ? pickAutoTriggerSkill(
            questions.map((q) => ({ source: q.source, skillTag: q.skill_tag ?? null, correct: session.answers[q.questionNumber] === q.answer })),
          )
        : null,
    [session, questions],
  );

  if (!mounted || !ready || !session) return <TestLoading />;

  const topicName = (topic: string) => TOPIC_LABELS[canonicalizeTopic(topic)] || topic;
  const tally = <K extends string>(key: (q: (typeof questions)[number]) => K | null | undefined) => {
    const m = new Map<K, { got: number; of: number }>();
    for (const q of questions) {
      const k = key(q);
      if (!k) continue;
      const s = m.get(k) ?? { got: 0, of: 0 };
      m.set(k, { got: s.got + (session.answers[q.questionNumber] === q.answer ? 1 : 0), of: s.of + 1 });
    }
    return Array.from(m, ([k, s]) => ({ k, ...s }));
  };

  // 2 points for each of the 36 questions, and 28 for Section 2: 100.
  const s1 = 2 * questions.filter((q) => session.answers[q.questionNumber] === q.answer).length;
  const s1Max = 2 * questions.length;
  const s2Answers = session.section2Answers ?? {};
  const s2 = gradeSection2(section2, s2Answers);

  const review: ReviewItem[] = [
    ...questions.map((q): ReviewItem => {
      const answer = session.answers[q.questionNumber] || null;
      const state = !answer ? "blank" : answer === q.answer ? "right" : "wrong";
      return {
        key: q.source,
        label: String(q.questionNumber),
        topic: topicName(q.topic) + (q.subtopic ? ` · ${q.subtopic}` : ""),
        state,
        flagged: session.flagged.includes(q.questionNumber),
        render: () => (
          <>
            {q.figure && <EshFigure {...q.figure} />}
            <QuestionText text={q.body} />
            <Options options={Object.entries(q.options ?? {}).map(([key, text]) => ({ key, text }))} selected={answer} correct={q.answer} />
            {q.solution && <Solution text={q.solution} />}
            {state === "wrong" && <SimilarQuestionsPanel question={q} />}
          </>
        ),
      };
    }),
    ...section2Problems(section2).map(({ id, items }, i): ReviewItem => {
      const grades = items.map((item) => gradeSection2Subproblem(item, s2Answers[item.source] ?? {}));
      const got = grades.reduce((s, g) => s + g.pointsEarned, 0);
      const of = grades.reduce((s, g) => s + g.pointsMax, 0);
      const touched = items.some((item) => Object.values(s2Answers[item.source] ?? {}).some(Boolean));
      return {
        key: id,
        label: id,
        topic: topicName(items[0].topic ?? ""),
        state: !touched ? "blank" : got === of ? "right" : got > 0 ? "part" : "wrong",
        flagged: session.flagged.includes(section2FlagNumber(i)),
        marks: `${got}/${of}`,
        render: () => <Section2Problem items={items} section2Answers={s2Answers} review />,
      };
    }),
  ];

  const weakTopics = tally((q) => q.topic)
    .filter((s) => s.got / s.of < 0.5)
    .sort((a, b) => a.got / a.of - b.got / b.of)
    .slice(0, 3);
  // A skill needs two questions on this test before it is called weak.
  const weakSkills = tally((q) => q.skill_tag)
    .filter((s) => s.of >= 2 && s.got / s.of < 0.6)
    .sort((a, b) => a.got / a.of - b.got / b.of)
    .slice(0, 4);
  const study = [
    ...weakTopics.map((s) => ({ ...s, label: topicName(s.k), target: getStudyTarget(s.k), links: 2 })),
    ...weakSkills.map((s) => ({ ...s, label: skillLabel(s.k), target: getSkillStudyTarget(s.k), links: 1 })),
  ]
    // A topic and one of its skills can share a name; name it once.
    .filter((s, i, all) => s.target && all.findIndex((o) => o.label === s.label) === i)
    .slice(0, 5);

  const nextQuestion = next && questions.find((q) => q.source === next.triggerQuestion);

  return (
    <TestResults
      home={home}
      title={info?.label ?? testKey}
      kind={t("ЭШ · Mathematics", "ЭШ · Математик")}
      score={{
        got: s1 + s2.totalEarned,
        of: s1Max + s2.totalMax,
        note: section2.length
          ? t(
              `Section 1: ${s1} of ${s1Max}. Section 2: ${s2.totalEarned} of ${s2.totalMax}. Here every correct digit in Section 2 earns part of the points; the real exam may be stricter.`,
              `1-р хэсэг: ${s1}/${s1Max}. 2-р хэсэг: ${s2.totalEarned}/${s2.totalMax}. Энд 2-р хэсгийн зөв цифр бүрд оноо хувааж өгсөн. Жинхэнэ шалгалтад арай чанга үнэлж болно.`,
            )
          : undefined,
      }}
      durationMs={session.completedAt ? Math.min(session.completedAt - session.startedAt, ESH_MINUTES * 60 * 1000) : null}
      topics={tally((q) => q.topic).map((s) => ({ key: s.k, label: topicName(s.k), got: s.got, of: s.of }))}
      review={review}
      onRetake={() => router.push(`/practice/esh/test/${testKey.toLowerCase()}`)}
      progressHref={user ? "/analytics" : `/sign-in?next=${encodeURIComponent("/analytics")}`}
    >
      {(study.length > 0 || (user && next)) && (
        <ResultNote title={t("Study this next", "Одоо үүнийг давтаарай")}>
          <ul className="space-y-3">
            {study.map((s) => (
              <li key={s.k}>
                <span className="flex items-baseline justify-between gap-4">
                  <span style={{ color: "var(--fg)", fontWeight: 500 }}>{s.label}</span>
                  <span className="tabular text-[13.5px]" style={{ color: "var(--fg-2)" }}>
                    {s.got}/{s.of}
                  </span>
                </span>
                <span className="flex flex-wrap gap-x-4 gap-y-0.5 text-[14px]">
                  {[s.target!.primary, ...s.target!.links.slice(0, s.links)].map((l) => (
                    <Link key={l.href} href={l.href} className="hover:underline" style={{ color: "var(--accent)" }}>
                      {l.label}
                    </Link>
                  ))}
                </span>
              </li>
            ))}
          </ul>
          {user && next && nextQuestion && (
            <button
              type="button"
              className="mt-4 text-left hover:underline"
              style={{ color: "var(--accent)", fontWeight: 500 }}
              onClick={() => {
                loop.start({
                  triggeredSource: "test_submit",
                  triggeredQuestion: next.triggerQuestion,
                  skillTag: next.skillTag,
                  topic: nextQuestion.topic,
                });
                router.push("/practice/esh/loop");
              }}
            >
              {mn
                ? `${nextQuestion.subtopic || topicName(nextQuestion.topic)}: алхам алхмаар давтах`
                : `${nextQuestion.subtopic || topicName(nextQuestion.topic)}: practise step by step`}
            </button>
          )}
        </ResultNote>
      )}
    </TestResults>
  );
}

export default function EshResultsPage() {
  return (
    <Suspense fallback={null}>
      <Results />
    </Suspense>
  );
}
