"use client";

import { useEffect, type ReactNode } from "react";
import MathText from "@/components/esh/MathText";
import GeoDiagram from "@/components/genmath/interactive/GeoDiagram";
import RatioFigure from "@/components/genmath/interactive/RatioFigure";
import LogoLockup from "@/components/layout/LogoLockup";
import SatReferenceSheet from "@/components/pdf/SatReferenceSheet";
import { LangContext } from "@/lib/lang-context";
import { usesNamedPages } from "@/lib/pdf/named-pages";
import type { Sheet, SheetItem, SheetSection } from "@/lib/pdf/sheet";

// The worksheet itself, sized for A4 and laid out by print CSS
// (lib/pdf/print-css.ts). Four designs share this one tree, switched by
// sheet.style: "sat" (a printed Digital SAT booklet), "ib" (an IB exam paper),
// "esh" (the ЭШ booklet) and "standard" (every other bank and course exam).
//
// Used two ways:
//   - headless Chromium on the server opens it, waits for window.__READY__
//     and prints it to PDF (POST /api/pdf);
//   - the fallback: the student's own browser opens it and we call
//     window.print() once it is ready (autoPrint).
//
// Brand: the logo sits in the top-right corner of page 1 and the address runs
// in every page footer. Deliberately no watermark: a tint behind the maths
// fights the figures, photocopies badly and makes a worksheet look like a
// sample instead of the real thing.

declare global {
  interface Window {
    __READY__?: boolean;
  }
}

const T = {
  mn: {
    name: "Нэр",
    date: "Огноо",
    answer: "Хариу",
    key: "Хариу",
    part: "Хэсэг",
    topic: "Сэдэв",
    questions: "Бодлого",
    questionsRange: (a: string, b: string) => `${a}–${b}-р бодлого`,
    sitePos: (n: string) => `сайтад ${n}`,
    howTo: "Сонгох бодлогод зөв хариултын үсгийг дугуйлж, бусад бодлогын хариуг хүрээнд бичнэ.",
    howToChoose: "Бодлого бүр нэг зөв хариулттай. Үсгийг нь дугуйлна.",
    score: "Оноо",
    topics: "Бодлогуудын сэдэв",
    solutions:
      "Бодлого бүрийн дараах «сайтад» гэсэн дугаараар сайтын нэгжийн хуудаснаас алхам алхмаар бодолт, сануулга, алдааны тайлбарыг олно:",
    solutionsSit: "Энэ тестийг сайт дээр бөглөөд, бодлого бүрийн бодолтыг алхам алхмаар үзээрэй:",
    promoH: "Багштай танхимд суралцвал илүү хурдан ахина.",
    promo: "Mongol Potential Academy · Улаанбаатар, Хан-Уул, Мандала Гарден · 8862 7927",
    minutes: (m: number) => `${m} минут`,
  },
  en: {
    name: "Name",
    date: "Date",
    answer: "Answer",
    key: "Answers",
    part: "Part",
    topic: "Topic",
    questions: "Questions",
    questionsRange: (a: string, b: string) => `Questions ${a}–${b}`,
    sitePos: (n: string) => `site ${n}`,
    howTo: "Where there are choices, circle the letter of the correct one. Write every other answer in its box.",
    howToChoose: "Each question has one correct answer. Circle its letter.",
    score: "Score",
    topics: "Questions by topic",
    solutions:
      "Step-by-step solutions, hints and mistake explanations are on the site: find each problem on the unit page by its “site” number.",
    solutionsSit: "Sit this paper on the site to see a step-by-step solution for every question:",
    promoH: "Learning with a teacher in the room is faster.",
    promo: "Mongol Potential Academy · Ulaanbaatar, Khan-Uul, Mandala Garden · 8862 7927",
    minutes: (m: number) => `${m} minutes`,
  },
} as const;

type Tx = (typeof T)["mn"] | (typeof T)["en"];

// Roughly how wide a string prints, in characters: maths counts its visible
// glyphs (a command such as \frac or \sqrt as one), not its source.
function plainLen(s: string): number {
  return s.replace(/\$([^$]*)\$/g, (_m, tex: string) =>
    tex
      // \sin, \log print as words; \frac, \sqrt, \cdot as about one glyph
      .replace(/\\(sin|cos|tan|cot|log|ln|lim|max|min)\b/g, "www")
      .replace(/\\[a-zA-Z]+/g, "x")
      // a binary operator prints with space on both sides
      .replace(/[+\-=<>]|\\[lg]e\b|\\cup/g, "ooo")
      .replace(/[{}^_\s]/g, ""),
  ).length;
}

function optionColumns(item: SheetItem, maxCols: number, narrow: boolean): number {
  const longest = Math.max(...(item.options ?? []).map((o) => plainLen(o.text)));
  const n = item.options?.length ?? 0;
  if (narrow) {
    // The ЭШ question column: five in a row, or three and two, as in the booklet.
    if ((item.options ?? []).some((o) => o.text.includes("matrix"))) return 3;
    if (longest <= 8 && n <= maxCols) return n;
    if (longest <= 15) return 3;
    if (longest <= 34) return 2;
    return 1;
  }
  if (longest <= 14 && n <= maxCols) return n;
  if (longest <= 34) return 2;
  return 1;
}

function Logo() {
  return (
    <div className="pp-corner">
      <LogoLockup className="pp-logo" markColor="#0a74da" textColor="#111111" />
    </div>
  );
}

function NameLine({ t, score }: { t: Tx; score?: number }) {
  return (
    <div className="pp-name">
      <span>{t.name}:</span>
      <span className="pp-line pp-line-long" />
      <span>{t.date}:</span>
      <span className="pp-line" />
      {score ? (
        <>
          <span>{t.score}:</span>
          <span className="pp-line pp-line-short" />
          <span>/ {score}</span>
        </>
      ) : null}
    </div>
  );
}

