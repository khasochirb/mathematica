"use client";

import { useCallback, useEffect, useMemo, useState } from "react";
import { useParams } from "next/navigation";
import EshFigure from "@/components/esh/EshFigure";
import {
  AnswerBox,
  AnswerLine,
  Options,
  QuestionText,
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
import { hubTopicLabel } from "@/lib/hub-analytics";
import {
  EASY_MODULE2_CAP,
  SatModuleKey,
  SatQuestion,
  getSatTest,
  gradeSatQuestion,
  module2KeyForRaw,
  satAnalyticsTopic,
  scaledScoreEstimate,
} from "@/lib/sat-test";

// The adaptive SAT Math test: Module 1, routing, Module 2 (easy or hard),
// results. Attempts are recorded once, at each module's end, into the shared
// performance pipeline under context "sat"; the topic vocabulary is the
// hub-analytics domain keys, per the tagging contract.

interface RunState {
  phase: "intro" | "m1" | "interlude" | "m2" | "done";
  m1Answers: Record<string, string>;
  m2Answers: Record<string, string>;
  m2Key: SatModuleKey | null;
  moduleStart: number | null;
  index: number;
  flagged: string[];
  /** Time spent in the finished modules. */
  spentMs: number;
}

const FRESH: RunState = {
  phase: "intro",
  m1Answers: {},
  m2Answers: {},
  m2Key: null,
  moduleStart: null,
  index: 0,
  flagged: [],
  spentMs: 0,
};

const HOME = { href: "/practice/sat/test" };
const KIND = "Digital SAT · Math";

export default function SatTestPage() {
  const testId = useParams().testId as string;
  const test = getSatTest(testId);
  const perf = usePerformance();
  const { t } = useT();
  // Per-question accumulator: modules are navigable and recorded in one pass
  // at the end, so a question's time is the sum of its visits.
  const timers = useQuestionTimers();
  const { run, ready, update, reset } = useTestRun<RunState>(`mp-sat-run:${testId}`, FRESH);
  // A saved sitting waits on the intro until the student continues it.
  const [open, setOpen] = useState(false);

  const moduleKey: SatModuleKey | null = run.phase === "m1" ? "module1" : run.phase === "m2" ? run.m2Key : null;
  const questions: SatQuestion[] = useMemo(() => (test && moduleKey ? test[moduleKey] : []), [test, moduleKey]);
  const answersField = run.phase === "m1" ? "m1Answers" : "m2Answers";
  const answers = run[answersField];

  useEffect(() => {
    timers.focus(open ? questions[run.index]?.source ?? null : null);
  }, [open, questions, run.index, timers]);

  const finishModule = useCallback(() => {
    if (!test || !moduleKey) return;
    const qs = test[moduleKey];
    for (const q of qs) {
      const input = answers[q.source];
      perf.recordAttempt({
        questionSource: q.source,
        topic: satAnalyticsTopic(q.domain),
        subtopic: q.skill_tag,
        selectedAnswer: input ?? "",
        correctAnswer: q.format === "mcq" ? q.answer ?? "" : (q.acceptedAnswers ?? [])[0] ?? "",
        isCorrect: gradeSatQuestion(q, input),
        source: "test",
        context: "sat",
        timeSpentSeconds: timers.secondsFor(q.source),
      });
    }
    const spentMs = run.spentMs + elapsed(run.moduleStart, test.meta.minutesPerModule);
    if (run.phase === "m1") {
      const raw = qs.filter((q) => gradeSatQuestion(q, answers[q.source])).length;
      update({ phase: "interlude", m2Key: module2KeyForRaw(raw, test.meta.module2Threshold), moduleStart: null, index: 0, spentMs });
    } else {
      update({ phase: "done", moduleStart: null, index: 0, spentMs });
    }
    setOpen(false);
  }, [test, moduleKey, answers, run.phase, run.spentMs, run.moduleStart, perf, timers, update]);

  if (!ready) return <TestLoading />;
  if (!test) return <TestMissing home={HOME} />;

  const { label, minutesPerModule: minutes } = test.meta;
  const start = () => {
    reset();
    update({ phase: "m1", moduleStart: Date.now(), index: 0 });
    setOpen(true);
  };

  // ── results ────────────────────────────────────────────────────────
  if (run.phase === "done") {
    const m2Key = run.m2Key ?? "module2Easy";
    const taken = [
      ...test.module1.map((q) => ({ q, module: 1, input: run.m1Answers[q.source] })),
      ...test[m2Key].map((q) => ({ q, module: 2, input: run.m2Answers[q.source] })),
    ];
    const raw = taken.filter(({ q, input }) => gradeSatQuestion(q, input)).length;
    const byDomain = new Map<string, { got: number; of: number }>();
    for (const { q, input } of taken) {
      const key = satAnalyticsTopic(q.domain);
      const s = byDomain.get(key) ?? { got: 0, of: 0 };
      byDomain.set(key, { got: s.got + (gradeSatQuestion(q, input) ? 1 : 0), of: s.of + 1 });
    }
    const threshold = test.meta.module2Threshold;
    return (
      <TestResults
        home={HOME}
        title={label}
        kind={KIND}
        score={{
          got: raw,
          of: taken.length,
          scaled: `≈ ${scaledScoreEstimate(raw)} / 800`,
          note:
            m2Key === "module2Easy"
              ? t(
                  `The score out of 800 is an estimate. You had the easier Module 2. With ${threshold} or more correct in Module 1 you get the harder one, which scores above about ${EASY_MODULE2_CAP} need.`,
                  `800 онооны дүн нь ойролцоо тооцоо. Танд хялбар Module 2 таарсан. Module 1-д ${threshold} ба түүнээс олон зөв хариулбал хүнд Module 2 ирнэ. Ойролцоогоор ${EASY_MODULE2_CAP}-аас дээш оноо авахад тэр нь хэрэгтэй.`,
                )
              : t(
                  "The score out of 800 is an estimate. You had the harder Module 2.",
                  "800 онооны дүн нь ойролцоо тооцоо. Танд хүнд Module 2 таарсан.",
                ),
        }}
        durationMs={run.spentMs}
        topics={Array.from(byDomain, ([key, s]) => ({ key, label: hubTopicLabel("sat", key), ...s }))}
        review={taken.map(({ q, module, input }): ReviewItem => ({
          key: q.source,
          label: String((module - 1) * test.module1.length + q.questionNumber),
          topic: `Module ${module} · ${hubTopicLabel("sat", satAnalyticsTopic(q.domain))}`,
          state: !input ? "blank" : gradeSatQuestion(q, input) ? "right" : "wrong",
          flagged: run.flagged.includes(q.source),
          render: () => (
            <>
              <Body q={q} />
              {q.format === "mcq" && q.options ? (
                <Options options={optionList(q)} selected={input ?? null} correct={q.answer ?? ""} />
              ) : (
                <AnswerLine given={input} correct={(q.acceptedAnswers ?? []).join(", ")} />
              )}
              <Solution text={q.solution} />
            </>
          ),
        }))}
        onRetake={() => {
          reset();
          setOpen(false);
        }}
        progressHref="/sat-analytics"
      />
    );
  }

  // ── between the modules ────────────────────────────────────────────
  if (run.phase === "interlude") {
    return (
      <TestIntro
        home={HOME}
        title={`${label} · Module 2`}
        kind={KIND}
        questions={test.module2Easy.length}
        minutes={minutes}
        marks={test.module2Easy.length}
        rules={[
          t("Module 1 is finished and its answers are saved.", "Module 1 дууссан. Хариултууд тань хадгалагдсан."),
          t("The level of Module 2 follows from your answers in Module 1.", "Module 2-ын түвшин Module 1-ийн дүнгээс хамаарч сонгогдсон."),
          t("The clock starts when you press Start.", "Эхлэх товч дармагц цаг явж эхэлнэ."),
        ]}
        onStart={() => {
          update({ phase: "m2", moduleStart: Date.now(), index: 0 });
          setOpen(true);
        }}
      />
    );
  }

  // ── intro ──────────────────────────────────────────────────────────
  if (run.phase === "intro" || !open) {
    return (
      <TestIntro
        home={HOME}
        title={label}
        kind={KIND}
        questions={2 * test.module1.length}
        minutes={2 * minutes}
        marks={2 * test.module1.length}
        rules={[
          t(
            `Two modules of ${test.module1.length} questions, ${minutes} minutes each. When the time is up, the module closes by itself.`,
            `${test.module1.length} бодлоготой хоёр модуль, тус бүр ${minutes} минут. Хугацаа дуусахад модуль өөрөө хаагдана.`,
          ),
          t("Module 2 is easier or harder depending on your answers in Module 1, as in the real test.", "Жинхэнэ шалгалтын адил Module 2-ын түвшин Module 1-ийн дүнгээс хамаарна."),
          t("You can move freely inside a module. After you finish it you cannot go back.", "Модуль дотроо бодлогуудын хооронд чөлөөтэй шилжинэ. Дуусгасны дараа буцах боломжгүй."),
          t("A calculator is allowed on every question.", "Бүх бодлогод тооны машин ашиглаж болно."),
        ]}
        inProgress={run.phase !== "intro"}
        onStart={start}
        onContinue={() => setOpen(true)}
      />
    );
  }

  // ── sitting ────────────────────────────────────────────────────────
  const q = questions[run.index];
  if (!q) return <TestLoading />;
  const input = answers[q.source] ?? "";
  const setAnswer = (value: string) => update((prev) => ({ [answersField]: { ...prev[answersField], [q.source]: value } }) as Partial<RunState>);
  const part = run.phase === "m1" ? "Module 1" : "Module 2";

  return (
    <TestSitting
      title={label}
      part={part}
      clock={run.moduleStart ? { startedAt: run.moduleStart, minutes } : undefined}
      exitHref={HOME.href}
      groups={[
        {
          items: questions.map((x) => ({
            key: x.source,
            label: String(x.questionNumber),
            state: answers[x.source] ? "done" : "empty",
            flagged: run.flagged.includes(x.source),
          })),
        },
      ]}
      index={run.index}
      onIndex={(index) => update({ index })}
      onFlag={() => update((prev) => ({ flagged: toggle(prev.flagged, q.source) }))}
      finish={{
        title: t(`Finish ${part}?`, `${part}-ийг дуусгах уу?`),
        body: run.phase === "m1" ? t("You cannot come back to Module 1 after this.", "Үүний дараа Module 1 рүү буцах боломжгүй.") : undefined,
      }}
      onFinish={finishModule}
    >
      <Body q={q} />
      {q.format === "mcq" && q.options ? (
        <Options options={optionList(q)} selected={input || null} onSelect={(k) => setAnswer(k === input ? "" : k)} />
      ) : (
        <AnswerBox
          value={input}
          onChange={(v) => setAnswer(v.replace(/[^0-9./-]/g, "").slice(0, 6))}
          hint={t("A whole number, a decimal or a fraction such as 7/2. Up to 5 characters, 6 with a minus sign.", "Бүхэл тоо, аравтын бутархай, эсвэл 7/2 хэлбэрийн бутархай бичнэ. Дээд тал нь 5 тэмдэгт, хасах тэмдэгтэй бол 6.")}
        />
      )}
    </TestSitting>
  );
}

function optionList(q: SatQuestion) {
  return Object.entries(q.options ?? {}).map(([key, text]) => ({ key, text }));
}

function Body({ q }: { q: SatQuestion }) {
  return (
    <>
      <QuestionText text={q.body} />
      {q.figure && (
        <div className="mt-4">
          <EshFigure src={q.figure.src} alt_en={q.figure.alt_en} alt_mn={q.figure.alt_en} width={q.figure.width} height={q.figure.height} />
        </div>
      )}
    </>
  );
}
