"use client";

import { useEffect, useState, type ReactNode } from "react";
import Link from "next/link";
import { ArrowLeft, ArrowRight, Check, ChevronDown, Flag, LayoutGrid, Minus, X } from "lucide-react";
import MathText from "@/components/esh/MathText";
import TestTimer from "@/components/esh/TestTimer";
import useScrollToTop from "@/lib/use-scroll-to-top";
import { useLang } from "@/lib/lang-context";
import { cn } from "@/lib/utils";

// EVERY TEST ON THE SITE, in one structure (owner, 1 Jan 2027: "we want all
// test pages to have the same structure. exactly the same structure with the
// same buttons and everything").
//
//   TestIntro    what the test is, its rules, Start (or Continue)
//   TestSitting  exit, title, clock, Finish on top; one question card; the
//                question numbers at the side; Previous and Next below
//   TestResults  the score, four counts, Try again / See progress / All tests,
//                the topics, then every question with its solution
//
// ЭШ, SAT, IB, the course exams and the unit tests all render these. A page
// says what its test contains; it cannot bring its own buttons, because there
// is nowhere to put them. What differs between exams (the adaptive SAT module,
// IB marking, the ЭШ second part) is data handed to the kit.
//
// Labels follow the EN/MN toggle. The questions stay in their exam's language.

export function useT() {
  const { lang } = useLang();
  const mn = lang === "mn";
  return { mn, t: (en: string, mnText: string) => (mn ? mnText : en) };
}

const BTN = { padding: "10px 16px", fontSize: 14 } as const;

/** The page a test was opened from. Every exit leads here. */
export interface TestHome {
  href: string;
  /** Without one: "All tests". */
  label?: { en: string; mn: string };
}

const ALL_TESTS = { en: "All tests", mn: "Бүх тест" };

// ── Frames ──────────────────────────────────────────────────────────────

export function TestPage({ children }: { children: ReactNode }) {
  return (
    <div className="min-h-screen pt-20" style={{ background: "var(--bg)" }}>
      <div className="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8 pt-8 pb-16">{children}</div>
    </div>
  );
}

export function TestHead({ home, title, sub }: { home: TestHome; title: string; sub?: ReactNode }) {
  const { t } = useT();
  const label = home.label ?? ALL_TESTS;
  return (
    <>
      <Link href={home.href} className="eyebrow inline-flex items-center gap-1.5 hover:underline">
        <ArrowLeft className="w-3.5 h-3.5" /> {t(label.en, label.mn)}
      </Link>
      <h1 className="title mt-3" style={{ fontSize: "clamp(25px, 4vw, 32px)", lineHeight: 1.2, color: "var(--fg)" }}>
        {title}
      </h1>
      {sub && (
        <p className="text-[14px] mt-1.5" style={{ color: "var(--fg-2)" }}>
          {sub}
        </p>
      )}
    </>
  );
}

function Tiles({ tiles }: { tiles: { label: string; value: ReactNode; color?: string }[] }) {
  const cols = tiles.length === 4 ? "grid-cols-2 sm:grid-cols-4" : tiles.length === 3 ? "grid-cols-3" : "grid-cols-2";
  return (
    <dl className={`grid ${cols} gap-2.5`}>
      {tiles.map((x) => (
        <div key={x.label} className="card-edit px-3 sm:px-4 py-3">
          <dt className="text-[13px]" style={{ color: "var(--fg-2)" }}>
            {x.label}
          </dt>
          <dd className="title tabular mt-0.5 whitespace-nowrap" style={{ fontSize: "clamp(16px, 4.6vw, 20px)", color: x.color ?? "var(--fg)" }}>
            {x.value}
          </dd>
        </div>
      ))}
    </dl>
  );
}

export function TestLoading() {
  const { t } = useT();
  return (
    <div className="min-h-screen pt-20 flex items-center justify-center" style={{ background: "var(--bg)" }}>
      <p className="text-[14px]" style={{ color: "var(--fg-2)" }}>
        {t("Loading…", "Ачаалж байна…")}
      </p>
    </div>
  );
}

export function TestMissing({ home }: { home: TestHome }) {
  const { t } = useT();
  return (
    <TestPage>
      <div className="card-edit p-8 text-center">
        <p className="title" style={{ fontSize: 18 }}>
          {t("This test does not exist.", "Ийм тест олдсонгүй.")}
        </p>
        <Link href={home.href} className="btn btn-primary mt-5" style={BTN}>
          {t((home.label ?? ALL_TESTS).en, (home.label ?? ALL_TESTS).mn)}
        </Link>
      </div>
    </TestPage>
  );
}

// ── 1. Before the test ──────────────────────────────────────────────────