function rangeOf(sec: SheetSection): [string, string] {
  return [sec.items[0]?.n ?? "", sec.items[sec.items.length - 1]?.n ?? ""];
}

// ---------------------------------------------------------------------------
// Covers
// ---------------------------------------------------------------------------

// The practice sheet's heading, as on the reference booklets: subject in black,
// topic in blue, one line of facts, then the lines the student fills in.
function Masthead({ sheet, t, nameLine }: { sheet: Sheet; t: Tx; nameLine: boolean }) {
  const items = sheet.sections.flatMap((s) => s.items);
  const choose = items.some((i) => i.options);
  const write = items.some((i) => i.spr);
  return (
    <header className="pp-cover st-cover">
      <Logo />
      <h1 className="pp-h1">{sheet.kicker}</h1>
      <div className="pp-h2">{sheet.title}</div>
      {sheet.subtitle && <p className="st-sub">{sheet.subtitle}</p>}
      <p className="pp-tag">{(sheet.facts ?? [sheet.tagline]).join(" • ")}</p>
      {nameLine && <NameLine t={t} score={sheet.scoreOf} />}
      {/* Practice needs no telling: every problem has its answer box. */}
      {choose && <p className="st-howto">{write ? t.howTo : t.howToChoose}</p>}
    </header>
  );
}

function StandardItem({ item, t }: { item: SheetItem; t: Tx }) {
  // A drawing stands beside its question; a chart needs the full width.
  const beside = !!item.geoFigure || item.figure?.mode === "geo";
  const body = (
    <>
      <p className="pp-statement">
        <MathText text={item.statement} />
      </p>
      {!beside && <Figures item={item} />}
      {item.options && (
        <ol className="pp-options st-options" style={{ gridTemplateColumns: `repeat(${beside ? Math.min(2, optionColumns(item, 4, false)) : optionColumns(item, 4, false)}, minmax(0, 1fr))` }}>
          {item.options.map((o) => (
            <li key={o.label}>
              <b>{o.label}</b>
              <span>
                <MathText text={o.text} />
              </span>
            </li>
          ))}
        </ol>
      )}
    </>
  );
  return (
    <section className="pp-item st-item">
      <span className="pp-num">{item.n}</span>
      <div className="pp-body">
        {beside ? (
          <div className="st-beside">
            <div>{body}</div>
            <Figures item={item} />
          </div>
        ) : (
          body
        )}
        <div className="pp-space" />
        {item.written ? (
          <div className="st-lines">
            <span>{t.answer}:</span>
            <i />
            <i />
          </div>
        ) : item.spr ? (
          <div className="pp-spr">
            <span>{t.answer}:</span>
            <span className="pp-spr-box" />
          </div>
        ) : null}
      </div>
    </section>
  );
}

// The problem bank: number and problem on one line, two columns, no boxes.
// Students work in a notebook, as with a printed booklet. Each column flows on
// its own, so a chart on one side leaves no hole on the other.
function BankSection({ sec }: { sec: SheetSection }) {
  return (
    <>
      {sec.label && (
        <div className="bk-head">
          <h2 className="bk-h">
            {sec.label}
            <span>{sec.title}</span>
          </h2>
          {sec.note && (
            <p className="bk-note">
              <MathText text={sec.note} />
            </p>
          )}
        </div>
      )}
      <div className="bk-cols">
        {sec.items.map((it) => (
          <div className="bk-item" key={it.n}>
            <p className="pp-statement">
              <b className="bk-n">{it.n}.</b> <MathText text={it.statement} />
            </p>
            <Figures item={it} />
          </div>
        ))}
      </div>
    </>
  );
}

function BookletCover({ sheet, t, nameLine }: { sheet: Sheet; t: Tx; nameLine: boolean }) {
  const test = sheet.reference;
  const big = sheet.kicker;
  const blue = sheet.title;
  const multi = sheet.sections.length > 1 || sheet.sections[0]?.label;
  const total = sheet.sections.reduce((s, x) => s + x.items.length, 0);
  return (
    <header className={`pp-cover${test ? " pp-cover-page" : ""}`}>
      <Logo />
      <h1 className="pp-h1">{big}</h1>
      {blue && <div className="pp-h2">{blue}</div>}
      {sheet.tagline && <p className="pp-tag">{sheet.tagline}</p>}
      {nameLine && <NameLine t={t} />}
      {multi && (
        <table className="pp-table">
          <thead>
            {test ? (
              <tr>
                <th>{t.part}</th>
                <th>{t.questions}</th>
                <th>Time</th>
              </tr>
            ) : (
              <tr>
                <th>{t.part}</th>
                <th>{t.topic}</th>
                <th>{t.questions}</th>
              </tr>
            )}
          </thead>
          <tbody>
            {sheet.sections.map((s) => {
              const [a, b] = rangeOf(s);
              return test ? (
                <tr key={s.label}>
                  <td>{s.label}</td>
                  <td className="c">{s.items.length}</td>
                  <td className="c">{s.minutes} minutes</td>
                </tr>
              ) : (
                <tr key={s.label}>
                  <td className="c">{s.label.replace(/^Part /, "").replace(/ хэсэг$/, "")}</td>
                  <td>{s.title || s.label}</td>
                  <td className="c">{a === b ? a : `${a}–${b}`}</td>
                </tr>
              );
            })}
            {test && (
              <tr className="pp-total">
                <td>Total</td>
                <td className="c">{total}</td>
                <td className="c">{sheet.sections.reduce((s, x) => s + (x.minutes ?? 0), 0)} minutes</td>
              </tr>
            )}
          </tbody>
        </table>
      )}
      {test ? <SatTestInstructions sheet={sheet} /> : sheet.sections[0]?.label && <p className="pp-howto">{t.howTo}</p>}
    </header>
  );
}

