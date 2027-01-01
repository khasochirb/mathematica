"use client";

import { useEffect, useState } from "react";
import { usePathname } from "next/navigation";
import GeoDiagram from "@/components/genmath/interactive/GeoDiagram";
import RatioFigure from "@/components/genmath/interactive/RatioFigure";
import ContentGate from "@/components/genmath/ContentGate";
import {
  AnswerBox,
  QuestionText,
  SelfMark,
  Solution,
  TestIntro,
  TestLoading,
  TestMissing,
  TestResults,
  TestSitting,
  useT,
  type ReviewItem,
} from "@/components/test/TestKit";
import usePerformance from "@/lib/use-performance";
import { useQuestionTimers } from "@/lib/use-question-timer";
import useTestRun, { elapsed, toggle } from "@/lib/use-test-run";
import { contextFromPathname } from "@/lib/perf-context";
import type { LessonProblem } from "@/lib/lesson-types";

// The test at the end of a unit, for every course on the site. Students write
// their answers, then mark them against the solutions, then see the results:
// the same three steps as an IB paper. The marks are self-reported, so they
// go into the course's own context and never touch the exam statistics.

interface RunState {
  phase: "intro" | "work" | "mark" | "done";
  answers: Record<string, string>;
  marks: Record<string, number>;
  flagged: string[];
  index: number;
  startedAt: number | null;
  spentMs: number;
}

const FRESH: RunState = { phase: "intro", answers: {}, marks: {}, flagged: [], index: 0, startedAt: null, spentMs: 0 };
const BACK = { en: "Back to the unit", mn: "Бүлэг рүү буцах" };

interface UnitTestProps {
  /** The unit's own page. */
  home: string;
  /** The course, as the line under the title: "Grade 8". */
  course: { en: string; mn: string };
  courseKey: string;
  slug: string;
  /** Undefined when there is no such unit. */
  title: string | undefined;
  problems: LessonProblem[] | undefined;
}

export default function UnitTest(props: UnitTestProps) {
  return (
    <ContentGate courseKey={props.courseKey} topicSlug={props.slug} backHref={props.home} backLabel="Back to unit">
      <Inner {...props} />
    </ContentGate>
  );
}

