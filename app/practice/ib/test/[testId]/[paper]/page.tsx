"use client";

import { useCallback, useMemo, useState } from "react";
import { useParams } from "next/navigation";
import MathText from "@/components/esh/MathText";
import EshFigure from "@/components/esh/EshFigure";
import {
  AnswerBox,
  PartText,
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
  type TestNavItem,
} from "@/components/test/TestKit";
import usePerformance from "@/lib/use-performance";
import useTestRun, { elapsed, toggle } from "@/lib/use-test-run";
import {
  IB_TOPIC_LABELS,
  IbPart,
  IbQuestion,
  clampEarned,
  getIbPaper,
  ibAnalyticsTopic,
  ibGradeEstimate,
  ibPartKey,
  tallyByTopic,
  tallyPaper,
} from "@/lib/ib-test";

// An IB paper: worked against the clock, then marked by the student part by
// part with the real markscheme (M/A/R marks), then results with an indicative
// grade. Attempts are recorded once, when marking is finished, under context
// "ib"; topic is the component key (aa-paper-1 / aa-paper-2) per the
// hub-analytics tagging contract.

interface RunState {
  phase: "intro" | "work" | "mark" | "done";
  index: number;
  answers: Record<string, string>; // partKey -> the student's written answer
  earned: Record<string, number>; // partKey -> marks they gave themselves
  workStart: number | null;
  recorded: boolean;
  flagged: string[];
  spentMs: number;
}

const FRESH: RunState = {
  phase: "intro",
  index: 0,
  answers: {},
  earned: {},
  workStart: null,
  recorded: false,
  flagged: [],
  spentMs: 0,
};

const HOME = { href: "/practice/ib/test" };

