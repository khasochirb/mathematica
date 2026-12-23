"use client";

import { useEffect, type ReactNode } from "react";
import MathText from "@/components/esh/MathText";
import GeoDiagram from "@/components/genmath/interactive/GeoDiagram";
import RatioFigure from "@/components/genmath/interactive/RatioFigure";
import LogoLockup from "@/components/layout/LogoLockup";
import SatReferenceSheet from "@/components/pdf/SatReferenceSheet";
import { LangContext } from "@/lib/lang-context";
import { type Sheet, type SheetItem, type SheetSection, usesNamedPages } from "@/lib/pdf/sheet";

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
    sitePos: (n: number) => `сайтад №${n}`,
    howTo: "Сонгох бодлогод зөв хариултын үсгийг дугуйлж, бусад бодлогын хариуг зураас дээр бичнэ.",
    howToWrite: "Бодлого бүрийн хариуг зураас дээр бичнэ.",
    howToChoose: "Бодлого бүр нэг зөв хариулттай. Үсгийг нь дугуйлна.",
    score: "Оноо",
    topics: "Бодлогуудын сэдэв",
    solutions:
      "Бодлого бүрийн дараах «сайтад №» гэсэн дугаараар сайтын нэгжийн хуудаснаас алхам алхмаар бодолт, сануулга, алдааны тайлбарыг олно:",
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
    sitePos: (n: number) => `site #${n}`,
    howTo: "Where there are choices, circle the letter of the correct one. Write every other answer on the answer line.",
    howToWrite: "Write each answer on the answer line.",
    howToChoose: "Each question has one correct answer. Circle its letter.",
    score: "Score",
    topics: "Questions by topic",
    solutions:
      "Step-by-step solutions, hints and mistake explanations are on the site: find each problem on the unit page by its “site #”.",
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
    // A column of a two-column page: five options fit on one line only when short.
    if (longest <= 5 && n <= maxCols) return n;
    if (longest <= 9) return 3;
    if (longest <= 18) return 2;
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

function NameLine({ t }: { t: Tx }) {
  return (
    <div className="pp-name">
      <span>{t.name}:</span>
      <span className="pp-line pp-line-long" />
      <span>{t.date}:</span>
      <span className="pp-line" />
    </div>
  );
}

function rangeOf(sec: SheetSection): [string, string] {
  return [sec.items[0]?.n ?? "", sec.items[sec.items.length - 1]?.n ?? ""];
}

// ---------------------------------------------------------------------------
// Covers
// ---------------------------------------------------------------------------

// The standard sheet's masthead: subject, title and logo on one line of sight,
// then a single quiet row for the student to fill in.
function Masthead({ sheet, t, nameLine }: { sheet: Sheet; t: Tx; nameLine: boolean }) {
  const items = sheet.sections.flatMap((s) => s.items);
  const choose = items.some((i) => i.options);
  const write = items.some((i) => i.spr);
  return (
    <header className="pp-cover mh">
      <div className="mh-top">
        <div className="mh-text">
          <div className="mh-kicker">{sheet.kicker}</div>
          <h1 className="mh-title">{sheet.title}</h1>
          {sheet.subtitle && <p className="mh-sub">{sheet.subtitle}</p>}
        </div>
        <LogoLockup className="mh-logo" markColor="#0a74da" textColor="#0f2747" />
      </div>
      <div className="mh-facts">
        {(sheet.facts ?? [sheet.tagline]).map((f) => (
          <span key={f}>{f}</span>
        ))}
      </div>
      {(nameLine || sheet.scoreOf) && (
        <div className="mh-fill">
          {nameLine && (
            <>
              <span>{t.name}</span>
              <i className="long" />
              <span>{t.date}</span>
              <i />
            </>
          )}
          {sheet.scoreOf ? (
            <>
              <span>{t.score}</span>
              <i className="short" />
              <span className="mh-of">/ {sheet.scoreOf}</span>
            </>
          ) : null}
        </div>
      )}
      <p className="mh-howto">{choose && write ? t.howTo : choose ? t.howToChoose : t.howToWrite}</p>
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
      <span className="st-num">{item.n}</span>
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
            <span>{t.answer}</span>
            <i />
            <i />
          </div>
        ) : item.spr ? (
          <div className="st-answer">
            <span>{t.answer}</span>
            <i />
          </div>
        ) : null}
      </div>
    </section>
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