function SatTestInstructions({ sheet }: { sheet: Sheet }) {
  const m = sheet.sections[0];
  return (
    <>
      <div className="pp-box">
        <div className="pp-box-h">Instructions</div>
        <ul>
          <li>
            There are <b>{sheet.sections.length} modules</b> of <b>{m.items.length} questions</b> each. You have{" "}
            <b>{m.minutes} minutes</b> for each module. Work on one module at a time; when time is called for Module 1,
            stop and do not go back to it.
          </li>
          <li>
            A <b>calculator is allowed on every question</b> (Desmos or another approved calculator).
          </li>
          <li>
            Most questions are <b>multiple choice</b> with four options, A)–D). Exactly one option is correct. Circle it.
          </li>
          <li>
            The other questions are <b>student-produced response</b> (SPR) questions, marked with an answer box. Write your
            answer in the box.
          </li>
          <li>There is no penalty for guessing: answer every question.</li>
          <li>
            On paper nothing adapts: Module 2 is the <b>harder</b> second module.
          </li>
          <li>
            A <b>reference sheet</b> with formulas is on the last page.
          </li>
        </ul>
      </div>
      <div className="pp-box">
        <div className="pp-box-h">Student-produced response (SPR) entry rules</div>
        <ul>
          <li>If you find <b>more than one correct answer</b>, enter only one.</li>
          <li>
            You can enter up to <b>5 characters</b> for a positive answer and up to <b>6 characters</b> (including the
            negative sign) for a negative answer.
          </li>
          <li>If your answer is a <b>fraction</b> that doesn’t fit, enter the decimal equivalent.</li>
          <li>If your answer is a <b>decimal</b> that doesn’t fit, truncate or round it at the fourth digit.</li>
          <li>
            Enter a <b>mixed number</b> such as <MathText text="$3\tfrac{1}{2}$" /> as an improper fraction (7/2) or a
            decimal (3.5).
          </li>
          <li>
            Don’t enter <b>symbols</b> such as a percent sign, comma, or dollar sign.
          </li>
        </ul>
      </div>
    </>
  );
}

// The front page of an IB paper: course, level and paper number in bold, the
// session line, the candidate's boxes, then the instructions. The layout is the
// IB's; the logo, paper code and disclaimer are ours.
function IbCover({ sheet, nameLine, t }: { sheet: Sheet; nameLine: boolean; t: Tx }) {
  const ib = sheet.ib;
  if (!ib) {
    return (
      <header className="ib-cover">
        <Logo />
        <div className="ib-course">{sheet.kicker}</div>
        <div className="ib-course">{sheet.title}</div>
        <div className="ib-meta">{sheet.tagline}</div>
        {nameLine && <NameLine t={t} />}
        <div className="ib-rule" />
      </header>
    );
  }
  const two = sheet.sections.length > 1;
  return (
    <header className="ib-cover pp-cover-page">
      <Logo />
      <div className="ib-course">{ib.course}</div>
      <div className="ib-course">{ib.level}</div>
      <div className="ib-course">{sheet.subtitle}</div>
      <div className="ib-session">
        <div className="ib-meta">
          <div>Practice paper</div>
          <div>{sheet.tagline}</div>
        </div>
        <div className="ib-cand">
          <span>Candidate session number</span>
          <span className="ib-cells">
            {Array.from({ length: 10 }, (_, i) => (
              <span key={i} />
            ))}
          </span>
        </div>
      </div>
      <div className="ib-rule" />
      <div className="ib-instr">
        <div className="ib-instr-h">Instructions to candidates</div>
        <ul>
          <li>Write your session number in the boxes above.</li>
          <li>Do not open this examination paper until instructed to do so.</li>
          <li>
            {ib.calculator
              ? "A graphic display calculator is required for this paper."
              : "You are not permitted access to any calculator for this paper."}
          </li>
          <li>Section A: answer all questions. Answers must be written within the answer boxes provided.</li>
          {two && (
            <li>Section B: answer all questions on separate paper. Please start each question on a new page.</li>
          )}
          <li>
            Unless otherwise stated in the question, all numerical answers should be given exactly or correct to three
            significant figures.
          </li>
          <li>
            A clean copy of the <b>mathematics: {ib.course.replace(/^Mathematics: /, "")} formula booklet</b> is required
            for this paper.
          </li>
          <li>
            The maximum mark for this examination paper is <b>[{ib.totalMarks} marks]</b>.
          </li>
        </ul>
      </div>
      <p className="ib-disclaimer">
        A Mongol Potential practice paper written in the IB examination format. It is not produced or endorsed by the
        International Baccalaureate.
      </p>
    </header>
  );
}

const R = String.raw;