export function TestIntro({
  home,
  title,
  kind,
  questions,
  minutes,
  marks,
  rules,
  inProgress,
  onStart,
  onContinue,
}: {
  home: TestHome;
  title: string;
  /** One line: which exam this is. */
  kind: string;
  questions: number | string;
  /** Total minutes, or null when the test has no time limit. */
  minutes: number | null;
  /** Null for a test that gives no score. */
  marks: number | null;
  rules: ReactNode[];
  /** A sitting of this test is open. */
  inProgress?: boolean;
  onStart: () => void;
  onContinue?: () => void;
}) {
  const { t } = useT();
  return (
    <TestPage>
      <TestHead home={home} title={title} sub={kind} />
      <div className="mt-6">
        <Tiles
          tiles={[
            { label: t("Questions", "Бодлого"), value: questions },
            { label: t("Time", "Хугацаа"), value: minutes === null ? t("No limit", "Хязгааргүй") : t(`${minutes} min`, `${minutes} мин`) },
            ...(marks === null ? [] : [{ label: t("Points", "Оноо"), value: marks }]),
          ]}
        />
      </div>
      <section className="card-edit px-5 py-4 mt-2.5">
        <h2 className="title" style={{ fontSize: 16 }}>
          {t("Before you start", "Эхлэхийн өмнө")}
        </h2>
        <ul className="mt-2.5 space-y-2 text-[14.5px] leading-relaxed" style={{ color: "var(--fg-1)" }}>
          {rules.map((r, i) => (
            <li key={i} className="flex gap-2.5">
              <Check className="w-4 h-4 shrink-0 mt-1" style={{ color: "var(--accent)" }} />
              <span>{r}</span>
            </li>
          ))}
        </ul>
      </section>
      <div className="flex flex-wrap gap-2.5 mt-6">
        {inProgress && onContinue ? (
          <>
            <button type="button" className="btn btn-primary" style={BTN} onClick={onContinue}>
              {t("Continue", "Үргэлжлүүлэх")} <ArrowRight className="w-4 h-4" />
            </button>
            <button type="button" className="btn btn-line" style={BTN} onClick={onStart}>
              {t("Start again", "Шинээр эхлэх")}
            </button>
          </>
        ) : (
          <button type="button" className="btn btn-primary" style={BTN} onClick={onStart}>
            {t("Start", "Эхлэх")} <ArrowRight className="w-4 h-4" />
          </button>
        )}
      </div>
    </TestPage>
  );
}

// ── 2. During the test ──────────────────────────────────────────────────

export interface TestNavItem {
  key: string;
  label: string;
  state: "empty" | "part" | "done";
  flagged?: boolean;
}

export interface TestNavGroup {
  /** Shown when a test has more than one part. */
  title?: string;
  items: TestNavItem[];
}

function Numbers({ groups, index, onIndex }: { groups: TestNavGroup[]; index: number; onIndex: (i: number) => void }) {
  const { t } = useT();
  let n = 0;
  return (
    <div className="space-y-4">
      {groups.map((g, gi) => (
        <div key={gi}>
          {g.title && groups.length > 1 && (
            <p className="text-[13px] mb-2" style={{ color: "var(--fg-2)", fontWeight: 500 }}>
              {g.title}
            </p>
          )}
          <div className="grid grid-cols-8 sm:grid-cols-10 lg:grid-cols-5 gap-1.5">
            {g.items.map((it) => {
              const i = n++;
              const here = i === index;
              return (
                <button
                  key={it.key}
                  type="button"
                  onClick={() => onIndex(i)}
                  aria-label={`${t("Question", "Бодлого")} ${it.label}${it.flagged ? `, ${t("flagged", "тэмдэглэсэн")}` : ""}`}
                  aria-current={here ? "true" : undefined}
                  className="relative h-9 rounded-md text-[13px] tabular"
                  style={{
                    border: `1px solid ${here ? "var(--accent)" : it.state === "empty" ? "var(--line-strong)" : "var(--accent-line)"}`,
                    boxShadow: here ? "inset 0 0 0 1px var(--accent)" : undefined,
                    borderStyle: it.state === "part" && !here ? "dashed" : "solid",
                    background: it.state === "empty" ? "transparent" : "var(--accent-wash)",
                    color: here ? "var(--accent)" : "var(--fg)",
                    fontWeight: here ? 650 : 500,
                  }}
                >
                  {it.label}
                  {it.flagged && (
                    <span
                      className="absolute -top-1 -right-1 w-2.5 h-2.5 rounded-full"
                      style={{ background: "var(--warn)", border: "1.5px solid var(--bg)" }}
                    />
                  )}
                </button>
              );
            })}
          </div>
        </div>
      ))}
    </div>
  );
}