export default function IbPaperPage() {
  const params = useParams();
  const testId = params.testId as string;
  const paperNum = parseInt(params.paper as string, 10);
  const paper = getIbPaper(testId, paperNum);
  const perf = usePerformance();
  const { t } = useT();
  const { run, ready, update, reset } = useTestRun<RunState>(`mp-ib-run:${testId}:p${paperNum}`, FRESH);
  const [open, setOpen] = useState(false);

  const finishMarking = useCallback(() => {
    if (!paper) return;
    if (!run.recorded) {
      for (const q of paper.questions) {
        for (const p of q.parts) {
          const key = ibPartKey(q, p);
          const got = clampEarned(run.earned[key] ?? 0, p.marks);
          perf.recordAttempt({
            questionSource: key,
            topic: ibAnalyticsTopic(paper.meta),
            subtopic: q.topic,
            selectedAnswer: `${got}/${p.marks}`,
            correctAnswer: `${p.marks}/${p.marks}`,
            isCorrect: got === p.marks,
            source: "test",
            context: "ib",
          });
        }
      }
    }
    update({ phase: "done", index: 0, recorded: true });
  }, [paper, perf, run.earned, run.recorded, update]);

  const questions: IbQuestion[] = useMemo(() => paper?.questions ?? [], [paper]);

  if (!ready) return <TestLoading />;
  if (!paper) return <TestMissing home={HOME} />;

  const meta = paper.meta;
  const kind = `IB Mathematics AA ${meta.level.toUpperCase()} · Paper ${meta.paper}`;
  const sections = (["A", "B"] as const).map((s) => questions.filter((q) => q.section === s));

  // ── results ────────────────────────────────────────────────────────
  if (run.phase === "done") {
    const { earned, total } = tallyPaper(paper, run.earned);
    const pct = total ? (100 * earned) / total : 0;
    return (
      <TestResults
        home={HOME}
        title={meta.label}
        kind={kind}
        score={{
          got: earned,
          of: total,
          scaled: t(`Grade ≈ ${ibGradeEstimate(pct)} of 7`, `Дүн ≈ ${ibGradeEstimate(pct)} / 7`),
          note: t(
            `The grade is an estimate from typical AA ${meta.level.toUpperCase()} boundaries on this one paper. The real grade combines all papers.`,
            `Дүнг AA ${meta.level.toUpperCase()}-ийн ердийн босго оноогоор, зөвхөн энэ Paper-аар ойролцоолон тооцсон. Жинхэнэ дүн бүх Paper-ын нийлбэрээс гарна.`,
          ),
        }}
        durationMs={run.spentMs}
        topics={Object.entries(tallyByTopic(paper, run.earned)).map(([key, s]) => ({
          key,
          label: IB_TOPIC_LABELS[key as keyof typeof IB_TOPIC_LABELS] ?? key,
          got: s.earned,
          of: s.total,
        }))}
        review={questions.map((q): ReviewItem => {
          const got = q.parts.reduce((s, p) => s + clampEarned(run.earned[ibPartKey(q, p)] ?? 0, p.marks), 0);
          const touched = q.parts.some((p) => run.answers[ibPartKey(q, p)]);
          return {
            key: q.source,
            label: String(q.number),
            topic: `Section ${q.section} · ${IB_TOPIC_LABELS[q.topic]}`,
            state: got === q.maximumMark ? "right" : got > 0 ? "part" : touched ? "wrong" : "blank",
            flagged: run.flagged.includes(q.source),
            marks: `${got}/${q.maximumMark}`,
            render: () => (
              <>
                <Context q={q} />
                {q.parts.map((p) => (
                  <MarkedPart key={p.label} p={p} earned={clampEarned(run.earned[ibPartKey(q, p)] ?? 0, p.marks)} given={run.answers[ibPartKey(q, p)]} />
                ))}
              </>
            ),
          };
        })}
        onRetake={() => {
          reset();
          setOpen(false);
        }}
        progressHref="/ib-analytics"
      />
    );
  }

  // ── intro ──────────────────────────────────────────────────────────
  if (run.phase === "intro" || !open) {
    return (
      <TestIntro
        home={HOME}
        title={meta.label}
        kind={kind}
        questions={questions.length}
        minutes={meta.timeMinutes}
        marks={meta.totalMarks}
        rules={[
          t(
            `Section A has ${sections[0].length} short questions, Section B has ${sections[1].length} long ones.`,
            `Section A-д ${sections[0].length} богино, Section B-д ${sections[1].length} урт бодлоготой.`,
          ),
          meta.calculator
            ? t("You need a graphic display calculator. Round to 3 significant figures unless the answer is exact.", "График тооны машин шаардлагатай. Яг тэнцүү хариу гарахгүй бол 3 утгат цифрээр бичнэ.")
            : t("No calculator. Give exact answers: fractions, roots, multiples of π.", "Тооны машин ашиглахгүй. Хариуг бутархай, язгуур, π-ээр яг таг бичнэ."),
          t("Work on paper and write your final answers here.", "Бодлогоо цаасан дээр бодоод, эцсийн хариугаа энд бичнэ."),
          t("When you finish, you mark your own work with the full markscheme.", "Дууссаны дараа оноо өгөх бүрэн зааврын дагуу өөрөө шалгаж, оноогоо тавина."),
        ]}
        inProgress={run.phase !== "intro"}
        onStart={() => {
          reset();
          update({ phase: "work", workStart: Date.now(), index: 0 });
          setOpen(true);
        }}
        onContinue={() => setOpen(true)}
      />
    );
  }

  // ── sitting, then marking: the same screen ─────────────────────────
  const q = questions[run.index];
  if (!q) return <TestLoading />;
  const marking = run.phase === "mark";
  const state = (x: IbQuestion): TestNavItem["state"] => {
    const filled = x.parts.filter((p) => (marking ? run.earned[ibPartKey(x, p)] !== undefined : !!run.answers[ibPartKey(x, p)])).length;
    return filled === 0 ? "empty" : filled === x.parts.length ? "done" : "part";
  };

  return (
    <TestSitting
      title={meta.label}
      part={marking ? t("Marking", "Оноо өгөх") : undefined}
      clock={!marking && run.workStart ? { startedAt: run.workStart, minutes: meta.timeMinutes } : undefined}
      exitHref={HOME.href}
      groups={sections.map((qs, i) => ({
        title: `Section ${"AB"[i]}`,
        items: qs.map((x) => ({ key: x.source, label: String(x.number), state: state(x), flagged: run.flagged.includes(x.source) })),
      }))}
      index={run.index}
      onIndex={(index) => update({ index })}
      note={`Section ${q.section} · ${t(`${q.maximumMark} marks`, `${q.maximumMark} оноо`)}`}
      onFlag={() => update((prev) => ({ flagged: toggle(prev.flagged, q.source) }))}
      finish={
        marking
          ? { title: t("Finish marking?", "Оноо өгч дууссан уу?"), body: t("Parts without marks count as 0.", "Оноо тавиагүй хэсэг 0 оноотой тооцогдоно.") }
          : { title: t("Finish the paper?", "Тестээ дуусгах уу?"), body: t("Next you mark your work with the markscheme.", "Дараа нь оноо өгөх зааврын дагуу өөрөө шалгана.") }
      }
      onFinish={() => (marking ? finishMarking() : update({ phase: "mark", index: 0, workStart: null, spentMs: elapsed(run.workStart, meta.timeMinutes) }))}
    >
      <Context q={q} />
      {q.parts.map((p) => {
        const key = ibPartKey(q, p);
        return marking ? (
          <MarkedPart key={p.label} p={p} earned={run.earned[key]} given={run.answers[key]} onAward={(m) => update((prev) => ({ earned: { ...prev.earned, [key]: m } }))} />
        ) : (
          <div key={p.label} className="mt-5">
            <PartText label={p.label} body={p.body} marks={p.marks} />
            <div className="pl-9 -mt-1">
              <AnswerBox
                label={`${t("Your answer", "Таны хариулт")} (${p.label})`}
                value={run.answers[key] ?? ""}
                onChange={(v) => update((prev) => ({ answers: { ...prev.answers, [key]: v } }))}
              />
            </div>
          </div>
        );
      })}
    </TestSitting>
  );
}