/** The squared plane on the formula page, for rough work. */
function EshPlane() {
  const c = 20;
  const xs = Array.from({ length: 20 }, (_, i) => i - 9);
  const ys = Array.from({ length: 19 }, (_, i) => i - 9);
  const X = (x: number) => (x + 9.7) * c;
  const Y = (y: number) => (9.7 - y) * c;
  const [w, h] = [20.5 * c, 19 * c];
  return (
    <svg className="esh-plane" viewBox={`0 0 ${w} ${h}`} role="img" aria-label="Координатын хавтгай">
      <g stroke="#8a8a8a" strokeWidth={0.5}>
        {xs.map((x) => (
          <line key={x} x1={X(x)} x2={X(x)} y1={0} y2={h} />
        ))}
        {ys.map((y) => (
          <line key={y} x1={0} x2={w} y1={Y(y)} y2={Y(y)} />
        ))}
      </g>
      <g stroke="#111" strokeWidth={1.1} fill="none">
        <path d={`M0 ${Y(0)}H${w - 1}m-5 -3l5 3l-5 3`} />
        <path d={`M${X(0)} ${h}V1m-3 5l3 -5l3 5`} />
      </g>
      <g fontSize={8.5} fill="#111">
        {xs.filter((x) => x).map((x) => (
          <text key={x} x={X(x)} y={Y(0) + 9.5} textAnchor="middle">
            {x}
          </text>
        ))}
        {ys.filter((y) => y).map((y) => (
          <text key={y} x={X(0) + (y > 0 ? 2 : -2)} y={Y(y) + 3} textAnchor={y > 0 ? "start" : "end"}>
            {y}
          </text>
        ))}
        <text x={X(0) - 3} y={Y(0) + 9.5} textAnchor="end">
          0
        </text>
        <text x={w - 5} y={Y(0) + 11} textAnchor="middle" fontStyle="italic">
          x
        </text>
        <text x={X(0) + 6} y={8} fontStyle="italic">
          y
        </text>
      </g>
    </svg>
  );
}

const ESH_FORMULAS: { text: string; table?: boolean; lines?: string[] }[] = [
  {
    text: "$X$ дискрет санамсаргүй хувьсагчийн магадлалын тархалтын хүснэгт нь",
    table: true,
    lines: [
      "бол $p_1 + p_2 + \\cdots + p_n = 1$,",
      "математик дундаж нь $E(X) = x_1 \\cdot p_1 + x_2 \\cdot p_2 + \\cdots + x_n \\cdot p_n$,",
      "дисперс нь $Var(X) = E(X^2) - (E(X))^2$ байна. Энд",
      "$$E(X^2) = x_1^2 \\cdot p_1 + x_2^2 \\cdot p_2 + \\cdots + x_n^2 \\cdot p_n$$",
    ],
  },
  { text: R`Хоёр векторын хоорондох өнцөг $\alpha$ бол скаляр үржвэр: $\vec{a} \cdot \vec{b} = |\vec{a}||\vec{b}|\cos\alpha$.` },
  {
    text: R`$f(x) = ax^2 + bx + c$ парабол ба $L$ шулуун $\alpha, \beta$ абсцисстай цэгүүдэд огтлолцдог бол эдгээрээр хашигдсан дүрсийн талбай $S = \dfrac{|a|(\beta - \alpha)^3}{6}$ байна. (Энд $\alpha < \beta$)`,
  },
  {
    text: R`Бүтэн магадлалын томьёо: $A \subseteq B_1 \cup B_2 \cup \ldots \cup B_n$ ба $B_i \cap B_j = \varnothing,\ i \neq j$ бол`,
    lines: [R`$$P(A) = P(A|B_1) \cdot P(B_1) + P(A|B_2) \cdot P(B_2) + \cdots + P(A|B_n) \cdot P(B_n)$$`],
  },
  { text: "Байесын томьёо:", lines: [R`$$P(B_i|A) = \dfrac{P(A|B_i) \cdot P(B_i)}{P(A)}$$`] },
];

/** Page 1 of the ЭШ booklet: the formula list and a coordinate plane. */
function EshFormulas() {
  return (
    <header className="esh-cover pp-cover-page">
      <h2 className="esh-h">Даалгаварт хэрэглэгдэх зарим томьёо</h2>
      <ol className="esh-formulas">
        {ESH_FORMULAS.map((f) => (
          <li key={f.text}>
            <MathText text={f.text} />
            {f.table && (
              <table>
                <tbody>
                  {[
                    ["x", "x_1", "x_2", R`\cdots`, "x_n"],
                    ["P(X = x)", "p_1", "p_2", R`\cdots`, "p_n"],
                  ].map((row) => (
                    <tr key={row[0]}>
                      {row.map((c, i) => (
                        <td key={i}>
                          <MathText text={`$${c}$`} />
                        </td>
                      ))}
                    </tr>
                  ))}
                </tbody>
              </table>
            )}
            {f.lines?.map((l) => (
              <div key={l}>
                <MathText text={l} />
              </div>
            ))}
          </li>
        ))}
      </ol>
      <p className="esh-plane-h">Шаардлагатай бол координатын хавтгайг ашиглаарай.</p>
      <EshPlane />
      <p className="esh-luck">Эрхэм шалгуулагч танд амжилт хүсье!</p>
      <p className="esh-own">Mongol Potential-ийн дасгалын хуудас. Боловсролын үнэлгээний төвийн албан ёсны хэвлэл биш. Шалгалтын хугацаа 100 минут.</p>
    </header>
  );
}

// ---------------------------------------------------------------------------
// Sections and items
// ---------------------------------------------------------------------------

function Figures({ item }: { item: SheetItem }) {
  return (
    <>
      {item.image && (
        // eslint-disable-next-line @next/next/no-img-element
        <img className="pp-img" src={item.image.src} alt={item.image.alt} width={item.image.width} height={item.image.height} />
      )}
      {item.geoFigure && (
        <div className="pp-fig">
          <GeoDiagram spec={item.geoFigure} />
        </div>
      )}
      {item.figure && (
        <div className="pp-fig">
          <RatioFigure figure={item.figure} />
        </div>
      )}
    </>
  );
}