function Inner({ home, course, title, problems }: UnitTestProps) {
  const pathname = usePathname() ?? "";
  const perf = usePerformance();
  const timers = useQuestionTimers();
  const { t } = useT();
  const { run, ready, update, reset } = useTestRun<RunState>(`mp-unit-run:${pathname}`, FRESH);
  const [open, setOpen] = useState(false);
  const back = { href: home, label: BACK };
  const at = problems ? Math.min(run.index, problems.length - 1) : 0;
  const current = problems?.[at]?.id ?? null;

  useEffect(() => {
    timers.focus(open && run.phase === "work" ? current : null);
  }, [open, run.phase, current, timers]);

  if (!title || !problems?.length) return <TestMissing home={back} />;
  if (!ready) return <TestLoading />;

  const kind = `${t(course.en, course.mn)} · ${t("Unit test", "Бүлгийн тест")}`;

  const finishMarking = () => {
    const context = contextFromPathname(pathname);
    const unit = pathname.split("/").filter(Boolean)[2] ?? "";
    for (const p of context ? problems : []) {
      const mark = run.marks[p.id];
      if (mark === undefined) continue;
      perf.recordAttempt({
        questionSource: `bank:${unit}/${p.id}`,
        topic: unit,
        subtopic: "test",
        selectedAnswer: mark ? "self:correct" : "self:incorrect",
        correctAnswer: "self",
        isCorrect: mark === 1,
        source: "test",
        context: context!,
        timeSpentSeconds: timers.secondsFor(p.id),
      });
    }
    update({ phase: "done", index: 0 });
    setOpen(false);
  };

  if (run.phase === "done") {
    const right = problems.filter((p) => run.marks[p.id] === 1).length;
    return (
      <TestResults
        home={back}
        title={title}
        kind={kind}
        score={{ got: right, of: problems.length, note: t("You marked this test yourself.", "Энэ тестийг та өөрөө шалгасан.") }}
        durationMs={run.spentMs}
        topics={[]}
        review={problems.map((p, i): ReviewItem => ({
          key: p.id,
          label: String(i + 1),
          topic: run.answers[p.id] ? `${t("Your answer", "Таны хариулт")}: ${run.answers[p.id]}` : t("No written answer", "Хариу бичээгүй"),
          state: run.marks[p.id] === 1 ? "right" : run.marks[p.id] === 0 ? "wrong" : "blank",
          flagged: run.flagged.includes(p.id),
          render: () => (
            <>
              <Body p={p} />
              <Solution text={p.solution} />
            </>
          ),
        }))}
        onRetake={() => {
          reset();
          setOpen(false);
        }}
        progressHref="/dashboard"
      />
    );
  }

  if (run.phase === "intro" || !open) {
    return (
      <TestIntro
        home={back}
        title={title}
        kind={kind}
        questions={problems.length}
        minutes={null}
        marks={problems.length}
        rules={[
          t("Solve each problem on paper and write your answer.", "Бодлого бүрийг цаасан дээр бодоод хариугаа бичнэ."),
          t("You can move freely between the questions.", "Бодлогуудын хооронд чөлөөтэй шилжиж болно."),
          t("When you finish, you see the solutions and mark your own answers.", "Дуусгасны дараа бодолтыг хараад хариугаа өөрөө шалгана."),
        ]}
        inProgress={run.phase !== "intro"}
        onStart={() => {
          reset();
          update({ phase: "work", startedAt: Date.now() });
          setOpen(true);
        }}
        onContinue={() => setOpen(true)}
      />
    );
  }

  const p = problems[at];
  const marking = run.phase === "mark";
  return (
    <TestSitting
      title={title}
      part={marking ? t("Marking", "Шалгах") : undefined}
      clock={!marking && run.startedAt ? { startedAt: run.startedAt, minutes: null } : undefined}
      exitHref={home}
      groups={[
        {
          items: problems.map((x, i) => ({
            key: x.id,
            label: String(i + 1),
            state: (marking ? run.marks[x.id] !== undefined : !!run.answers[x.id]) ? "done" : "empty",
            flagged: run.flagged.includes(x.id),
          })),
        },
      ]}
      index={at}
      onIndex={(index) => update({ index })}
      onFlag={() => update((prev) => ({ flagged: toggle(prev.flagged, p.id) }))}
      finish={
        marking
          ? { title: t("Finish marking?", "Шалгаж дууссан уу?") }
          : { title: t("Finish the test?", "Тестээ дуусгах уу?"), body: t("Next you mark your answers with the solutions.", "Дараа нь бодолттой тулгаж хариугаа шалгана.") }
      }
      onFinish={() => (marking ? finishMarking() : update({ phase: "mark", index: 0, startedAt: null, spentMs: elapsed(run.startedAt, null) }))}
    >
      <Body p={p} />
      {marking ? (
        <>
          <p className="mt-4 text-[14.5px]" style={{ color: "var(--fg-2)" }}>
            {t("Your answer", "Таны хариулт")}: <b style={{ color: "var(--fg)", fontWeight: 600 }}>{run.answers[p.id] || t("none", "байхгүй")}</b>
          </p>
          <Solution text={p.solution} />
          <SelfMark max={1} value={run.marks[p.id]} onAward={(m) => update((prev) => ({ marks: { ...prev.marks, [p.id]: m } }))} />
        </>
      ) : (
        <AnswerBox value={run.answers[p.id] ?? ""} onChange={(v) => update((prev) => ({ answers: { ...prev.answers, [p.id]: v } }))} />
      )}
    </TestSitting>
  );
}

function Body({ p }: { p: LessonProblem }) {
  return (
    <>
      <QuestionText text={p.statement} />
      {p.geoFigure && (
        <div className="mt-4">
          <GeoDiagram spec={p.geoFigure} />
        </div>
      )}
      {p.courseFigure && (
        <div className="mt-4 flex justify-center">
          <RatioFigure figure={p.courseFigure} />
        </div>
      )}
    </>
  );
}