function IbCover({ sheet, nameLine, t }: { sheet: Sheet; nameLine: boolean; t: Tx }) {
  const ib = sheet.ib;
  return (
    <header className={`ib-cover${ib ? " pp-cover-page" : ""}`}>
      <Logo />
      <div className="ib-course">{sheet.kicker}</div>
      <div className="ib-level">{sheet.title}</div>
      <div className="ib-paper">{sheet.subtitle}</div>
      <div className="ib-rule" />
      {ib ? (
        <>
          <div className="ib-meta">
            <div>Practice paper</div>
            <div>{sheet.tagline}</div>
          </div>
          <div className="ib-cand">
            <span>Candidate session number</span>
            <span className="ib-cells">
              {Array.from({ length: 12 }, (_, i) => (
                <span key={i} />
              ))}
            </span>
          </div>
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
              <li>Section A: answer all questions. Answers must be written within the answer space provided.</li>
              {sheet.sections.length > 1 && (
                <li>Section B: answer all questions on separate paper. Start each question on a new page.</li>
              )}
              <li>
                Unless otherwise stated in the question, all numerical answers should be given exactly or correct to
                three significant figures.
              </li>
              <li>A clean copy of the mathematics formula booklet is required for this paper.</li>
              <li>
                The maximum mark for this examination paper is <b>[{ib.totalMarks} marks]</b>.
              </li>
            </ul>
          </div>
          <p className="ib-disclaimer">
            A Mongol Potential practice paper written in the IB examination format. It is not produced or endorsed by the
            International Baccalaureate.
          </p>
        </>
      ) : (
        <>
          <div className="ib-meta">{sheet.tagline}</div>
          {nameLine && <NameLine t={t} />}
        </>
      )}
    </header>
  );
}