function Options({ item, sep, maxCols, narrow = false }: { item: SheetItem; sep: string; maxCols: number; narrow?: boolean }) {
  if (!item.options) return null;
  const cols = optionColumns(item, maxCols, narrow);
  return (
    <ol className="pp-options" style={{
        gridTemplateColumns: narrow && cols > 3 ? `repeat(${cols}, auto)` : `repeat(${cols}, minmax(0, 1fr))`,
        justifyContent: narrow && cols > 3 ? "space-between" : undefined,
      }}>
      {item.options.map((o) => (
        <li key={o.label}>
          <b>
            {o.label}
            {sep}
          </b>{" "}
          <span>
            <MathText text={o.text} />
          </span>
        </li>
      ))}
    </ol>
  );
}

function BookletItem({ item, t }: { item: SheetItem; t: Tx }) {
  return (
    <section className="pp-item">
      <span className="pp-num">{item.n}</span>
      <div className="pp-body">
        {item.context && (
          <p className="pp-context">
            <MathText text={item.context} />
          </p>
        )}
        {item.statement && (
          <p className="pp-statement">
            <MathText text={item.statement} />
          </p>
        )}
        <Figures item={item} />
        <Options item={item} sep="" maxCols={4} />
        {/* Working space sits between the question and the answer box, so
            the answer is written below the working, not above it. */}
        <div className="pp-space" />
        {item.spr && (
          <div className="pp-spr">
            <span>{t.answer}:</span>
            <span className="pp-spr-box" />
          </div>
        )}
      </div>
    </section>
  );
}

function EshHeading({ item }: { item?: SheetItem }) {
  return item?.heading ? <h3 className="esh-group">{item.heading}</h3> : null;
}

/** Section 1: the question in the left column; its figure and the working
 *  space stand beside it. */
function EshItem({ item }: { item: SheetItem }) {
  return (
    <div className="pp-item esh-item">
      <EshHeading item={item} />
      <div className="esh-row">
        <span className="esh-n">{item.n}.</span>
        <div className="esh-q">
          <p className="pp-statement">
            <MathText text={item.statement} />
          </p>
          <Options item={item} sep="." maxCols={5} narrow />
          <div className="pp-space" />
        </div>
        <Figures item={item} />
      </div>
    </div>
  );
}

/** Section 2: one problem with its numbered steps, points at the right. */
function EshProblem({ steps }: { steps: SheetItem[] }) {
  const [first] = steps;
  const figure = !!(first.image || first.figure || first.geoFigure);
  return (
    <div className="pp-item esh-problem">
      <EshHeading item={first} />
      <div className="esh-stem">
        <b>{first.n.split(".").slice(0, 2).join(".")}.</b>
        <span>{first.context && <MathText text={first.context} />}</span>
      </div>
      <div className={`esh-steps${figure ? " esh-has-fig" : ""}`}>
        <div>
          {steps.map((s) => (
            <div key={s.n} className="esh-step">
              <span>({s.n.split(".").pop()})</span>
              <div>
                <MathText text={s.statement} />
              </div>
              {s.points ? <span className="esh-pts">({s.points} оноо)</span> : null}
            </div>
          ))}
        </div>
        <Figures item={first} />
      </div>
      <div className="esh-work" />
    </div>
  );
}

function eshProblems(items: SheetItem[]): SheetItem[][] {
  const out: SheetItem[][] = [];
  const key = (i: SheetItem) => i.n.split(".").slice(0, 2).join(".");
  for (const it of items) {
    const last = out[out.length - 1];
    if (last && key(last[0]) === key(it)) last.push(it);
    else out.push([it]);
  }
  return out;
}

const DOTTED = Array.from({ length: 36 }, (_, i) => i);

/** An IB answer box: dotted lines inside a frame. In a full paper the box
 *  takes the rest of its page (fitIbBoxes), as in the real booklet. */
function IbBox({ lines, fill }: { lines: number; fill?: boolean }) {
  return (
    <div className="ib-box" data-fill={fill ? "" : undefined} style={{ height: `${lines * IB_LINE + 4}mm` }}>
      {DOTTED.map((i) => (
        <div key={i} />
      ))}
    </div>
  );
}

const IB_LINE = 8.4;
/** Printable height of an A4 page inside the IB margins, less a hair. */
const IB_PAGE = 297 - 22 - 20 - 3;

function fitIbBoxes(root: ParentNode) {
  root.querySelectorAll<HTMLElement>(".ib-box[data-fill]").forEach((box) => {
    const page = box.closest<HTMLElement>(".pp-keep") ?? box.closest<HTMLElement>(".ib-item");
    if (!page) return;
    const mm = 96 / 25.4;
    const used = (page.getBoundingClientRect().height - box.getBoundingClientRect().height) / mm;
    const lines = Math.min(DOTTED.length, Math.floor((IB_PAGE - used - 4) / IB_LINE));
    if (lines >= 5) box.style.height = `${lines * IB_LINE + 4}mm`;
  });
}

/** Printable height of an A4 page inside the bank's margins, less a hair. */
const BANK_PAGE = ((297 - 20 - 18 - 2) * 96) / 25.4;

/**
 * Two columns of about the same height on every page. Left alone, the browser
 * balances a part only where it fits on one page: after a page break it fills
 * the left column and leaves the right one empty, and a forced column break
 * makes it leave the rest of the page empty. So each page's share of a part
 * gets its own pair of plain columns here. Reading order stays down the left
 * column, then down the right. The CSS columns remain as the fallback.
 */
