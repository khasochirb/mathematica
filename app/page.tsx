"use client";

import { useState } from "react";
import Link from "next/link";
import { ArrowRight } from "lucide-react";
import { useLang } from "@/lib/lang-context";
import MathText from "@/components/esh/MathText";
import { HeroStage, ResultsStage } from "@/components/landing/ProductStage";

type Bi = { en: string; mn: string };

// Curriculum hubs surfaced on the homepage. ЭШ + general school math are live;
// SAT/AP/IB link to their coming-soon hub pages. Used by the exam strip and the
// "multiple curricula" launchpad chips so every curriculum name is navigable.
const CURRICULA: { label: Bi; href: string; live: boolean }[] = [
  { label: { en: "School math", mn: "Сургуулийн математик" }, href: "/math", live: true },
  { label: { en: "SAT Math", mn: "SAT Math" }, href: "/practice/sat", live: false },
  { label: { en: "ЭШ", mn: "ЭШ" }, href: "/practice/esh", live: true },
  // IB was missing from the home page while /practice/ib has been a live
  // door for some time (AA SL, AA HL and AI SL courses plus a topic bank
  // — see lib/hub-consistency.test.ts, which already treats it as a hub).
  // The header's Resources menu linked it; the landing page did not.
  { label: { en: "IB Math", mn: "IB Math" }, href: "/practice/ib", live: true },
];

const i18n = {
  hero_eyebrow: { en: "Personalized math mastery", mn: "Ганцаарчилсан математикийн дэмжлэг" },
  hero_sub: {
    en: "Get a personalized study plan that closes the gap between where you are and where you want to be.",
    mn: "Бид хүсэж буй мэдлэгийн түвшин рүү тань хөтлөх зөвхөн танд зориулсан сургалтын төлөвлөгөөг гаргаж өгнө. Цагаа хэмнэ, мэдлэгээ дээшлүүл.",
  },
  hero_cta: { en: "Take a diagnostic", mn: "Шалгалт өгөх" },
  hero_cta2: { en: "See a sample report", mn: "Жишээ тайлан үзэх" },
  learners: { en: "test problems in our library", mn: "2000+ бодлоготой бодлогын сан" },
  mistakes: { en: "real exam questions", mn: "Жинхэнэ шалгалтын бодлогууд" },
  avg_lift: { en: "AI-generated practice problems", mn: "AI-аар үүсгэсэн дадлага бодлого" },
  feat_2_eye: { en: "Test results", mn: "Тестийн үр дүн" },
  feat_2_t: {
    en: "See your weak topics after every test.",
    mn: "Сул сэдвээ тест бүрийн дараа хараарай.",
  },
  feat_2_s: {
    en: "As soon as you finish, you see your score, your right and wrong answers, and how you did in each topic. Open the solution to any problem you missed.",
    mn: "Тестээ дуусмагц таны оноо, зөв буруу хариулт, сэдэв бүрийн үр дүн гарна. Алдсан бодлогынхоо бодолтыг тэр дор нь нээж үзээрэй.",
  },
  feat_3_eye: { en: "AI problem generator", mn: "AI бодлого үүсгэгч" },
  feat_3_t: {
    en: "Fix your mistakes, don't repeat them.",
    mn: "Алдаагаа засаж, дахин алдаагаа давтахгүй болцгооё.",
  },
  feat_3_s: {
    en: "We generate practice problems targeted at your weak topics and past mistakes — drill them to close the gap. Learning the solution path of a missed problem and solving similar ones builds the muscle to avoid the same mistake next time.",
    mn: "Сул сэдэв болон алдсан бодлогууд дээр тулгуурлан дасгал бодлогууд үүсгэж, түүн дээрээ дадлага хийснээр сул байгаа хэсгээ нөхөж авна. Тухайн алдсан бодлогыг бодох арга замд сурлацан төстэй бодлогуудыг бодсоноор ахиж адилхан алдаа гарахгүй болох боломжтой.",
  },
  diaspora_eye: { en: "Multiple curricula", mn: "Олон хөтөлбөр" },
  diaspora_h: {
    en: "Join us from wherever you are.",
    mn: "Хүссэн газраасаа бидэнтэй нэгд.",
  },
  diaspora_s: {
    en: "SAT Math, AP Calculus AB/BC, IB Math HL/SL prep — with instruction in Mongolian or English.",
    mn: "SAT Math, AP Calculus AB/BC, IB Math HL/SL-ийн бэлтгэл — заавар нь Монгол эсвэл Англи хэл дээр.",
  },
  cta_t: {
    en: "Ready to start your journey?",
    mn: "Аяллаа эхлүүлэхэд бэлэн үү?",
  },
  cta_s: {
    en: "Free diagnostic. No card required.",
    mn: "Үнэгүй шалгалт. Карт шаардахгүй.",
  },
  ways_eye: { en: "Two ways to learn", mn: "Суралцах хоёр арга" },
  ways_h: { en: "Master math your way.", mn: "Математикийг өөрийнхөөрөө эзэмш." },
  way1_eye: { en: "Self-study platform", mn: "Бие даан суралцах" },
  way1_t: { en: "Practice on your own", mn: "Бие даан дадлага хий" },
  way1_s: {
    en: "Full practice tests, weak-spot analytics, score prediction, and AI-generated drills aimed at your mistakes — all free.",
    mn: "Бүрэн дадлага тестүүд, сул талын аналитик, оноо таамаглал, алдаан дээр чинь суурилсан AI бодлогууд — бүгд үнэгүй.",
  },
  way1_cta: { en: "Start practicing", mn: "Дадлага эхлэх" },
  way2_eye: { en: "Online tutoring · students abroad", mn: "Онлайн хичээл · гадаадад байгаа сурагчид" },
  way2_t: { en: "Learn with a tutor", mn: "Багштай суралц" },
  way2_s: {
    en: "Living outside Mongolia? Learn online with an experienced tutor on a plan built around the student. Any grade, any curriculum, at a time that suits your time zone.",
    mn: "Гадаадад амьдардаг сурагчид туршлагатай багштай онлайн хичээллэх боломжтой. Сурагч бүрт тусад нь төлөвлөгөө гаргана. Аль ч анги, аль ч хөтөлбөрөөр, танай цагийн бүсэд тохирсон цагт хичээллэнэ.",
  },
  way2_cta: { en: "Meet your tutor", mn: "Багштай танилц" },
  free_badge: { en: "Free", mn: "Үнэгүй" },
  soon: { en: "soon", mn: "удахгүй" },
};