function Dialog({ title, children, onClose, actions }: { title: string; children: ReactNode; onClose: () => void; actions: ReactNode }) {
  useEffect(() => {
    const esc = (e: KeyboardEvent) => e.key === "Escape" && onClose();
    window.addEventListener("keydown", esc);
    return () => window.removeEventListener("keydown", esc);
  }, [onClose]);
  return (
    <div
      role="dialog"
      aria-modal="true"
      aria-label={title}
      className="fixed inset-0 z-[70] flex items-center justify-center px-4"
      style={{ background: "color-mix(in oklch, black 50%, transparent)" }}
      onClick={(e) => e.target === e.currentTarget && onClose()}
    >
      <div className="w-full max-w-sm p-6" style={{ background: "var(--bg)", border: "1px solid var(--line)", borderRadius: 14 }}>
        <h2 className="title" style={{ fontSize: 19 }}>
          {title}
        </h2>
        <div className="mt-3 text-[14.5px] leading-relaxed" style={{ color: "var(--fg-1)" }}>
          {children}
        </div>
        <div className="flex gap-2.5 mt-5 [&>*]:flex-1">{actions}</div>
      </div>
    </div>
  );
}

function useSitting() {
  // The site's menu and footer step aside while a test is open.
  useEffect(() => {
    document.documentElement.dataset.sitting = "1";
    return () => {
      delete document.documentElement.dataset.sitting;
    };
  }, []);
}

function Bar({ title, part, sub, progress, onExit, children }: { title: string; part?: string; sub: string; progress: number; onExit: () => void; children?: ReactNode }) {
  const { t } = useT();
  return (
    <div className="sticky top-0 z-50" style={{ background: "var(--bg)", borderBottom: "1px solid var(--line)" }}>
      <div className="max-w-5xl mx-auto px-4 sm:px-6 h-16 flex items-center gap-3">
        <button type="button" className="btn btn-line shrink-0" onClick={onExit} aria-label={t("Exit", "Гарах")}>
          <X className="w-4 h-4" /> <span className="hidden sm:inline">{t("Exit", "Гарах")}</span>
        </button>
        <div className="flex-1 min-w-0">
          <div className="title truncate" style={{ fontSize: 15, letterSpacing: "-0.01em" }}>
            {title}
            {part && <span style={{ color: "var(--fg-2)", fontWeight: 500 }}> · {part}</span>}
          </div>
          <div className="text-[13px] tabular truncate" style={{ color: "var(--fg-2)" }}>
            {sub}
          </div>
        </div>
        {children}
      </div>
      <div className="h-[2px]" style={{ background: "var(--bg-2)" }}>
        <div className="h-full transition-all duration-300" style={{ width: `${100 * progress}%`, background: "var(--accent)" }} />
      </div>
    </div>
  );
}

function CardNumber({ label, note }: { label?: string; note?: string }) {
  return (
    <>
      <span
        className="tabular h-8 min-w-[32px] px-2 rounded-md inline-flex items-center justify-center text-[14px]"
        style={{ background: "var(--fg)", color: "var(--bg)", fontWeight: 650 }}
      >
        {label}
      </span>
      <span className="flex-1 min-w-0 text-[13px]" style={{ color: "var(--fg-2)" }}>
        {note}
      </span>
    </>
  );
}

function ExitDialog({ href, onClose, children }: { href: string; onClose: () => void; children: ReactNode }) {
  const { t } = useT();
  return (
    <Dialog
      title={t("Leave the test?", "Тестээс гарах уу?")}
      onClose={onClose}
      actions={
        <>
          <button type="button" className="btn btn-line" style={BTN} onClick={onClose}>
            {t("Go back", "Буцах")}
          </button>
          <Link href={href} className="btn btn-primary" style={BTN}>
            {t("Leave", "Гарах")}
          </Link>
        </>
      }
    >
      {children}
    </Dialog>
  );
}

/**
 * The placement test, which picks each question from the last answer. Same bar
 * and same card; there is no list of questions to jump around in, no way back
 * and no set length, so those buttons have nothing to do here.
 */
export function AdaptiveSitting({
  title,
  number,
  max,
  note,
  exitHref,
  onNext,
  children,
}: {
  title: string;
  number: number;
  max: number;
  note?: string;
  exitHref: string;
  /** Absent until the question is answered. */
  onNext?: () => void;
  children: ReactNode;
}) {
  const { t } = useT();
  const [exit, setExit] = useState(false);
  useSitting();
  useScrollToTop(number);
  return (
    <div className="min-h-screen flex flex-col" style={{ background: "var(--bg)" }}>
      <Bar title={title} sub={t(`${number - 1} answered`, `${number - 1} хариулсан`)} progress={(number - 1) / max} onExit={() => setExit(true)} />
      <div className="flex-1 w-full max-w-3xl mx-auto px-4 sm:px-6 py-6">
        <div className="card-edit p-5 sm:p-6">
          <div className="flex items-center gap-3 mb-4">
            <CardNumber label={String(number)} note={note} />
          </div>
          {children}
        </div>
        <div className="sticky bottom-0 flex justify-end py-3 mt-2" style={{ background: "var(--bg)" }}>
          <button type="button" className="btn btn-primary" style={BTN} disabled={!onNext} onClick={onNext}>
            {t("Next", "Дараах")} <ArrowRight className="w-4 h-4" />
          </button>
        </div>
      </div>
      {exit && (
        <ExitDialog href={exitHref} onClose={() => setExit(false)}>
          {t("This test is short and is not saved half-way. Next time it starts from the beginning.", "Богино тест тул дундаас нь хадгалахгүй. Дараагийн удаа эхнээс нь эхэлнэ.")}
        </ExitDialog>
      )}
    </div>
  );
}

