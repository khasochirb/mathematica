"use client";

// The placement sitting, for every course hub. Since 2026-08-13 it is driven
// by lib/diagnostic-engine.ts rather than a fixed question grid: a tutor
// working problem by problem, reading WHICH wrong answer you picked, choosing
// what to hand you next, and stopping the moment it knows where you should
// start. See that module's header for the reasoning.
//
// The model is an upgrade, never a dependency. Every failure path — no API
// key, signed out, quota spent, slow network — silently drops to the
// deterministic engine, and the student sees a normal placement.

import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import Link from "next/link";
import { ArrowRight } from "lucide-react";
import MathText from "@/components/esh/MathText";
import {
  AdaptiveSitting,
  Options,
  QuestionText,
  Solution,
  TestHead,
  TestIntro,
  TestPage,
} from "@/components/test/TestKit";
import { useAuth } from "@/lib/auth-context";
import { useLang } from "@/lib/lang-context";
import { getMpToken } from "@/lib/api";
import { displayQuestion, type PlacementQuestion } from "@/lib/placement-bank";
import {
  initDiagnostic,
  recordAnswer,
  deterministicNext,
  stopCheck,
  buildReport,
  toPlacementResult,
  MAX_QUESTIONS,
  type DiagnosticState,
} from "@/lib/diagnostic-engine";
import { consultTutor } from "@/lib/diagnostic-client";
import { savePlacement, type StoredPlacement } from "@/lib/placement-result";

type Phase = "intro" | "quiz" | "thinking" | "done";

export type PlacementVerdictCard = {
  title: string; // e.g. "Start in Grade 8"
  body: string;
  href: string;
  cta: string;
};

export type PlacementConfig = {
  bank: PlacementQuestion[];
  /** The same bank in Mongolian: same ids, options in the same order, same
   *  correctIndex. The sitting itself always RUNS on `bank` (engine, tutor,
   *  storage and scoring never see this); on an mn page each question and
   *  topic title is merely DISPLAYED from here, looked up by id / slug, and
   *  anything missing stays English. */
  bankMn?: PlacementQuestion[] | null;
  namespace: string; // "grade6" | "geometry"
  crumb: string; // breadcrumb line
  crumbMn?: string;
  homeHref: string; // where "back" and "go to my …" land
  homeLabel: string; // e.g. "topics" | "units"
  /** The WHOLE Mongolian "go to my …" button («Сэдвүүд рүүгээ очих»):
   *  a case ending cannot be glued onto a noun chosen at runtime. */
  homeLabelMn?: string;
  subjectNoun: string; // e.g. "Grade-6 topic" | "Geometry unit"
  /** Bare Mongolian noun («6-р ангийн сэдэв», «бүлэг»); the sentence it
   *  sits in never puts an ending on it. */
  subjectNounMn?: string;
  topicHref: (slug: string) => string; // link into a topic/unit
  title: string; // intro heading
  titleMn?: string;
  /** Band placements turn the result into a "start in Grade N" verdict,
   *  rendered as the first card of the results screen. */
  verdict?: (result: StoredPlacement) => PlacementVerdictCard | null;
  verdictMn?: (result: StoredPlacement) => PlacementVerdictCard | null;
};

// PLACEMENT_LEVELS (lib/placement-engine) is the stored vocabulary and stays
// English; this only names the level on screen.
const LEVEL_MN: Record<string, string> = {
  Foundational: "Суурь",
  Developing: "Хөгжиж буй",
  Proficient: "Чадварлаг",
  Advanced: "Ахисан",
};

/** Course label for the tutor's grounding — never a student identifier. */
function courseLabel(config: PlacementConfig): string {
  // "Courses · Grade 11 · Placement" -> "Grade 11"
  const parts = config.crumb.split("·").map((s) => s.trim());
  return parts.length >= 2 ? parts[parts.length - 2] : config.subjectNoun;
}