export default function HomePage() {
  const { lang } = useLang();
  const t = (key: keyof typeof i18n) => i18n[key][lang === "mn" ? "mn" : "en"];
  const L = (b: Bi) => (lang === "mn" ? b.mn : b.en);

  // How much of the worked solution is uncovered.
  const [steps, setSteps] = useState(1);

  // Colour alone marks the emphasised word. It used to also be set in
  // serif ITALIC, which highlighted the same word twice — the accent had
  // already done the job, and the italic only made the largest type on
  // the site harder to read (owner's call, 2026-08-23).
  const heroHeadline =
    lang === "mn" ? (
      <>
        Сул талаа нөхөж, <br className="hidden sm:block" />
        математикаа{" "}
        <span style={{ color: "var(--accent)" }}>бүрэн эзэмш</span>.
      </>
    ) : (
      <>
        Close the gaps, <br className="hidden sm:block" />
        <span style={{ color: "var(--accent)" }}>master</span> the math.
      </>
    );

  return (
    <div style={{ background: "var(--bg)", color: "var(--fg)" }}>
      {/* HERO */}
      <section
        className="pt-24 sm:pt-28 px-4 sm:px-10 text-center"
        style={{ borderBottom: "1px solid var(--line)" }}
      >
        <div className="eyebrow mb-4">{t("hero_eyebrow")}</div>
        <h1
          className="title mx-auto"
          style={{
            fontSize: "clamp(38px, 5vw, 68px)",
            letterSpacing: "-0.01em",
            lineHeight: 1.06,
            margin: 0,
            textWrap: "balance",
          }}
        >
          {heroHeadline}
        </h1>
        <p
          className="mt-5 mx-auto text-[16px] sm:text-[18px]"
          style={{ color: "var(--fg-1)", maxWidth: "62ch", textWrap: "balance" }}
        >
          {t("hero_sub")}
        </p>
        <div className="mt-7 flex flex-wrap justify-center gap-3">
          <Link href="/math/placement/high" className="btn btn-primary">
            {t("hero_cta")}
          </Link>
          <Link href="/analytics" className="btn btn-line">
            {t("hero_cta2")}
          </Link>
        </div>
        <div className="mt-10 sm:mt-12">
          <HeroStage lang={lang === "mn" ? "mn" : "en"} />
        </div>
      </section>

      {/* EXAM STRIP */}
      <div
        className="flex items-center justify-center flex-wrap gap-4 meta"
        style={{
          padding: "24px 40px",
          borderTop: "1px solid var(--line)",
          borderBottom: "1px solid var(--line)",
          color: "var(--fg-3)",
          fontSize: 12,
          background: "var(--bg-1)",
        }}
      >
        {CURRICULA.flatMap((c, i) => {
          const link = (
            <Link
              key={c.href}
              href={c.href}
              className="transition-colors"
              style={{ color: "var(--fg-1)" }}
              onMouseEnter={(e) => (e.currentTarget.style.color = "var(--accent)")}
              onMouseLeave={(e) => (e.currentTarget.style.color = "var(--fg-1)")}
            >
              {lang === "mn" ? c.label.mn : c.label.en}
            </Link>
          );
          return i === 0 ? [link] : [<span key={`sep-${i}`} aria-hidden>·</span>, link];
        })}
      </div>

      {/* STATS */}
      <section
        className="grid grid-cols-1 sm:grid-cols-3"
        style={{ borderBottom: "1px solid var(--line)" }}
      >
        {[
          { big: "2,000", unit: "+", lbl: t("learners") },
          { big: "1,000", unit: "+", lbl: t("mistakes") },
          { big: "10,000", unit: "+", lbl: t("avg_lift") },
        ].map((s) => (
          <div
            key={s.lbl}
            className="px-6 py-12 sm:px-10 sm:py-16 border-[color:var(--line)] border-b last:border-b-0 sm:border-b-0 sm:border-r sm:last:border-r-0"
          >
            <div
              className="title tabular"
              style={{
                fontSize: "clamp(52px, 5.6vw, 76px)",
                letterSpacing: "-0.01em",
                lineHeight: 0.95,
                color: "var(--fg)",
              }}
            >
              {s.big}
              <span
                className="meta"
                style={{ fontSize: 28, color: "var(--fg-3)", marginLeft: 6, verticalAlign: "top" }}
              >
                {s.unit}
              </span>
            </div>
            <div
              className="meta mt-4"
              style={{ color: "var(--fg-2)", fontSize: 13 }}
            >
              {s.lbl}
            </div>
          </div>
        ))}
      </section>

      {/* TWO WAYS TO LEARN */}
      <section className="px-6 sm:px-10 py-24" style={{ borderBottom: "1px solid var(--line)" }}>
        <div className="max-w-5xl mx-auto">
          <div className="eyebrow text-center">{t("ways_eye")}</div>
          <h3
            className="title text-center mt-3"
            style={{
              fontSize: "clamp(27px, 3.4vw, 37px)",
              letterSpacing: "-0.01em",
              margin: "0 auto",
              maxWidth: "18ch",
            }}
          >
            {t("ways_h")}
          </h3>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-5 mt-12">
            {/* Self-study platform */}
            <div className="card-edit p-8 flex flex-col">
              <div className="flex items-center justify-between">
                <div className="eyebrow">{t("way1_eye")}</div>
                <span className="badge-edit badge-accent">{t("free_badge")}</span>
              </div>
              <h4 className="title mt-3" style={{ fontSize: 24, letterSpacing: "-0.01em" }}>
                {t("way1_t")}
              </h4>
              <p className="mt-3" style={{ color: "var(--fg-1)", fontSize: 15, lineHeight: 1.6, flex: 1 }}>
                {t("way1_s")}
              </p>
              <Link href="/practice/esh" className="btn btn-primary mt-6 self-start">
                {t("way1_cta")} <ArrowRight className="h-4 w-4" />
              </Link>
            </div>
            {/* 1-on-1 tutoring */}
            <div className="card-edit p-8 flex flex-col">
              <div className="eyebrow">{t("way2_eye")}</div>
              <h4 className="title mt-3" style={{ fontSize: 24, letterSpacing: "-0.01em" }}>
                {t("way2_t")}
              </h4>
              <p className="mt-3" style={{ color: "var(--fg-1)", fontSize: 15, lineHeight: 1.6, flex: 1 }}>
                {t("way2_s")}
              </p>
              <Link href="/tutoring" className="btn btn-line mt-6 self-start">
                {t("way2_cta")} <ArrowRight className="h-4 w-4" />
              </Link>
            </div>
          </div>
        </div>
      </section>

      {/* FEAT 2: TEST RESULTS */}
      <FeatSection
        reverse
        eyebrow={t("feat_2_eye")}
        title={t("feat_2_t")}
        body={t("feat_2_s")}
        bullets={[
          lang === "mn" ? "Сэдэв бүрийн үр дүн тусдаа гарна" : "A separate result for every topic",
          lang === "mn" ? "Бодлого бүр бодолттой" : "A worked solution for every problem",
        ]}
        vizPadding={false}
        vizMinHeight={0}
        viz={<ResultsStage lang={lang === "mn" ? "mn" : "en"} />}
      />

      {/* FEAT 3: AI GENERATOR */}
      <FeatSection
        eyebrow={t("feat_3_eye")}
        title={t("feat_3_t")}
        body={t("feat_3_s")}
        bullets={[
          lang === "mn"
            ? "Сэдэв тус бүр дээр жинхэнэ шалгалтын загвараас үүсгэсэн дадлага бодлого"
            : "Topic-constrained generation, seeded from real exam patterns",
          lang === "mn"
            ? "Тайлбар нь Монгол эсвэл Англи хэлээр"
            : "Explanations in Mongolian or English",
        ]}
        vizPadding={false}
        viz={
          <>
            <div
              className="flex justify-between items-center"
              style={{ padding: "24px 28px", borderBottom: "1px solid var(--line)" }}
            >
              <div className="title" style={{ fontSize: 19, letterSpacing: "-0.01em" }}>
                {lang === "mn" ? "Квадрат тэгшитгэл" : "Quadratic equations"}
              </div>
              <span className="badge-edit badge-accent live-dot">LIVE</span>
            </div>
            {/* "02 / 05" was a line of mono text doing the work of a
                progress indicator; the five segments make it legible
                without reading. The problem itself now gets its own
                panel at display size instead of sitting inline at 18px,
                and the answer step carries the accent so the eye lands
                on the result. */}
            <div className="flex items-center gap-3 flex-wrap" style={{ padding: "16px 28px 0" }}>
              <span
                className="meta"
                style={{ color: "var(--fg-2)", fontSize: 12 }}
              >
                {lang === "mn" ? "БОДЛОГО 02 / 05" : "PROBLEM 02 / 05"}
              </span>
              <span className="flex gap-1" aria-hidden>
                {[0, 1, 2, 3, 4].map((i) => (
                  <span
                    key={i}
                    style={{
                      width: 18,
                      height: 4,
                      borderRadius: 99,
                      background: i < 2 ? "var(--accent)" : "var(--bg-3)",
                    }}
                  />
                ))}
              </span>
            </div>
            <div
              className="title text-center"
              style={{
                margin: "14px 28px 0",
                padding: "26px 20px",
                border: "1px solid var(--line)",
                borderRadius: 12,
                background: "var(--bg-2)",
                fontSize: "clamp(18px, 2vw, 20px)",
                letterSpacing: "-0.01em",
              }}
            >
              <MathText
                text={
                  lang === "mn"
                    ? "$x^2 - 5x + 6 = 0$ тэгшитгэлийг бод."
                    : "Solve $x^2 - 5x + 6 = 0$."
                }
              />
            </div>
            <div style={{ padding: "8px 28px 6px", fontSize: 14 }}>
              <div
                className="meta flex items-center justify-between gap-3"
                style={{
                  padding: "14px 0 4px",
                  fontSize: 12,
                  color: "var(--fg-2)",
                }}
              >
                <span>{lang === "mn" ? "Алхам алхмаар" : "Step-by-step"}</span>
                {/* Digits only — no word needed, so it reads the same in
                    both languages and adds no copy to translate. */}
                <span className="tabular" style={{ color: "var(--fg-3)" }}>
                  {String(steps).padStart(2, "0")} / 03
                </span>
              </div>
              {[
                {
                  n: "01",
                  result: false,
                  text:
                    lang === "mn"
                      ? "Үржвэрт задлая: $(x - 2)(x - 3) = 0$."
                      : "Factor: $(x - 2)(x - 3) = 0$.",
                },
                {
                  n: "02",
                  result: false,
                  text:
                    lang === "mn"
                      ? "Хэрвээ үржвэр тэг бол үржигдэхүүн хооронд нэг нь тэг: $x - 2 = 0$ эсвэл $x - 3 = 0$."
                      : "If a product is zero, one factor is zero: $x - 2 = 0$ or $x - 3 = 0$.",
                },
                {
                  n: "03",
                  result: true,
                  text:
                    lang === "mn"
                      ? "Шийдүүд: $x = 2$ эсвэл $x = 3$."
                      : "Solutions: $x = 2$ or $x = 3$.",
                },
              ]
                // Uncovered one at a time. A worked solution sitting
                // open is something to read; one that waits is something
                // to try — which is what the tutor being demonstrated
                // actually does.
                .slice(0, steps)
                .map((s, i) => (
                  <div
                    key={s.n}
                    className="grid gap-3 items-start"
                    style={{
                      gridTemplateColumns: "26px 1fr",
                      padding: "13px 0",
                      borderTop: i === 0 ? "none" : "1px solid var(--line)",
                      fontSize: 14.5,
                    }}
                  >
                    <div className="meta" style={{ color: "var(--accent)", fontSize: 12, paddingTop: 3 }}>
                      {s.n}
                    </div>
                    <div
                      style={{
                        color: s.result ? "var(--fg)" : "var(--fg-1)",
                        fontWeight: s.result ? 600 : 400,
                      }}
                    >
                      <MathText text={s.text} />
                    </div>
                  </div>
                ))}
            </div>
            <div
              className="flex gap-2 flex-wrap"
              style={{
                padding: "16px 28px 20px",
                marginTop: 8,
                borderTop: "1px solid var(--line)",
                background: "var(--bg-2)",
              }}
            >
              {/* While steps remain, the primary action reveals the next
                  one; once the solution is out, it hands over to the real
                  drill runner. Only ever one primary button, so there is
                  never a question about what to press.
                  MONGOLIAN NOTE: "Дараагийн алхам" is the one new string
                  on this page — the same construction as the existing
                  "Дараагийн бодлого" with алхам, which the panel already
                  uses in "Алхам алхмаар", in the noun slot. Flagged for
                  the human teacher's pass. */}
              <button className="btn" style={{ fontSize: 12, padding: "7px 12px" }}>
                {lang === "mn" ? "Өөрөөр тайлбарлах" : "Explain differently"}
              </button>
              {steps < 3 ? (
                <button
                  type="button"
                  onClick={() => setSteps((s) => Math.min(3, s + 1))}
                  className="btn btn-primary ml-auto"
                  style={{ fontSize: 12, padding: "7px 12px" }}
                >
                  {lang === "mn" ? "Дараагийн алхам →" : "Next step →"}
                </button>
              ) : (
                <Link
                  href="/practice/esh/practice"
                  className="btn btn-primary ml-auto"
                  style={{ fontSize: 12, padding: "7px 12px" }}
                >
                  {lang === "mn" ? "Дараагийн бодлого →" : "Next problem →"}
                </Link>
              )}
            </div>
          </>
        }
      />

      {/* DIASPORA */}
      <section
        className="text-center px-6 sm:px-10 py-20 lg:py-[100px]"
        style={{ borderBottom: "1px solid var(--line)" }}
      >
        <div className="eyebrow">{t("diaspora_eye")}</div>
        <h3
          className="title mt-3"
          style={{
            fontSize: "clamp(34px, 4.2vw, 44px)",
            letterSpacing: "-0.01em",
            margin: "12px auto 0",
            maxWidth: "20ch",
          }}
        >
          {t("diaspora_h")}
        </h3>
        <p
          style={{
            color: "var(--fg-1)",
            marginTop: 18,
            maxWidth: "60ch",
            marginLeft: "auto",
            marginRight: "auto",
            fontSize: 16,
          }}
        >
          {t("diaspora_s")}
        </p>
        <div className="flex flex-wrap items-center justify-center gap-2 mt-9">
          {CURRICULA.map((c) => (
            <Link
              key={c.href}
              href={c.href}
              className="badge-edit"
              style={{ fontSize: 12.5, padding: "8px 14px", color: "var(--fg-1)" }}
              onMouseEnter={(e) => {
                e.currentTarget.style.color = "var(--accent)";
                e.currentTarget.style.borderColor = "var(--accent-line)";
                e.currentTarget.style.background = "var(--accent-wash)";
              }}
              onMouseLeave={(e) => {
                e.currentTarget.style.color = "var(--fg-1)";
                e.currentTarget.style.borderColor = "var(--line)";
                e.currentTarget.style.background = "var(--bg-1)";
              }}
            >
              {lang === "mn" ? c.label.mn : c.label.en}
              {!c.live && <span style={{ color: "var(--fg-3)", marginLeft: 6 }}>· {t("soon")}</span>}
            </Link>
          ))}
        </div>
      </section>

      {/* BIG CTA */}
      <section
        className="text-center px-6 sm:px-10 py-24 lg:py-[140px]"
        style={{
          background:
            "radial-gradient(ellipse 900px 400px at 50% 100%, var(--accent-wash), transparent 70%), var(--bg)",
        }}
      >
        <h2
          className="title"
          style={{
            fontSize: "clamp(40px, 4.2vw, 69px)",
            letterSpacing: "-0.01em",
            lineHeight: 0.98,
            margin: "0 auto",
            maxWidth: "16ch",
          }}
        >
          {t("cta_t")}
        </h2>
        <p style={{ color: "var(--fg-2)", margin: "24px 0 36px", fontSize: 16 }}>
          {t("cta_s")}
        </p>
        <div className="flex gap-3 justify-center">
          <Link href="/math/placement/high" className="btn btn-primary">
            {t("hero_cta")}
          </Link>
          <Link href="/analytics" className="btn btn-line">
            {t("hero_cta2")}
          </Link>
        </div>
      </section>
    </div>
  );
}