export function TestSitting({
  title,
  part,
  clock,
  exitHref,
  groups,
  index,
  onIndex,
  note,
  onFlag,
  finish,
  onFinish,
  children,
}: {
  title: string;
  /** Which part is open, for a test sat in parts: "Module 1", "Marking". */
  part?: string;
  /** Counts down from `minutes`; with null, counts up. No clock when absent. */
  clock?: { startedAt: number; minutes: number | null };
  exitHref: string;
  groups: TestNavGroup[];
  index: number;
  onIndex: (i: number) => void;
  /** Small text at the top of the card: the part and the marks. */
  note?: string;
  onFlag: () => void;
  /** What Finish does, when it does not end the whole test. */
  finish?: { title: string; body?: string };
  onFinish: () => void;
  children: ReactNode;
}) {
  const { t } = useT();
  const [dialog, setDialog] = useState<"exit" | "finish" | null>(null);
  const [numbers, setNumbers] = useState(false);
  useScrollToTop(`${part ?? ""}:${index}`);

  useSitting();

  const items = groups.flatMap((g) => g.items);
  const item = items[index];
  const last = index === items.length - 1;
  const done = items.filter((i) => i.state !== "empty").length;
  const flagged = items.filter((i) => i.flagged).length;
  const finishTitle = finish?.title ?? t("Finish the test?", "Тестээ дуусгах уу?");
  const jump = (i: number) => {
    onIndex(i);
    setNumbers(false);
  };
  // The clock can run out behind an open dialog.
  const end = () => {
    setDialog(null);
    setNumbers(false);
    onFinish();
  };

  return (
    <div className="min-h-screen flex flex-col" style={{ background: "var(--bg)" }}>
      <Bar
        title={title}
        part={part}
        sub={t(`${done} of ${items.length} answered`, `${done}/${items.length} хариулсан`)}
        progress={items.length ? done / items.length : 0}
        onExit={() => setDialog("exit")}
      >
        {clock && (
          <TestTimer startTime={clock.startedAt} durationMs={clock.minutes === null ? null : clock.minutes * 60 * 1000} onExpiry={end} />
        )}
        <button type="button" className="btn btn-primary shrink-0" onClick={() => setDialog("finish")}>
          {t("Finish", "Дуусгах")}
        </button>
      </Bar>

      <div className="flex-1 w-full max-w-5xl mx-auto px-4 sm:px-6 py-6 flex gap-8">
        <div className="flex-1 min-w-0">
          <div className="card-edit p-5 sm:p-6">
            <div className="flex items-center gap-3 mb-4">
              <CardNumber label={item?.label} note={note} />
              <button
                type="button"
                className="btn"
                onClick={onFlag}
                aria-pressed={!!item?.flagged}
                style={
                  item?.flagged
                    ? { color: "var(--fg)", borderColor: "var(--warn)", background: "color-mix(in oklch, var(--warn) 16%, transparent)" }
                    : undefined
                }
              >
                <Flag className="w-3.5 h-3.5" fill={item?.flagged ? "currentColor" : "none"} />
                {item?.flagged ? t("Flagged", "Тэмдэглэсэн") : t("Flag", "Тэмдэглэх")}
              </button>
            </div>
            {children}
          </div>

          <div className="sticky bottom-0 flex items-center justify-between gap-3 py-3 mt-2" style={{ background: "var(--bg)" }}>
            <button type="button" className="btn btn-line" style={BTN} disabled={index === 0} onClick={() => jump(index - 1)}>
              <ArrowLeft className="w-4 h-4" /> {t("Previous", "Өмнөх")}
            </button>
            <button type="button" className="btn lg:hidden tabular" style={BTN} onClick={() => setNumbers(true)} aria-label={t("All questions", "Бүх бодлого")}>
              <LayoutGrid className="w-4 h-4" /> {index + 1}/{items.length}
            </button>
            {/* The last question has no next one; the button stays in place. */}
            <button
              type="button"
              className="btn btn-primary"
              style={BTN}
              onClick={() => (last ? setDialog("finish") : jump(index + 1))}
            >
              {last ? t("Finish", "Дуусгах") : t("Next", "Дараах")} {!last && <ArrowRight className="w-4 h-4" />}
            </button>
          </div>
        </div>

        <aside className="hidden lg:block w-56 shrink-0">
          <div className="sticky top-[92px]">
            <p className="title mb-3" style={{ fontSize: 15 }}>
              {t("Questions", "Бодлогууд")}
            </p>
            <div className="max-h-[calc(100vh-150px)] overflow-y-auto p-1 -m-1">
              <Numbers groups={groups} index={index} onIndex={jump} />
            </div>
          </div>
        </aside>
      </div>

      {numbers && (
        <div className="fixed inset-0 z-[60] lg:hidden" role="dialog" aria-modal="true" aria-label={t("All questions", "Бүх бодлого")}>
          <div className="absolute inset-0" style={{ background: "color-mix(in oklch, black 45%, transparent)" }} onClick={() => setNumbers(false)} />
          <div className="absolute bottom-0 inset-x-0 p-5 max-h-[75vh] overflow-y-auto" style={{ background: "var(--bg)", borderRadius: "16px 16px 0 0" }}>
            <div className="flex items-center justify-between mb-4">
              <p className="title" style={{ fontSize: 16 }}>
                {t("Questions", "Бодлогууд")}
              </p>
              <button type="button" className="btn" onClick={() => setNumbers(false)}>
                {t("Close", "Хаах")}
              </button>
            </div>
            <Numbers groups={groups} index={index} onIndex={jump} />
          </div>
        </div>
      )}

      {dialog === "exit" && (
        <ExitDialog href={exitHref} onClose={() => setDialog(null)}>
          {clock?.minutes != null
            ? t("Your answers are saved and you can continue later. The clock keeps running.", "Таны хариулт хадгалагдсан тул дараа үргэлжлүүлж болно. Харин цаг зогсохгүй.")
            : t("Your answers are saved and you can continue later.", "Таны хариулт хадгалагдсан тул дараа үргэлжлүүлж болно.")}
        </ExitDialog>
      )}

      {dialog === "finish" && (
        <Dialog
          title={finishTitle}
          onClose={() => setDialog(null)}
          actions={
            <>
              <button type="button" className="btn btn-line" style={BTN} onClick={() => setDialog(null)}>
                {t("Go back", "Буцах")}
              </button>
              <button type="button" className="btn btn-primary" style={BTN} onClick={end}>
                {t("Finish", "Дуусгах")}
              </button>
            </>
          }
        >
          {finish?.body && <p className="mb-3">{finish.body}</p>}
          <dl className="space-y-1.5">
            {[
              [t("Answered", "Хариулсан"), done],
              [t("Not answered", "Хариулаагүй"), items.length - done],
              [t("Flagged", "Тэмдэглэсэн"), flagged],
            ].map(([label, n]) => (
              <div key={label} className="flex justify-between">
                <dt style={{ color: "var(--fg-2)" }}>{label}</dt>
                <dd className="tabular" style={{ fontWeight: 600 }}>
                  {n}
                </dd>
              </div>
            ))}
          </dl>
        </Dialog>
      )}
    </div>
  );
}