export default function PlacementRunner({ config }: { config: PlacementConfig }) {
  const { bank } = config;
  const { user } = useAuth();
  const { lang } = useLang();
  const mn = lang === "mn";
  // Display-only Mongolian: question by id, topic title by slug.
  const mnById = useMemo(
    () => new Map((mn && config.bankMn ? config.bankMn : []).map((q) => [q.id, q])),
    [mn, config.bankMn],
  );
  const mnTitle = useMemo(
    () => new Map((mn && config.bankMn ? config.bankMn : []).map((q) => [q.topicSlug, q.topicTitle])),
    [mn, config.bankMn],
  );
  const titleOf = useCallback((slug: string, fallback: string) => mnTitle.get(slug) ?? fallback, [mnTitle]);

  const [phase, setPhase] = useState<Phase>("intro");
  const [state, setState] = useState<DiagnosticState>(() => initDiagnostic(bank));
  const [current, setCurrent] = useState<PlacementQuestion | null>(null);
  const [picked, setPicked] = useState<number | null>(null);
  const [result, setResult] = useState<StoredPlacement | null>(null);
  // A sitting in flight must not be resurrected by a late model reply after
  // the student hits "retake" — every consult is tagged with the run it began.
  const runId = useRef(0);

  const disp = useMemo(() => (current ? displayQuestion(current) : null), [current]);
  const answered = state.answers.length;
  const tutorOpts = useMemo(
    () => ({ course: courseLabel(config), lang: lang === "mn" ? ("mn" as const) : ("en" as const) }),
    [config, lang],
  );

  const start = useCallback(() => {
    runId.current += 1;
    // A fresh seed per sitting, so a retake draws different variants wherever
    // the bank has spares at the same topic × difficulty.
    const fresh = initDiagnostic(bank, Date.now() >>> 0);
    setState(fresh);
    setCurrent(deterministicNext(fresh, bank));
    setPicked(null);
    setResult(null);
    setPhase("quiz");
  }, [bank]);

  // Everything that happens between answering one question and seeing the
  // next: record the answer, then either finish (consulting the tutor for the
  // closing report) or choose what to ask next. The tutor is consulted ONLY on
  // a miss — a correct answer needs no diagnosis, it needs a harder question —
  // which is what keeps a whole sitting inside a handful of model calls.
  async function advance() {
    if (current === null || picked === null || disp === null) return;
    const myRun = runId.current;
    const after = recordAnswer(state, current, disp.toOriginal[picked]);
    const missed = !after.answers[after.answers.length - 1].correct;
    setPicked(null);
    setCurrent(null);
    setPhase("thinking");
    setState(after);

    const token = getMpToken();
    const { stop } = stopCheck(after, bank);

    if (stop) {
      const consult = token
        ? await consultTutor(after, bank, { ...tutorOpts, token, finalReport: true })
        : null;
      if (myRun !== runId.current) return;
      const finalState = consult?.state ?? after;
      setState(finalState);
      const report = buildReport(finalState, bank, { narrative: consult?.narrative ?? null });
      setResult(savePlacement(toPlacementResult(report), user?.id, config.namespace));
      setPhase("done");
      return;
    }

    let next: PlacementQuestion | null = null;
    if (missed && token) {
      const consult = await consultTutor(after, bank, { ...tutorOpts, token });
      if (myRun !== runId.current) return;
      setState(consult.state);
      next = consult.question;
    }
    // The tutor's pick when there is one, otherwise the engine's. Both draw
    // from the same bank, so the student cannot tell which path ran.
    setCurrent(next ?? deterministicNext(after, bank));
    setPhase("quiz");
  }

  // The engine can also decide the sitting is over before a question is drawn
  // (an exhausted bank on a tiny course); never strand the student on a blank.
  useEffect(() => {
    if (phase === "quiz" && current === null && state.answers.length > 0) {
      const report = buildReport(state, bank);
      setResult(savePlacement(toPlacementResult(report), user?.id, config.namespace));
      setPhase("done");
    }
  }, [phase, current, state, bank, user?.id, config.namespace]);

  const home = { href: config.homeHref, label: { en: "Back", mn: "Буцах" } };
  const title = mn && config.titleMn ? config.titleMn : config.title;

  if (phase === "done" && result) return <Results result={result} onRetake={start} config={config} mn={mn} titleOf={titleOf} />;

  if (phase === "intro") {
    return (
      <TestIntro
        home={home}
        title={title}
        kind={mn ? "Түвшин тогтоох тест" : "Placement test"}
        questions={mn ? `${MAX_QUESTIONS} хүртэл` : `Up to ${MAX_QUESTIONS}`}
        minutes={null}
        marks={null}
        rules={
          mn
            ? [
                "Өмнөх хариултаас тань хамаарч дараагийн бодлогыг сонгоно.",
                `Таны бат эзэмшээгүй хамгийн эхний ${config.subjectNounMn ?? "сэдэв"} аль болохыг олно. Та тэндээс эхэлнэ.`,
                "Хариулсан даруйд зөв хариу, тайлбар гарна. Өмнөх бодлого руу буцахгүй.",
                user ? "Дүн таны бүртгэлд энэ төхөөрөмж дээр хадгалагдана." : <>Дүнгээ хадгалахыг хүсвэл <SignIn mn />.</>,
              ]
            : [
                "Each answer decides the next question.",
                `The test finds the earliest ${config.subjectNoun} that is not solid yet. You start there.`,
                "The answer and an explanation appear at once. You cannot go back to an earlier question.",
                user ? "The result is saved to your account on this device." : <><SignIn /> to keep the result.</>,
              ]
        }
        onStart={start}
      />
    );
  }

  const q = phase === "quiz" ? current : null;
  const number = answered + 1;
  if (!q || !disp) {
    return (
      <AdaptiveSitting title={title} number={Math.max(1, answered)} max={MAX_QUESTIONS} exitHref={config.homeHref}>
        <p className="py-8 text-[15px]" style={{ color: "var(--fg-2)" }}>
          {mn ? "Таны хариуг харж байна…" : "Looking at your answer…"}
        </p>
      </AdaptiveSitting>
    );
  }

  // `disp.options` arrive shuffled, keyed on the id; the Mongolian twin shares
  // the id and the option order, so the same shuffle applies.
  const shown = mnById.get(q.id);
  const twin = shown && shown.options.length === q.options.length ? shown : null;
  const options = (twin ? displayQuestion(twin).options : disp.options).map((text, i) => ({ key: LETTERS[i], text }));
  const explanation = twin?.explanation ?? q.explanation;
  return (
    <AdaptiveSitting
      title={title}
      number={number}
      max={MAX_QUESTIONS}
      note={twin?.topicTitle ?? q.topicTitle}
      exitHref={config.homeHref}
      onNext={picked === null ? undefined : advance}
    >
      <QuestionText text={twin?.prompt ?? q.prompt} />
      <Options
        options={options}
        selected={picked === null ? null : LETTERS[picked]}
        correct={picked === null ? undefined : LETTERS[disp.correctIndex]}
        onSelect={picked === null ? (k) => setPicked(LETTERS.indexOf(k)) : undefined}
      />
      {picked !== null && explanation && <Solution text={explanation} />}
    </AdaptiveSitting>
  );
}