function FeatSection({
  reverse,
  eyebrow,
  title,
  body,
  bullets,
  viz,
  vizPadding = true,
  vizMinHeight = 480,
}: {
  reverse?: boolean;
  eyebrow: string;
  title: string;
  body: string;
  bullets: string[];
  viz: React.ReactNode;
  vizPadding?: boolean;
  vizMinHeight?: number;
}) {
  return (
    <section
      className="grid grid-cols-1 lg:grid-cols-2 items-center gap-12 lg:gap-20 px-6 sm:px-10 py-20 lg:py-[120px]"
      style={{ borderBottom: "1px solid var(--line)" }}
    >
      <div className={reverse ? "lg:order-2" : "lg:order-1"}>
        <div className="eyebrow">{eyebrow}</div>
        <h3
          className="title"
          style={{
            fontSize: "clamp(30px, 3vw, 38px)",
            letterSpacing: "-0.01em",
            lineHeight: 1.2,
            textWrap: "balance",
            margin: "14px 0 18px",
            }}
        >
          {title}
        </h3>
        <p style={{ color: "var(--fg-1)", fontSize: 16, maxWidth: "44ch" }}>{body}</p>
        <ul
          style={{
            margin: "24px 0 0",
            padding: 0,
            listStyle: "none",
            borderTop: "1px solid var(--line)",
          }}
        >
          {bullets.map((b, i) => (
            <li
              key={i}
              className="grid gap-3 py-3.5"
              style={{
                borderBottom: "1px solid var(--line)",
                gridTemplateColumns: "24px 1fr",
                fontSize: 14,
                color: "var(--fg-1)",
                alignItems: "start",
              }}
            >
              <span
                className="meta"
                style={{
                  color: "var(--accent)",
                  fontSize: 12,
                  paddingTop: 2,
                }}
              >
                {String(i + 1).padStart(2, "0")}
              </span>
              <span>{b}</span>
            </li>
          ))}
        </ul>
      </div>

      <div
        className={`flex flex-col gap-4 ${reverse ?"lg:order-1" : "lg:order-2"}`}
        style={{
          position: "relative",
          padding: vizPadding ? 32 : 0,
          background: "var(--bg-1)",
          border: "1px solid var(--line)",
          borderRadius: 18,
          minHeight: vizMinHeight,
          overflow: vizPadding ? "visible" : "hidden",
        }}
      >
        {viz}
      </div>
    </section>
  );
}