function EshCover({ sheet, nameLine }: { sheet: Sheet; nameLine: boolean }) {
  const p1 = sheet.sections[0];
  const p2 = sheet.sections[1];
  const pts = (s?: SheetSection) => (s ? s.items.reduce((a, i) => a + (i.points ?? 0), 0) : 0);
  return (
    <header className="esh-cover pp-cover-page">
      <Logo />
      <div className="esh-band">{sheet.kicker.toUpperCase()}</div>
      <h1 className="esh-subject">{sheet.title.toUpperCase()}</h1>
      <div className="esh-variant">{sheet.subtitle}</div>
      {nameLine && (
        <div className="esh-id">
          <div className="esh-id-row">
            <span>Овог, нэр:</span>
            <span className="pp-line pp-line-long" />
          </div>
          <div className="esh-id-row">
            <span>Бүртгэлийн дугаар:</span>
            <span className="ib-cells">
              {Array.from({ length: 9 }, (_, i) => (
                <span key={i} />
              ))}
            </span>
          </div>
        </div>
      )}
      <div className="esh-instr">
        <div className="esh-instr-h">Шалгуулагчид өгөх заавар</div>
        <ol>
          <li>Шалгалтын хугацаа 100 минут.</li>
          <li>
            I хэсэг {p1.items.length} сонгох даалгавартай ({pts(p1)} оноо). Даалгавар бүр A, B, C, D, E гэсэн таван
            хариултын нэг л зөвтэй. Зөв хариултын үсгийг хариултын хуудсанд будна.
          </li>
          {p2 && (
            <li>
              II хэсэг {new Set(p2.items.map((i) => i.n.split(".").slice(0, 2).join("."))).size} бодлоготой ({pts(p2)} оноо). Хүрээтэй нүд
              бүрт нэг цифр эсвэл тэмдэг бичнэ.
            </li>
          )}
          <li>Тооны машин, гар утас ашиглахгүй.</li>
          <li>Ноорог хийхдээ даалгаврын хуудсыг ашиглаж болно.</li>
        </ol>
      </div>
      <p className="ib-disclaimer">
        Mongol Potential-ийн дасгалын хуудас. Даалгаврын агуулга сайтын {sheet.subtitle} хувилбартай ижил.
      </p>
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
  return (
    <ol className="pp-options" style={{ gridTemplateColumns: `repeat(${optionColumns(item, maxCols, narrow)}, minmax(0, 1fr))` }}>
      {item.options.map((o) => (
        <li key={o.label}>
          <b>
            {o.label}
            {sep}
          </b>{" "}
          <MathText text={o.text} />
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
        <Options item={item} sep=")" maxCols={4} />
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

function EshItem({ item }: { item: SheetItem }) {
  return (
    <section className="pp-item esh-item">
      <span className="pp-num">
        {item.n}
        {item.points ? <small>{item.points} оноо</small> : null}
      </span>
      <div className="pp-body">
        {item.context && (
          <p className="pp-context">
            <MathText text={item.context} />
          </p>
        )}
        <p className="pp-statement">
          <MathText text={item.statement} />
        </p>
        <Figures item={item} />
        <Options item={item} sep="." maxCols={5} narrow />
        <div className="pp-space" />
      </div>
    </section>
  );
}

function IbItem({ item, lines }: { item: SheetItem; lines: boolean }) {
  // Answer lines in proportion to the marks, as an IB Section A box is.
  const n = item.marks ? Math.min(18, Math.max(6, item.marks * 2)) : 0;
  return (
    <section className={`pp-item ib-item${item.marks ? "" : " ib-inline"}`}>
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
        <Options item={item} sep=")" maxCols={4} />
        {item.parts?.map((p) => (
          <div className="ib-part" key={p.label}>
            <span className="ib-pl">({p.label.replace(".", ")(")})</span>
            <div className="ib-pb">
              <MathText text={p.body} />
            </div>
            <span className="ib-pm">[{p.marks}]</span>
          </div>
        ))}
        {item.spr && !item.parts && (
          <div className="pp-spr">
            <span>Answer:</span>
            <span className="pp-spr-box" />
          </div>
        )}
        {lines && n > 0 && (
          <div className="ib-lines">
            {Array.from({ length: n }, (_, i) => (
              <div key={i} />
            ))}
          </div>
        )}
        <div className="pp-space" />
      </div>
    </section>
  );
}

function SectionBanner({ sheet, sec, t }: { sheet: Sheet; sec: SheetSection; t: Tx }) {
  if (!sec.label) return null;
  const [a, b] = rangeOf(sec);
  if (sheet.style === "ib") {
    return (
      <div className="ib-sec">
        <h2>
          {sec.label}
          {sec.title ? ` · ${sec.title}` : ""}
        </h2>
        {sec.note && (
          <p>
            <MathText text={sec.note} />
          </p>
        )}
        {sheet.ib && sec.label === "Section A" && (
          <p className="ib-note">
            Full marks are not necessarily awarded for a correct answer with no working. Answers must be supported by
            working and/or explanations. Where an answer is incorrect, some marks may be given for a correct method,
            provided this is shown by written working.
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
        {sec.note && <p>{sec.note}</p>}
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
  if (sheet.style === "standard") {
    return (
      <div className="st-part">
        <h2>
          <span>{sec.label}</span>
          {sec.title}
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

function EshAnswerSheet({ sheet }: { sheet: Sheet }) {
  const p1 = sheet.sections[0]?.items ?? [];
  const p2 = sheet.sections[1]?.items ?? [];
  const third = Math.ceil(p1.length / 3);
  const cols = [p1.slice(0, third), p1.slice(third, 2 * third), p1.slice(2 * third)];
  const letters = p1[0]?.options?.map((o) => o.label) ?? ["A", "B", "C", "D", "E"];
  return (
    <section className="esh-sheet">
      <h2 className="pp-key-h">Хариултын хуудас</h2>
      <div className="esh-sheet-h">I хэсэг</div>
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
          <div className="esh-sheet-h">II хэсэг</div>
          <div className="esh-slots">
            {p2.map((it) => (
              <div key={it.n} className="esh-slot-row">
                <b>{it.n}</b>
                {(it.slots ?? []).map((s) => (
                  <span key={s} className="esh-slot">
                    <i>{s}</i>
                    <span className="esh-cell" />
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
  const sections = sheet.style === "standard" ? [{ label: "", title: "", items: sheet.sections.flatMap((x) => x.items) }] : sheet.sections;
  return (
    <section className="pp-key">
      <h2 className="pp-key-h">{t.key}</h2>
      {sheet.style === "standard" && (
        <p className="st-key-of">{[sheet.kicker, sheet.title, ...(sheet.facts ?? []).slice(1)].join(" · ")}</p>
      )}
      {sections.map((sec, si) => (
        <div key={si} className="pp-key-sec">
          {sec.label && (
            <div className="pp-key-sh">
              {sec.label}
              {sec.title ? ` · ${sec.title}` : ""}
            </div>
          )}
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
              {sec.items.map((it) => (
                <li key={it.n}>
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
      ))}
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
      <EshCover sheet={sheet} nameLine={nameLine} />
    ) : sheet.style === "standard" ? (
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
              const cols = sheet.style === "esh" && sec.items.every((i) => i.options);
              const render = (item: SheetItem, i: number) =>
                sheet.style === "standard" ? (
                  <StandardItem key={`${item.n}-${i}`} item={item} t={t} />
                ) : sheet.style === "ib" ? (
                  <IbItem key={`${item.n}-${i}`} item={item} lines={(!!sheet.ib && sec.label === "Section A") || space} />
                ) : sheet.style === "esh" ? (
                  <EshItem key={`${item.n}-${i}`} item={item} />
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
              if (cols) {
                // Two-column ЭШ sections flow as columns; nothing to group.
                return (
                  <>
                    {banner}
                    <div className="pp-sec-items esh-cols">{sec.items.map(render)}</div>
                    {stop}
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
            <EshAnswerSheet sheet={sheet} />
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
