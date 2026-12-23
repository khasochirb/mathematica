"use client";

import MathText from "@/components/esh/MathText";
import { useLang } from "@/lib/lang-context";

import { useEffect, useMemo, useState } from "react";
import Link from "next/link";
import { ArrowLeft, ArrowRight, BookOpen, Shuffle } from "lucide-react";
import TopicLink from "@/components/genmath/TopicLink";
import WorksheetBuilder from "@/components/pdf/WorksheetBuilder";
import { catalogSubject } from "@/lib/worksheet";
import { useAuth } from "@/lib/auth-context";
import {
  type BankTopic,
  type BankProgress,
  loadBankProgress,
  unitForms,
  unitMastery, localizeTopic } from "@/lib/problem-bank";
import { type BankChrome, defaultBankChrome } from "./bank-chrome";

// The subject page: the course's units in taught order, each opening its own
// problem collection. This mirrors /math/<subject> exactly — finish a unit in
// the course, then come here to solidify it against the full collection.
export default function BankUnitList({ topic: topicEn, topicMn, chrome }: { topic: BankTopic; topicMn?: BankTopic | null; chrome?: BankChrome }) {
  const { lang } = useLang();
  // Mongolian where the unit's rewrite has shipped; English otherwise.
  const topic = useMemo(() => (lang === "mn" ? localizeTopic(topicEn, topicMn) : topicEn), [lang, topicEn, topicMn]);
  const c = chrome ?? defaultBankChrome(topic);
  const mn = lang === "mn";
  const { user } = useAuth();
  // Opened from the ЭШ hub's bank list: the back arrow returns there.
  const [backHref, setBackHref] = useState(c.backHref);
  useEffect(() => {
    if (new URLSearchParams(window.location.search).get("from") === "esh") setBackHref("/practice/esh/practice");
  }, []);
  const [progress, setProgress] = useState<BankProgress | null>(null);

  useEffect(() => {
    setProgress(loadBankProgress(topic.slug, user?.id));
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [topic.slug, user?.id]);

  const totalProblems = topic.forms.reduce((n, f) => n + f.variants.length, 0);

  return (
    <div className="min-h-screen pt-20" style={{ background: "var(--bg)" }}>
      <div className="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8 pt-10 pb-20">
        <div className="flex items-center gap-3 mb-6">
          <Link href={backHref} className="p-2 rounded-md transition-colors" style={{ background: "var(--bg-2)", border: "1px solid var(--line)", color: "var(--fg-2)" }}>
            <ArrowLeft className="w-4 h-4" />
          </Link>
          <div className="eyebrow">{mn && c.eyebrowMn ? c.eyebrowMn : c.eyebrow} · {topic.title}</div>
        </div>

        <h1 className="serif" style={{ fontWeight: 400, fontSize: "clamp(30px, 5vw, 48px)", letterSpacing: "-0.04em", lineHeight: 1.02, color: "var(--fg)" }}>
          {topic.title}
        </h1>
        <p className="mt-3 mb-5" style={{ color: "var(--fg-1)", fontSize: 16, maxWidth: "58ch" }}>
          {mn ? (
            c.courseHref ? (
              <>
                <b className="tabular">{totalProblems}</b> бодлогыг хичээлийн {topic.units.length} бүлгээр эмхэлсэн. Бүлгээ{" "}
                <Link href={c.courseHref} style={{ color: "var(--accent)" }}>
                  {topic.title}
                </Link>{" "}
                хичээл дээр дуусгаад, энд нээж бодлогуудыг нь ажилла.
              </>
            ) : (
              <>
                <b className="tabular">{totalProblems}</b> бодлогыг {topic.units.length} бүлэгт хуваасан. Бүлгээ
                сонгоод бодлогуудыг нь дасгалын жагсаалтаар эсвэл дасгалын багцаар
                ажилла. Аль ч тохиолдолд хариугаа оруулахад шалгагдана; бодолт нь
                үүний дараа нээгдэнэ.
              </>
            )
          ) : (<>
          <b className="tabular">{totalProblems}</b> problems organized
          {c.courseHref ? (
            <>
              {" "}by the course&apos;s {topic.units.length} units. Finish a unit in the{" "}
              <Link href={c.courseHref} style={{ color: "var(--accent)" }}>
                {topic.title} course
              </Link>
              , then open it here and work the collection.
            </>
          ) : (
            <>
              {" "}into {topic.units.length} units. Pick a unit and work its
              collection — as an exercise set or as a practice run. Either way
              you enter your answer and it gets checked; the solution opens
              after that.
            </>
          )}
          </>)}
        </p>

        <div className="mb-8 flex flex-wrap gap-2">
          {/* Mixed practice on screen exists for the course banks only. */}
          {c.topicBase.startsWith("/math/problem-bank/") && (
            <Link href={`${c.topicBase}/mixed`} className="btn btn-primary">
              <Shuffle className="h-4 w-4" /> {mn ? "Холимог дасгал бодох" : "Practice mixed problems"}
            </Link>
          )}
          <WorksheetBuilder subjects={[catalogSubject(topicEn, topicMn ?? null)]} className="btn btn-line" />
        </div>

        <div className="space-y-3">
          {topic.units.map((u, i) => {
            const forms = unitForms(topic, u.id);
            const problems = forms.reduce((n, f) => n + f.variants.length, 0);
            const m = progress ? unitMastery(topic, u.id, progress) : null;
            const pct = m && m.total > 0 ? Math.round((m.mastered / m.total) * 100) : 0;
            return (
              <TopicLink
                key={u.id}
                courseKey={topic.slug}
                topicSlug={u.id}
                href={`${c.topicBase}/${u.id}`}
                className="card-edit p-5 flex items-start gap-4 transition-colors"
                style={{ textDecoration: "none" }}
                onMouseEnter={(e) => {
                  (e.currentTarget as HTMLAnchorElement).style.borderColor = "var(--accent-line)";
                  (e.currentTarget as HTMLAnchorElement).style.background = "var(--accent-wash)";
                }}
                onMouseLeave={(e) => {
                  (e.currentTarget as HTMLAnchorElement).style.borderColor = "";
                  (e.currentTarget as HTMLAnchorElement).style.background = "";
                }}
              >
                <span className="mono text-[12px] tabular mt-1.5 flex-shrink-0" style={{ color: "var(--fg-3)" }}>
                  {String(i + 1).padStart(2, "0")}
                </span>
                <div className="flex-1 min-w-0">
                  <span className="serif" style={{ fontWeight: 400, fontSize: 19, letterSpacing: "-0.01em", color: "var(--fg)" }}>
                    {u.title}
                  </span>
                  {u.blurb && (
                    <p className="mt-1 text-[13px]" style={{ color: "var(--fg-2)" }}><MathText text={u.blurb} /></p>
                  )}
                  <div className="mt-2 flex items-center gap-2 flex-wrap text-[11px] mono" style={{ color: "var(--fg-3)" }}>
                    <span className="rounded-full px-2 py-0.5" style={{ background: "var(--bg-2)", border: "1px solid var(--line)" }}>
                      {mn ? `${problems} бодлого` : `${problems} problems`}
                    </span>
                    <span className="inline-flex items-center gap-1 rounded-full px-2 py-0.5" style={{ background: "var(--bg-2)", border: "1px solid var(--line)" }}>
                      <BookOpen className="h-3 w-3" /> {mn ? `${forms.length} бодлогын хэлбэр` : `${forms.length} forms`}
                    </span>
                  </div>
                  {m && m.mastered > 0 && (
                    <div className="mt-2.5 flex items-center gap-2">
                      <div className="h-1.5 flex-1 max-w-[220px] overflow-hidden rounded-full" style={{ background: "var(--bg-2)" }}>
                        <div className="h-full rounded-full" style={{ width: `${pct}%`, background: "#3fb27f" }} />
                      </div>
                      <span className="mono text-[11px] tabular" style={{ color: "var(--fg-3)" }}>
                        {mn ? `Эзэмшсэн хэлбэр: ${m.mastered}/${m.total}` : `${m.mastered}/${m.total} forms mastered`}
                      </span>
                    </div>
                  )}
                </div>
                <ArrowRight className="h-4 w-4 flex-shrink-0 mt-1.5" style={{ color: "var(--fg-3)" }} />
              </TopicLink>
            );
          })}
        </div>

      </div>
    </div>
  );
}