function fitBankColumns(root: ParentNode) {
  const sheet = root.querySelector<HTMLElement>(".pp-bank");
  if (!sheet || sheet.querySelector(".bk-fitted")) return;
  const h = (e: Element) => e.getBoundingClientRect().height;
  const sum = (a: number[]) => a.reduce((s, x) => s + x, 0);
  /** The split of `hs` with the lowest taller column. */
  const balance = (hs: number[]) => {
    let best = { at: hs.length, height: sum(hs) };
    for (let k = 1; k < hs.length; k++) {
      const height = Math.max(sum(hs.slice(0, k)), sum(hs.slice(k)));
      if (height < best.height) best = { at: k, height };
    }
    return best;
  };

  // A table wider than its column is set smaller, or it runs into the next one.
  sheet.querySelectorAll<HTMLElement>(".bk-cols > * .text-table").forEach((table) => {
    const item = table.closest<HTMLElement>(".bk-cols > *");
    if (!item) return;
    const [w, room] = [table.scrollWidth, item.clientWidth];
    if (w > room) table.style.setProperty("zoom", String(Math.floor((room / w) * 100) / 100));
  });

  /** Where every page and column starts, at the sizes now on screen. */
  const plan = () => {
    let y = 0;
    let pages = 1;
    let above = sheet.getBoundingClientRect().top + parseFloat(getComputedStyle(sheet).paddingTop);
    const parts = Array.from(sheet.querySelectorAll<HTMLElement>(".bk-cols")).map((cols) => {
      const box = cols.getBoundingClientRect();
      const head = box.top - above;
      above = box.bottom;
      const items = Array.from(cols.children) as HTMLElement[];
      const hs = items.map(h);
      // A part whose first problems do not fit starts on a new page.
      const newPage = y > 0 && y + head + Math.max(...hs.slice(0, 2)) > BANK_PAGE;
      if (newPage) {
        pages++;
        y = 0;
      }
      y += head;
      const rows: HTMLElement[][][] = [];
      for (let from = 0; from < items.length; ) {
        const rest = hs.slice(from);
        // As many problems as this page can take in two level columns.
        let n = rest.length;
        let b = balance(rest);
        while (n > 1 && b.height > BANK_PAGE - y) b = balance(rest.slice(0, --n));
        const share = items.slice(from, from + n);
        rows.push([share.slice(0, b.at), share.slice(b.at)]);
        from += n;
        if (from < items.length) pages++;
        y = from < items.length ? 0 : y + b.height;
      }
      return { cols, newPage, rows };
    });
    return { parts, pages };
  };

  // A little tighter when that saves a page: no sheet of paper for one problem.
  let best = plan();
  sheet.classList.add("bk-tight");
  const tight = plan();
  if (tight.pages < best.pages) best = tight;
  else sheet.classList.remove("bk-tight");

  best.parts.forEach(({ cols, newPage, rows }) => {
    if (newPage) (cols.closest<HTMLElement>(".pp-sec") ?? cols).style.breakBefore = "page";
    cols.classList.add("bk-fitted");
    rows.forEach((columns, i) => {
      const row = document.createElement("div");
      row.className = "bk-row";
      if (i > 0) row.style.breakBefore = "page";
      columns.forEach((list) => {
        const col = document.createElement("div");
        col.append(...list);
        row.append(col);
      });
      cols.append(row);
    });
  });

  // The answers and the box under them share one page where they can.
  const key = sheet.querySelector<HTMLElement>(".pp-key");
  if (key && h(key) > BANK_PAGE) {
    key.classList.add("bk-key-tight");
    if (h(key) > BANK_PAGE) key.classList.remove("bk-key-tight");
  }
}

function IbItem({ item, paper, section }: { item: SheetItem; paper: boolean; section: string }) {
  const boxed = !paper || section === "Section A";
  return (
    <section className={`pp-item ib-item${paper && boxed ? " ib-own-page" : ""}${item.marks ? "" : " ib-plain"}`}>
      <div className="ib-qhead">
        <b>{item.n}.</b>
        {item.marks ? <span className="ib-max">[Maximum mark: {item.marks}]</span> : null}
      </div>
      <div className="ib-qbody">
        {item.context && (
          <p className="pp-context">
            <MathText text={item.context} />
          </p>
        )}
        {item.statement && (
          <p className="pp-statement">
            <MathText text={item.statement} />
          </p>
        )}
        <Figures item={item} />
        {item.parts?.map((p) => (
          <div className="ib-part" key={p.label}>
            <span className="ib-pl">({p.label.replace(".", ") (")})</span>
            <div className="ib-pb">
              <MathText text={p.body} />
            </div>
            <span className="ib-pm">[{p.marks}]</span>
          </div>
        ))}
      </div>
      {boxed && <IbBox lines={item.marks ? Math.max(8, item.marks * 2) : 4} fill={paper} />}
    </section>
  );
}

function SectionBanner({ sheet, sec, t }: { sheet: Sheet; sec: SheetSection; t: Tx }) {
  if (!sec.label) return null;
  const [a, b] = rangeOf(sec);
  if (sheet.style === "ib") {
    return (
      <div className="ib-sec">
        {sheet.ib &&
          (sec.label === "Section A" ? (
            <p className="ib-note">
              Full marks are not necessarily awarded for a correct answer with no working. Answers must be supported by
              working and/or explanations. Solutions found from a graphic display calculator should be supported by
              suitable working. For example, if graphs are used to find a solution, you should sketch these as part of
              your answer. Where an answer is incorrect, some marks may be given for a correct method, provided this is
              shown by written working. You are therefore advised to show all working.
            </p>
          ) : (
            <p className="ib-stopbox">
              Do <b>not</b> write solutions on this page.
            </p>
          ))}
        <h2>{sec.label}</h2>
        {sec.note && (
          <p>
            <MathText text={sec.note} />
          </p>
        )}
      </div>
    );
  }
  if (sheet.style === "esh") {
    return (
      <div className="esh-sec">
        <h2>
          {sec.label}. {sec.title}
        </h2>
        {sec.note && (
          <p>
            <b>Санамж:</b> {sec.note}
          </p>
        )}
      </div>
    );
  }
  if (sec.minutes && sheet.reference) {
    return (
      <div className="pp-module">
        <h2>
          {sec.label} — {sec.items.length} Questions — {sec.minutes} minutes
        </h2>
        {sec.note && (
          <p>
            <MathText text={sec.note} />
          </p>
        )}
      </div>
    );
  }
  const banner = (
    <h2 className="pp-banner">
      <span>
        {sec.label}
        {sec.title && (
          <>
            <span className="pp-bar">|</span>
            {sec.title}
          </>
        )}
      </span>
      <span className="pp-banner-r">{a === b ? "" : t.questionsRange(a, b)}</span>
    </h2>
  );
  return sec.note ? (
    <>
      {banner}
      <p className="pp-part-note">
        <MathText text={sec.note} />
      </p>
    </>
  ) : (
    banner
  );
}