const LETTERS = ["A", "B", "C", "D", "E", "F"];

function SignIn({ mn }: { mn?: boolean }) {
  return (
    <Link href="/sign-in" className="underline underline-offset-2" style={{ color: "var(--accent)" }}>
      {mn ? "нэвтэрнэ үү" : "Sign in"}
    </Link>
  );
}

function Results({
  result, onRetake, config, mn, titleOf,
}: {
  result: StoredPlacement; onRetake: () => void; config: PlacementConfig; mn: boolean;
  /** Topic title for display: Mongolian when the page has it, else `fallback`. */
  titleOf: (slug: string, fallback: string) => string;
}) {
  const d = result.diagnosis;
  const seen = result.topicScores.filter((t) => t.seen > 0);
  const priority = result.priorityTopics
    .map((slug) => result.topicScores.find((t) => t.slug === slug))
    .filter((t): t is NonNullable<typeof t> => !!t);
  const strong = seen.filter((t) => t.accuracy >= 0.75).sort((a, b) => b.accuracy - a.accuracy);
  const pct = Math.round(result.overallAccuracy * 100);
  const verdict = (mn && config.verdictMn ? config.verdictMn(result) : config.verdict?.(result)) ?? null;
  const findingTitle = (slug: string) => titleOf(slug, result.topicScores.find((t) => t.slug === slug)?.title ?? slug);

  const headline = d?.startTitle
    ? mn
      ? `Эндээс эхлээрэй: ${d.startSlug ? titleOf(d.startSlug, d.startTitle) : d.startTitle}`
      : `Start with ${d.startTitle}`
    : mn
      ? `Таны түвшин: ${LEVEL_MN[result.level] ?? result.level}`
      : `Your level: ${result.level}`;

  return (
    <TestPage>
      <TestHead
        home={{ href: config.homeHref, label: { en: "Back", mn: "Буцах" } }}
        title={headline}
        sub={`${mn ? "Үр дүн" : "Results"} · ${mn && config.titleMn ? config.titleMn : config.title}`}
      />
      <p className="mt-3" style={{ color: "var(--fg-1)", fontSize: 15 }}>
        {mn
          ? d
            ? <>Үүнийг тогтооход <b className="tabular">{d.questionsAsked}</b> бодлого хангалттай байлаа. Зөв хариултын хувь: <b className="tabular">{pct}%</b>.</>
            : <>Зөв хариултын хувь: <b className="tabular">{pct}%</b>.</>
          : d
          ? <>We got there in <b className="tabular">{d.questionsAsked}</b> question{d.questionsAsked === 1 ? "" : "s"}, and you answered <b className="tabular">{pct}%</b> of them correctly.</>
          : <>You answered <b className="tabular">{pct}%</b> correct across the {config.homeLabel} we tested.</>}
      </p>

      {d?.narrative && (
        <div className="mt-5 card-edit p-4" style={{ borderColor: "var(--accent-line)" }}>
          <div className="eyebrow mb-1.5" style={{ color: "var(--accent)" }}>{mn ? "Миний анзаарсан зүйл" : "What I noticed"}</div>
          <p className="font-sans" style={{ fontSize: 15, lineHeight: 1.6, color: "var(--fg-1)" }}>
            <MathText text={d.narrative} />
          </p>
        </div>
      )}

      {d && d.findings.length > 0 && (
        <div className="mt-6">
          <div className="eyebrow mb-3">{mn ? "Түрүүлж засах зүйл" : "The specific thing to fix"}</div>
          <div className="space-y-2">
            {d.findings.map((f) => (
              <div key={f.topicSlug} className="card-edit p-3.5">
                <p className="meta text-[12px]" style={{ color: "var(--fg-3)" }}>{findingTitle(f.topicSlug)}</p>
                <p className="mt-1" style={{ fontSize: 14.5, lineHeight: 1.5, color: "var(--fg-1)" }}>
                  <MathText text={f.hypothesis} />
                </p>
              </div>
            ))}
          </div>
        </div>
      )}

      <p className="mt-4 text-[13px]" style={{ color: "var(--fg-3)" }}>
        {mn
          ? "Хяналтын самбар дээр энэ шалгалт чадварыг дээд тал нь 90 хүртэл үнэлнэ. Түүнээс дээш гаргадаг нь жинхэнэ жишиг тестүүд (ЭШ, IB, SAT) болон бүлгийн шалгалтууд юм. Дахин өгөхөд өөр бодлогууд холилдож ирнэ."
          : "On your dashboard this placement rates a skill up to 90. Practice tests (ЭШ, SAT, IB) and unit tests take it higher. A retake draws different questions."}
      </p>

      {verdict && (
        <div className="mt-8 card-edit p-5" style={{ borderColor: "var(--accent-line)", background: "var(--accent-wash)" }}>
          <div className="eyebrow mb-1" style={{ color: "var(--accent)" }}>{mn ? "Таны эхлэх цэг" : "Your starting point"}</div>
          <p className="title" style={{ fontSize: 19, color: "var(--fg)" }}>{verdict.title}</p>
          <p className="mt-1.5 text-[14px]" style={{ color: "var(--fg-1)" }}>{verdict.body}</p>
          <Link href={verdict.href} className="btn btn-primary mt-4 inline-flex items-center gap-1.5">
            {verdict.cta} <ArrowRight className="h-4 w-4" />
          </Link>
        </div>
      )}

      {priority.length > 0 ? (
        <div className="mt-8">
          <div className="eyebrow mb-3">{mn ? "Эндээс эхлээрэй" : "Start here"}</div>
          <div className="space-y-2.5">
            {priority.map((t, i) => (
              <Link key={t.slug} href={config.topicHref(t.slug)} className="card-edit p-4 flex items-center gap-4" style={{ textDecoration: "none" }}>
                <span className="meta text-[12px] tabular flex-shrink-0" style={{ color: "var(--accent)", minWidth: 20 }}>{i + 1}</span>
                <div className="flex-1 min-w-0">
                  <div className="flex items-center gap-2 flex-wrap">
                    <p className="title" style={{ fontSize: 16.5, color: "var(--fg)" }}>{titleOf(t.slug, t.title)}</p>
                  </div>
                  <TopicBar accuracy={t.accuracy} />
                </div>
                <ArrowRight className="h-4 w-4 flex-shrink-0" style={{ color: "var(--fg-3)" }} />
              </Link>
            ))}
          </div>
        </div>
      ) : (
        <div className="mt-8 rounded-xl p-4" style={{ background: "var(--accent-wash)", border: "1px solid var(--accent-line)", color: "var(--fg-1)" }}>
          {mn
            ? "Бүх хэсэгт сайн байна. Онцгой сул тал илэрсэнгүй. Цааш үргэлжлүүлж, илүү хүнд хэсгүүд рүү ахиж ороорой."
            : "Strong in every part: no weak spot stands out. Go on to the harder material."}
        </div>
      )}

      {strong.length > 0 && (
        <div className="mt-8">
          <div className="eyebrow mb-3">{mn ? "Та эдгээрийг сайн эзэмшсэн байна" : <>You&apos;re already solid on</>}</div>
          <div className="flex flex-wrap gap-2">
            {strong.map((t) => (
              <Link key={t.slug} href={config.topicHref(t.slug)} className="rounded-full px-3 py-1.5 text-[13px]" style={{ background: "var(--bg-2)", border: "1px solid var(--line)", color: "var(--fg-1)", textDecoration: "none" }}>
                {titleOf(t.slug, t.title)}
              </Link>
            ))}
          </div>
        </div>
      )}

      <div className="mt-10 flex items-center gap-3">
        <Link href={d?.startSlug ? config.topicHref(d.startSlug) : config.homeHref} className="btn btn-primary inline-flex items-center gap-1.5">
          {d?.startSlug
            ? (mn ? "Эндээс эхлээрэй" : "Start here")
            : mn ? (config.homeLabelMn ?? "Буцах") : `Go to my ${config.homeLabel}`} <ArrowRight className="h-4 w-4" />
        </Link>
        <button type="button" onClick={onRetake} className="btn btn-line inline-flex items-center gap-1.5">
          {mn ? "Дахин бодох" : "Try again"}
        </button>
      </div>
    </TestPage>
  );
}

function TopicBar({ accuracy }: { accuracy: number }) {
  const pct = Math.round(accuracy * 100);
  const col = accuracy >= 0.75 ? "var(--accent)" : accuracy >= 0.4 ? "var(--warn)" : "var(--danger)";
  return (
    <div className="mt-1.5 flex items-center gap-2">
      <div className="h-1.5 flex-1 overflow-hidden rounded-full" style={{ background: "var(--bg-3, var(--bg-2))" }}>
        <div className="h-full rounded-full" style={{ width: `${pct}%`, background: col }} />
      </div>
      <span className="meta text-[12px] tabular" style={{ color: "var(--fg-3)" }}>{pct}%</span>
    </div>
  );
}