function Context({ q }: { q: IbQuestion }) {
  return (
    <>
      {q.contextIntro && <QuestionText text={q.contextIntro} />}
      {q.figure && (
        <div className="mt-4">
          <EshFigure src={q.figure.src} alt_en={q.figure.alt_en} alt_mn={q.figure.alt_en} width={q.figure.width} height={q.figure.height} />
        </div>
      )}
    </>
  );
}

// One part with its markscheme. `onAward` while marking; without it, the
// marked part as it appears in the results.
function MarkedPart({ p, earned, given, onAward }: { p: IbPart; earned: number | undefined; given: string | undefined; onAward?: (marks: number) => void }) {
  const { t } = useT();
  return (
    <div className="mt-6">
      <PartText label={p.label} body={p.body} marks={p.marks} />
      <div className="pl-9">
        <p className="text-[14.5px] mt-3" style={{ color: "var(--fg-2)" }}>
          {t("Your answer", "Таны хариулт")}: <b style={{ color: "var(--fg)", fontWeight: 600 }}>{given || t("none", "байхгүй")}</b>
        </p>
        <div className="mt-2 rounded-lg px-4 py-3 overflow-x-auto" style={{ background: "var(--accent-wash)", border: "1px solid var(--accent-line)" }}>
          <QuestionText text={p.answer} />
          <div className="mt-2 space-y-1.5">
            {p.markscheme.map((m, i) => (
              <div key={i} className="flex items-baseline gap-2.5">
                <span className="tabular shrink-0 text-[13px] min-w-[34px]" style={{ color: "var(--accent)", fontWeight: 650 }}>
                  {m.mark}
                </span>
                <span className="book" style={{ fontSize: 16, color: "var(--fg-1)" }}>
                  <MathText text={m.note} />
                </span>
              </div>
            ))}
          </div>
        </div>
        <SelfMark max={p.marks} value={earned} onAward={onAward} label={`${t("Your mark", "Таны оноо")} (${p.label})`} />
        <Solution text={p.solution} />
      </div>
    </div>
  );
}