// ---------------------------------------------------------------------------
// After the questions: ЭШ answer sheet, answer key, reference
// ---------------------------------------------------------------------------

function EshAnswerSheet({ sheet, nameLine }: { sheet: Sheet; nameLine: boolean }) {
  const p1 = sheet.sections[0]?.items ?? [];
  const p2 = sheet.sections[1]?.items ?? [];
  const third = Math.ceil(p1.length / 3);
  const cols = [p1.slice(0, third), p1.slice(third, 2 * third), p1.slice(2 * third)];
  const letters = p1[0]?.options?.map((o) => o.label) ?? ["A", "B", "C", "D", "E"];
  return (
    <section className="esh-sheet">
      <h2 className="pp-key-h">Хариултын хуудас</h2>
      {nameLine && (
        <div className="esh-id">
          <span>Овог, нэр:</span>
          <span className="pp-line pp-line-long" />
          <span>Бүртгэлийн дугаар:</span>
          <span className="ib-cells">
            {Array.from({ length: 9 }, (_, i) => (
              <span key={i} />
            ))}
          </span>
        </div>
      )}
      <div className="esh-sheet-h">1-р хэсэг</div>
      <div className="esh-grid">
        {cols.map((col, ci) => (
          <table key={ci}>
            <tbody>
              {col.map((it) => (
                <tr key={it.n}>
                  <td className="esh-gn">{it.n}</td>
                  {letters.map((l) => (
                    <td key={l}>
                      <span className="esh-bub">{l}</span>
                    </td>
                  ))}
                </tr>
              ))}
            </tbody>
          </table>
        ))}
      </div>
      {p2.length > 0 && (
        <>
          <div className="esh-sheet-h">2-р хэсэг</div>
          <div className="esh-slots">
            {p2.map((it) => (
              <div key={it.n} className="esh-slot-row">
                <b>{it.n}</b>
                {(it.slots ?? []).map((s) => (
                  <span key={s} className="esh-slot">
                    <i>{s}</i>
                    {s.replace(/[^a-z]/gi, "").split("").map((c) => (
                      <span key={c} className="esh-cell" />
                    ))}
                  </span>
                ))}
              </div>
            ))}
          </div>
        </>
      )}
    </section>
  );
}