// ── The question itself ─────────────────────────────────────────────────

/** A problem's text, in the face of the practice PDFs. */
export function QuestionText({ text, className }: { text: string; className?: string }) {
  return (
    <div className={cn("q-math overflow-x-auto overflow-y-hidden py-0.5", className)}>
      <MathText text={text} />
    </div>
  );
}

/**
 * Multiple choice. With `onSelect` it is the live question; with `correct` it
 * is the same question marked: the right answer filled, a wrong pick crossed.
 */
export function Options({
  options,
  selected,
  correct,
  onSelect,
}: {
  options: { key: string; text: string }[];
  selected: string | null;
  correct?: string;
  onSelect?: (key: string) => void;
}) {
  return (
    <div className="mt-5 space-y-2">
      {options.map(({ key, text }) => {
        const marked = correct !== undefined;
        const on = marked ? key === correct : key === selected;
        const wrong = marked && key === selected && key !== correct;
        const style = {
          border: `1px solid ${on ? "var(--accent)" : wrong ? "var(--danger)" : "var(--line-strong)"}`,
          background: on ? "var(--accent-wash)" : wrong ? "color-mix(in oklch, var(--danger) 8%, transparent)" : "var(--bg)",
        };
        const body = (
          <>
            <span className="opt-letter" data-on={on || undefined} data-wrong={wrong || undefined}>
              {key}
            </span>
            <span className="book min-w-0 flex-1" style={{ fontSize: 17, color: "var(--fg)" }}>
              <MathText text={text} />
            </span>
            {marked && on && <Check className="w-4 h-4 shrink-0" style={{ color: "var(--accent)" }} />}
            {wrong && <X className="w-4 h-4 shrink-0" style={{ color: "var(--danger)" }} />}
          </>
        );
        const cls = "flex w-full items-center gap-3 text-left rounded-lg px-3.5 py-2.5";
        return onSelect ? (
          <button key={key} type="button" aria-pressed={on} className={cn(cls, "transition-colors hover:border-[var(--accent-line)]")} style={style} onClick={() => onSelect(key)}>
            {body}
          </button>
        ) : (
          <div key={key} className={cls} style={style}>
            {body}
          </div>
        );
      })}
    </div>
  );
}

/** The box for a written answer. */
export function AnswerBox({
  value,
  onChange,
  hint,
  numeric,
  label,
}: {
  value: string;
  onChange: (v: string) => void;
  hint?: string;
  numeric?: boolean;
  label?: string;
}) {
  const { t } = useT();
  return (
    <div className="mt-4">
      <input
        value={value}
        onChange={(e) => onChange(e.target.value)}
        aria-label={label ?? t("Your answer", "Таны хариулт")}
        placeholder={t("Your answer", "Таны хариулт")}
        inputMode={numeric ? "decimal" : undefined}
        autoComplete="off"
        className="w-full max-w-sm rounded-lg px-3.5 py-2.5 text-[16px]"
        style={{ border: "1px solid var(--line-strong)", background: "var(--bg)", color: "var(--fg)" }}
      />
      {hint && (
        <p className="text-[13px] mt-1.5" style={{ color: "var(--fg-2)" }}>
          {hint}
        </p>
      )}
    </div>
  );
}

/** A problem in lettered or numbered parts: "(a) ... [3]". */
export function PartText({ label, body, marks }: { label: string; body: string; marks: number }) {
  return (
    <div className="flex items-baseline gap-2">
      <span className="book shrink-0 min-w-[28px]" style={{ fontSize: 18 }}>
        ({label})
      </span>
      <div className="flex-1 min-w-0">
        <QuestionText text={body} />
      </div>
      <span className="tabular text-[13px] shrink-0" style={{ color: "var(--fg-2)" }}>
        [{marks}]
      </span>
    </div>
  );
}

/**
 * Marking your own work: how many marks out of `max`. With max 1 it asks
 * right or wrong. Without `onAward` it shows the mark that was given.
 */
export function SelfMark({ max, value, onAward, label }: { max: number; value: number | undefined; onAward?: (m: number) => void; label?: string }) {
  const { t } = useT();
  const choices = max === 1 ? [1, 0] : Array.from({ length: max + 1 }, (_, m) => m);
  const text = (m: number) => (max === 1 ? (m ? t("Correct", "Зөв") : t("Wrong", "Буруу")) : String(m));
  return (
    <div className="flex flex-wrap items-center gap-1.5 mt-4" role="group" aria-label={label ?? t("Your mark", "Таны оноо")}>
      <span className="text-[14px] mr-1.5" style={{ color: "var(--fg-1)" }}>
        {max === 1 ? t("Your answer was", "Таны хариулт") : t("Your mark", "Таны оноо")}
      </span>
      {choices
        .filter((m) => onAward || m === value)
        .map((m) => (
          <button
            key={m}
            type="button"
            disabled={!onAward}
            aria-pressed={value === m}
            className="tabular h-9 min-w-[36px] px-2.5 rounded-md text-[14px]"
            style={{
              border: `1px solid ${value === m ? "var(--accent)" : "var(--line-strong)"}`,
              background: value === m ? "var(--accent)" : "var(--bg)",
              color: value === m ? "var(--accent-ink)" : "var(--fg)",
              fontWeight: 600,
            }}
            onClick={() => onAward?.(m)}
          >
            {text(m)}
          </button>
        ))}
    </div>
  );
}

/** The worked solution under a marked question. */
export function Solution({ text, children }: { text?: string; children?: ReactNode }) {
  const { t } = useT();
  return (
    <div className="mt-5 pt-4" style={{ borderTop: "1px solid var(--line)" }}>
      <p className="title mb-1.5" style={{ fontSize: 14 }}>
        {t("Solution", "Бодолт")}
      </p>
      {children}
      {text && (
        <div className="book overflow-x-auto overflow-y-hidden" style={{ fontSize: 17, lineHeight: 1.6, color: "var(--fg-1)" }}>
          <MathText text={text} />
        </div>
      )}
    </div>
  );
}

/** "Your answer: 12 · Correct answer: 14", under a written question. */
export function AnswerLine({ given, correct }: { given?: string; correct: string }) {
  const { t } = useT();
  return (
    <p className="mt-4 text-[14.5px] flex flex-wrap gap-x-5 gap-y-1" style={{ color: "var(--fg-2)" }}>
      <span>
        {t("Your answer", "Таны хариулт")}: <b style={{ color: "var(--fg)", fontWeight: 600 }}>{given || t("none", "байхгүй")}</b>
      </span>
      <span>
        {t("Correct answer", "Зөв хариу")}:{" "}
        <b style={{ color: "var(--accent)", fontWeight: 600 }}>
          <MathText text={correct} />
        </b>
      </span>
    </p>
  );
}