function AnswerKey({ sheet, t, solutionsUrl, qrSvg }: { sheet: Sheet; t: Tx; solutionsUrl: string; qrSvg: string }) {
  // The standard sheet numbers straight through its parts, so its key is one list.
  const plain = sheet.style === "standard" || sheet.style === "bank";
  const sections = sheet.style === "standard" ? [{ label: "", title: "", items: sheet.sections.flatMap((x) => x.items) }] : sheet.sections;
  return (
    <section className="pp-key">
      <h2 className="pp-key-h">{t.key}</h2>
      {plain && (
        <p className="st-key-of">{[sheet.kicker, sheet.title, ...(sheet.facts ?? []).slice(1)].join(" · ")}</p>
      )}
      <div className="pp-key-all">
      {sections.map((sec, si) => {
        const heading = sec.label ? (
          <div className="pp-key-sh">
            {sec.label}
            {sec.title ? ` · ${sec.title}` : ""}
          </div>
        ) : null;
        return (
        <div key={si} className="pp-key-sec">
          {sheet.style !== "bank" && heading}
          {sheet.style === "esh" && sec.items.every((i) => i.options) ? (
            <div className="esh-keygrid">
              {sec.items.map((it) => (
                <span key={it.n}>
                  <b>{it.n}</b> {it.answer.split(")")[0]}
                </span>
              ))}
            </div>
          ) : (
            <ol className={`pp-key-list${sheet.style === "ib" && sheet.ib ? " one" : ""}`}>
              {sec.items.map((it, i) => (
                <li key={it.n}>
                  {/* In the bank's narrow columns a part's name travels with its first answer. */}
                  {i === 0 && sheet.style === "bank" && heading}
                  <b className="pp-key-n">{it.n}</b>
                  <span>
                    <MathText text={it.answer} />
                    {it.spr && sheet.style === "sat" ? <span className="pp-tagspr"> (SPR)</span> : null}
                    {it.sitePos ? <span className="pp-site"> · {t.sitePos(it.sitePos)}</span> : null}
                  </span>
                </li>
              ))}
            </ol>
          )}
        </div>
        );
      })}
      </div>
      {sheet.topics && (
        <div className="st-topics">
          <h3>{t.topics}</h3>
          <ul>
            {sheet.topics.map((x) => (
              <li key={x.path}>
                <span>{x.title}</span>
                <b>{x.items.join(", ")}</b>
              </li>
            ))}
          </ul>
        </div>
      )}
      <div className="pp-solutions">
        <div className="pp-qr" dangerouslySetInnerHTML={{ __html: qrSvg }} />
        <div>
          <p>{sheet.solutionsMode === "sit" ? t.solutionsSit : t.solutions}</p>
          <p className="pp-url">{solutionsUrl.replace(/^https?:\/\//, "")}</p>
          <Promo t={t} />
        </div>
      </div>
    </section>
  );
}

// The in-person centre, one line: inside the answer-key box, or closing the
// sheet when there is no key. Never on a page of its own.
function Promo({ t }: { t: Tx }) {
  return (
    <p className="pp-promo">
      <b>{t.promoH}</b> {t.promo} · mongolpotential.com/academy
    </p>
  );
}

function Wrap({ named, name, children, className }: { named: boolean; name: string; children: ReactNode; className?: string }) {
  return (
    <div className={className} style={named ? { page: name } : undefined}>
      {children}
    </div>
  );
}

export default function PrintSheet({
  sheet,
  answers,
  space,
  nameLine,
  solutionsUrl,
  qrSvg,
  autoPrint,
}: {
  sheet: Sheet;
  answers: boolean;
  space: boolean;
  nameLine: boolean;
  solutionsUrl: string;
  qrSvg: string;
  autoPrint: boolean;
}) {
  const t = T[sheet.lang];
  const named = usesNamedPages(sheet);

  useEffect(() => {
    let cancelled = false;
    (async () => {
      try {
        // Fonts and figures, but never forever: a stalled image must not
        // hold the server render until its time limit (seen once in the
        // full-corpus check, Dec 2026). After 8 s the sheet prints as is.
        await Promise.race([
          (async () => {
            await document.fonts.ready;
            await Promise.all(
              Array.from(document.images).map((img) =>
                img.complete ? Promise.resolve() : img.decode().catch(() => undefined),
              ),
            );
          })(),
          new Promise((r) => setTimeout(r, 8000)),
        ]);
      } catch {
        // A missing image must not block the sheet; it prints without it.
      }
      fitIbBoxes(document);
      fitBankColumns(document);
      await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r)));
      if (cancelled) return;
      window.__READY__ = true;
      document.documentElement.dataset.printReady = "1";
      if (autoPrint) window.print();
    })();
    return () => {
      cancelled = true;
    };
  }, [autoPrint]);

  const cover =
    sheet.style === "ib" ? (
      <IbCover sheet={sheet} nameLine={nameLine} t={t} />
    ) : sheet.style === "esh" ? (
      <EshFormulas />
    ) : sheet.style === "standard" || sheet.style === "bank" ? (
      <Masthead sheet={sheet} t={t} nameLine={nameLine} />
    ) : (
      <BookletCover sheet={sheet} t={t} nameLine={nameLine} />
    );

  return (
    <LangContext.Provider value={{ lang: sheet.lang, setLang: () => {} }}>
      <div className={`mp-print pp-${sheet.style}${space ? " pp-with-space" : ""}`}>
        {cover}

        {sheet.sections.map((sec, si) => (
          <Wrap key={si} named={named} name={`s${si}`} className={`pp-sec${si > 0 && named ? " pp-newpage" : ""}`}>
            {(() => {
              const render = (item: SheetItem, i: number) =>
                sheet.style === "standard" ? (
                  <StandardItem key={`${item.n}-${i}`} item={item} t={t} />
                ) : sheet.style === "ib" ? (
                  <IbItem key={`${item.n}-${i}`} item={item} paper={!!sheet.ib} section={sec.label} />
                ) : (
                  <BookletItem key={`${item.n}-${i}`} item={item} t={t} />
                );
              const banner = <SectionBanner sheet={sheet} sec={sec} t={t} />;
              const stop = sec.stop ? (
                <div className="pp-stop">
                  <b>STOP</b>
                  <p>
                    If you finish before time is called, you may check your work on this module only.
                    <br />
                    Do not turn to any other module.
                  </p>
                </div>
              ) : null;
              const closing = !answers && si === sheet.sections.length - 1 ? (
                <aside className="pp-promo-end">
                  <Promo t={t} />
                </aside>
              ) : null;
              if (sheet.style === "bank") {
                return (
                  <>
                    <BankSection sec={sec} />
                    {closing}
                  </>
                );
              }
              if (sheet.style === "esh") {
                return (
                  <>
                    {banner}
                    {sec.items.some((i) => i.options)
                      ? sec.items.map((it) => <EshItem key={it.n} item={it} />)
                      : eshProblems(sec.items).map((g) => <EshProblem key={g[0].n} steps={g} />)}
                    {closing}
                  </>
                );
              }
              // A heading never ends a page alone: it travels with the first
              // question. The STOP box and the closing line travel with the
              // last one, so neither lands on a page of its own.
              const items = sec.items.map(render);
              const last = items.length - 1;
              return (
                <div className="pp-sec-items">
                  <div className="pp-keep">
                    {banner}
                    {items[0]}
                    {last === 0 && stop}
                    {last === 0 && closing}
                  </div>
                  {items.slice(1, Math.max(1, last))}
                  {last > 0 && (
                    <div className="pp-keep">
                      {items[last]}
                      {stop}
                      {closing}
                    </div>
                  )}
                </div>
              );
            })()}
          </Wrap>
        ))}

        {sheet.style === "esh" && (
          <Wrap named={named} name="sheet" className="pp-newpage">
            <EshAnswerSheet sheet={sheet} nameLine={nameLine} />
          </Wrap>
        )}

        {sheet.reference && (
          <Wrap named={named} name="ref" className="pp-newpage">
            <SatReferenceSheet />
          </Wrap>
        )}

        {answers && (
          <Wrap named={named} name="key" className="pp-newpage">
            <AnswerKey sheet={sheet} t={t} solutionsUrl={solutionsUrl} qrSvg={qrSvg} />
          </Wrap>
        )}

      </div>
    </LangContext.Provider>
  );
}