// ── 3. After the test ───────────────────────────────────────────────────

export type ReviewState = "right" | "wrong" | "part" | "blank";

export interface ReviewItem {
  key: string;
  label: string;
  topic: string;
  state: ReviewState;
  flagged?: boolean;
  /** Marks, where a question carries several: "4/6". */
  marks?: string;
  render: () => ReactNode;
}

const STATE_COLOR: Record<ReviewState, string> = {
  right: "var(--accent)",
  part: "var(--warn)",
  wrong: "var(--danger)",
  blank: "var(--fg-3)",
};

export function formatDuration(ms: number | null | undefined, mn: boolean): string {
  if (!ms || ms < 0) return "–";
  const min = Math.max(1, Math.round(ms / 60000));
  const h = Math.floor(min / 60);
  const m = min % 60;
  const H = mn ? "ц" : "h";
  const M = mn ? "мин" : "min";
  return h ? `${h} ${H} ${m} ${M}` : `${m} ${M}`;
}

export function TestResults({
  home,
  title,
  kind,
  score,
  durationMs,
  topics,
  review,
  onRetake,
  progressHref,
  children,
  after,
}: {
  home: TestHome;
  title: string;
  kind: string;
  score: { got: number; of: number; /** "≈ 640 / 800", "Grade 6" */ scaled?: string; note?: ReactNode };
  durationMs?: number | null;
  topics: { key: string; label: string; got: number; of: number; href?: string }[];
  review: ReviewItem[];
  onRetake: () => void;
  progressHref: string;
  /** What to study next, between the topics and the questions. */
  children?: ReactNode;
  after?: ReactNode;
}) {
  const { t, mn } = useT();
  const [open, setOpen] = useState<Record<string, boolean>>({});
  const [filter, setFilter] = useState<"all" | "right" | "wrong" | "blank" | "flagged">("all");
  const pct = score.of ? Math.round((100 * score.got) / score.of) : 0;
  const count = (s: (r: ReviewItem) => boolean) => review.filter(s).length;
  const is = {
    all: () => true,
    right: (r: ReviewItem) => r.state === "right",
    wrong: (r: ReviewItem) => r.state === "wrong" || r.state === "part",
    blank: (r: ReviewItem) => r.state === "blank",
    flagged: (r: ReviewItem) => !!r.flagged,
  };
  const filters: [keyof typeof is, string][] = [
    ["all", t("All", "Бүгд")],
    ["right", t("Correct", "Зөв")],
    ["wrong", t("Wrong", "Буруу")],
    ["blank", t("Not answered", "Хариулаагүй")],
    ["flagged", t("Flagged", "Тэмдэглэсэн")],
  ];
  const shown = review.filter(is[filter]);

  return (
    <TestPage>
      <TestHead home={home} title={title} sub={`${t("Results", "Үр дүн")} · ${kind}`} />

      <section className="card-edit p-5 sm:p-6 mt-6" style={{ borderColor: "var(--accent-line)", background: "var(--accent-wash)" }}>
        <div className="flex items-baseline gap-x-4 gap-y-1 flex-wrap">
          <span className="title tabular" style={{ fontSize: 44, lineHeight: 1.1, letterSpacing: "-0.03em" }}>
            {score.got}
            <span style={{ fontSize: 20, color: "var(--fg-2)", fontWeight: 500, letterSpacing: 0 }}> / {score.of}</span>
          </span>
          <span className="tabular text-[17px]" style={{ color: "var(--fg-1)", fontWeight: 600 }}>
            {pct}%
          </span>
          {score.scaled && (
            <span className="tabular text-[17px] sm:ml-auto" style={{ color: "var(--accent)", fontWeight: 600 }}>
              {score.scaled}
            </span>
          )}
        </div>
        {score.note && (
          <p className="text-[13.5px] mt-2 leading-relaxed" style={{ color: "var(--fg-1)" }}>
            {score.note}
          </p>
        )}
      </section>
      <div className="mt-2.5">
        <Tiles
          tiles={[
            { label: t("Correct", "Зөв"), value: count(is.right), color: "var(--accent)" },
            { label: t("Wrong", "Буруу"), value: count(is.wrong), color: "var(--danger)" },
            { label: t("Not answered", "Хариулаагүй"), value: count(is.blank) },
            { label: t("Time", "Хугацаа"), value: formatDuration(durationMs, mn) },
          ]}
        />
      </div>
      <div className="flex flex-wrap gap-2.5 mt-4">
        <button type="button" className="btn btn-primary" style={BTN} onClick={onRetake}>
          {t("Try again", "Дахин бодох")}
        </button>
        <Link href={progressHref} className="btn btn-line" style={BTN}>
          {t("See progress", "Ахиц харах")}
        </Link>
        <Link href={home.href} className="btn btn-line" style={BTN}>
          {t((home.label ?? ALL_TESTS).en, (home.label ?? ALL_TESTS).mn)}
        </Link>
      </div>

      {topics.length > 0 && (
        <section className="mt-9">
          <h2 className="title mb-3" style={{ fontSize: 19 }}>
            {t("By topic", "Сэдвээр")}
          </h2>
          <div className="card-edit px-5 py-4 space-y-3.5">
            {topics.map((x) => {
              const p = x.of ? Math.round((100 * x.got) / x.of) : 0;
              const name = <span style={{ color: "var(--fg)" }}>{x.label}</span>;
              return (
                <div key={x.key}>
                  <div className="flex items-baseline justify-between gap-4 mb-1.5 text-[14.5px]">
                    {x.href ? (
                      <Link href={x.href} className="hover:underline">
                        {name}
                      </Link>
                    ) : (
                      name
                    )}
                    <span className="tabular shrink-0 text-[13.5px]" style={{ color: "var(--fg-2)" }}>
                      {x.got}/{x.of}
                    </span>
                  </div>
                  <div className="h-1 rounded-full overflow-hidden" style={{ background: "var(--bg-3)" }}>
                    <div
                      className="h-full rounded-full"
                      style={{ width: `${p}%`, background: p >= 80 ? "var(--accent)" : p >= 50 ? "var(--warn)" : "var(--danger)" }}
                    />
                  </div>
                </div>
              );
            })}
          </div>
        </section>
      )}

      {children}

      <section className="mt-9">
        <h2 className="title mb-3" style={{ fontSize: 19 }}>
          {t("Every question", "Бодлого бүрээр")}
        </h2>
        <div className="flex flex-wrap gap-1.5 mb-3">
          {filters.map(([key, label]) => (
            <button
              key={key}
              type="button"
              className="btn"
              aria-pressed={filter === key}
              onClick={() => setFilter(key)}
              style={{
                padding: "6px 11px",
                ...(filter === key ? { color: "var(--accent)", borderColor: "var(--accent-line)", background: "var(--accent-wash)" } : {}),
              }}
            >
              {label} <span className="tabular" style={{ opacity: 0.75 }}>{count(is[key])}</span>
            </button>
          ))}
        </div>
        <div className="card-edit overflow-hidden">
          {shown.length === 0 && (
            <p className="px-5 py-4 text-[14px]" style={{ color: "var(--fg-2)" }}>
              {t("None.", "Байхгүй.")}
            </p>
          )}
          {shown.map((r, i) => {
            const isOpen = !!open[r.key];
            const Icon = r.state === "right" ? Check : r.state === "wrong" ? X : Minus;
            return (
              <div key={r.key} style={{ borderTop: i === 0 ? undefined : "1px solid var(--line)" }}>
                <button
                  type="button"
                  aria-expanded={isOpen}
                  className="w-full flex items-center gap-3 px-4 sm:px-5 py-3 text-left"
                  onClick={() => setOpen((o) => ({ ...o, [r.key]: !o[r.key] }))}
                >
                  <span className="tabular text-[14px] min-w-[26px]" style={{ fontWeight: 650 }}>
                    {r.label}
                  </span>
                  <span className="flex-1 min-w-0 truncate text-[14px]" style={{ color: "var(--fg-1)" }}>
                    {r.topic}
                  </span>
                  {r.flagged && <Flag className="w-3.5 h-3.5 shrink-0" fill="currentColor" style={{ color: "var(--warn)" }} />}
                  {r.marks && (
                    <span className="tabular text-[13.5px]" style={{ color: "var(--fg-2)" }}>
                      {r.marks}
                    </span>
                  )}
                  <Icon className="w-4 h-4 shrink-0" style={{ color: STATE_COLOR[r.state] }} />
                  <ChevronDown className="w-4 h-4 shrink-0 transition-transform" style={{ color: "var(--fg-3)", transform: isOpen ? "rotate(180deg)" : "none" }} />
                </button>
                {isOpen && <div className="px-4 sm:px-5 pb-6 pt-1">{r.render()}</div>}
              </div>
            );
          })}
        </div>
      </section>
      {after}
    </TestPage>
  );
}

/** One titled block of advice on the results page. */
export function ResultNote({ title, children }: { title: string; children: ReactNode }) {
  return (
    <section className="mt-9">
      <h2 className="title mb-3" style={{ fontSize: 19 }}>
        {title}
      </h2>
      <div className="card-edit px-5 py-4 text-[14.5px] leading-relaxed" style={{ color: "var(--fg-1)" }}>
        {children}
      </div>
    </section>
  );
}

