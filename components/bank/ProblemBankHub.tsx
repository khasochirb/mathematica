"use client";

import MathText from "@/components/esh/MathText";
import { useEffect, useState } from "react";
import Link from "next/link";
import { ArrowLeft, ArrowRight, Layers, PencilLine, Repeat2 } from "lucide-react";
import WorksheetBuilder from "@/components/pdf/WorksheetBuilder";
import type { CatalogSubject } from "@/lib/worksheet";
import { useAuth } from "@/lib/auth-context";
import { useLang } from "@/lib/lang-context";
import { loadBankProgress } from "@/lib/problem-bank";
import {
  courseLadderManifest,
  manifestMastery,
  type BankTopicMeta,
} from "@/lib/bank-manifest";

// The Problem Bank hub — leveled drilling across every exam form, with
// per-form mastery tracked on this device (account-keyed). Renders from the
// ~55 KB manifest, NOT the corpus: this page lists topics, it never shows a
// problem, so it must not ship 9 MB of them (see lib/bank-data.ts).
// `blurbMn` (slug → Mongolian blurb) comes from the server page, which reads
// the Mongolian mirrors; a missing entry falls back to the English blurb.
export default function ProblemBankHub({ blurbMn = {}, catalog }: { blurbMn?: Record<string, string>; catalog: CatalogSubject[] }) {
  const { user } = useAuth();
  const { lang } = useLang();
  const mn = lang === "mn";
  const topics = courseLadderManifest();
  const [mastery, setMastery] = useState<Record<string, { mastered: number; total: number }>>({});

  useEffect(() => {
    const m: Record<string, { mastered: number; total: number }> = {};
    for (const t of topics) {
      m[t.slug] = manifestMastery(t, loadBankProgress(t.slug, user?.id));
    }
    setMastery(m);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [user?.id]);

  const totalProblems = topics.reduce((n, t) => n + t.problemCount, 0);

  return (
    <div className="min-h-screen pt-20" style={{ background: "var(--bg)" }}>
      <div className="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8 pt-10 pb-16">
        <div className="flex items-center gap-3 mb-6">
          <Link href="/math" className="p-2 rounded-md transition-colors" style={{ background: "var(--bg-2)", border: "1px solid var(--line)", color: "var(--fg-2)" }}>
            <ArrowLeft className="w-4 h-4" />
          </Link>
          <div className="eyebrow">{mn ? "Курсууд · Дасгал" : "Courses · Practice"}</div>
        </div>

        <h1 className="serif" style={{ fontWeight: 400, fontSize: "clamp(32px, 5vw, 54px)", letterSpacing: "-0.04em", lineHeight: 1.05, color: "var(--fg)" }}>
          {mn ? "Бодлогын сан" : "Problem Bank"}
        </h1>
        <p className="mt-4 mb-2" style={{ color: "var(--fg-1)", fontSize: 17, maxWidth: "58ch" }}>
          {mn ? (
            <>
              {totalProblems} бодлогыг яг курсуудын бүтцээр эмхэлсэн: хичээлээ
              сонгоод, саяхан дуусгасан бүлгээ сонгож, бодлогуудыг нь дасгалын
              жагсаалтаар эсвэл дасгалын багцаар бодоорой. Багцад алдсан бодлогын
              оронд ижил төстэй бодлого гарч, та эзэмштэл давтагдана. Энд хариугаа
              оруулахаас өмнө ямар ч бодлогын хариу харагдахгүй.
            </>
          ) : (<>
          {totalProblems} problems organized exactly like the courses: pick a
          subject, pick the unit you just finished, and work its collection —
          as an exercise set or as a practice run where missing a problem
          brings back a similar one until you&apos;ve got it. Nothing here
          reveals its answer until you&apos;ve entered one.
          </>)}
        </p>
        <div className="mb-8 flex flex-wrap gap-3 text-[13px]" style={{ color: "var(--fg-2)" }}>
          <span className="inline-flex items-center gap-1.5"><Layers className="h-3.5 w-3.5" style={{ color: "var(--accent)" }} /> {mn ? "Түвшин 1 суурь · Түвшин 2 стандарт · Түвшин 3 шалгалт" : "Level 1 basics · Level 2 standard · Level 3 exam"}</span>
          <span className="inline-flex items-center gap-1.5"><PencilLine className="h-3.5 w-3.5" style={{ color: "var(--accent)" }} /> {mn ? "Эхлээд хариу, дараа нь бодолт" : "Answer first, solution after"}</span>
          <span className="inline-flex items-center gap-1.5"><Repeat2 className="h-3.5 w-3.5" style={{ color: "var(--accent)" }} /> {mn ? "Алдвал → ижил төстэйг дасгалжуул" : "Miss → practice a similar one"}</span>
        </div>

        <section className="mb-10 flex flex-col gap-4 py-6 sm:flex-row sm:items-center" style={{ borderTop: "1px solid var(--line)", borderBottom: "1px solid var(--line)" }}>
          <div className="flex-1">
            <h2 className="serif" style={{ fontWeight: 400, fontSize: 24, letterSpacing: "-0.02em", color: "var(--fg)" }}>
              {mn ? "Дасгалын PDF бэлдэх" : "Make practice PDFs"}
            </h2>
            <p className="mt-1 text-[14px]" style={{ color: "var(--fg-1)", maxWidth: "46ch" }}>
              {mn
                ? "Сэдвээ сонгоод ижил төрлийн, өөр бодлоготой 1-6 PDF аваарай. Монгол, англи хэлээр."
                : "Choose a topic and get up to six PDFs with the same kinds of problems and different numbers, in Mongolian or English."}
            </p>
          </div>
          <WorksheetBuilder subjects={catalog} className="btn btn-primary flex-shrink-0" />
        </section>

        <h2 className="serif mb-4" style={{ fontWeight: 400, fontSize: 24, letterSpacing: "-0.02em", color: "var(--fg)" }}>
          {mn ? "Сайт дээр бодох" : "Practice on the site"}
        </h2>
        <div className="space-y-3">
          {topics.map((t) => (
            <TopicCard key={t.slug} topic={t} mastery={mastery[t.slug]} mn={mn} blurbMn={blurbMn[t.slug]} />
          ))}
        </div>

      </div>
    </div>
  );
}

function TopicCard({ topic, mastery, mn, blurbMn }: { topic: BankTopicMeta; mastery?: { mastered: number; total: number }; mn: boolean; blurbMn?: string }) {
  const byLevel = [1, 2, 3].map((lv) => topic.forms.filter((f) => f.level === lv).length);
  const pct = mastery && mastery.total > 0 ? Math.round((mastery.mastered / mastery.total) * 100) : 0;
  return (
    <Link
      href={`/math/problem-bank/${topic.slug}`}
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
      <div className="flex-1 min-w-0">
        <div className="flex items-center gap-2 flex-wrap">
          <span className="serif" style={{ fontWeight: 400, fontSize: 19, letterSpacing: "-0.01em", color: "var(--fg)" }}>
            {mn ? topic.titleMn : topic.title}
          </span>
          {/* The other-language title as a subtitle, English side only: on
              the Mongolian page it would be the one English run left. */}
          {!mn && <span className="mono text-[11px]" style={{ color: "var(--fg-3)" }}>{topic.titleMn}</span>}
        </div>
        <p className="mt-1 text-[13px]" style={{ color: "var(--fg-2)" }}><MathText text={mn ? blurbMn || topic.blurb : topic.blurb} /></p>
        <div className="mt-2 flex items-center gap-2 flex-wrap text-[11px] mono" style={{ color: "var(--fg-3)" }}>
          <span className="rounded-full px-2 py-0.5" style={{ background: "var(--bg-2)", border: "1px solid var(--line)" }}>{mn ? `${topic.unitCount} бүлэг` : `${topic.unitCount} units`}</span>
          <span className="rounded-full px-2 py-0.5" style={{ background: "var(--bg-2)", border: "1px solid var(--line)" }}>{mn ? `${topic.problemCount} бодлого` : `${topic.problemCount} problems`}</span>
          <span className="rounded-full px-2 py-0.5" style={{ background: "var(--bg-2)", border: "1px solid var(--line)" }}>{mn ? "Т" : "L"}1 ×{byLevel[0]} · {mn ? "Т" : "L"}2 ×{byLevel[1]} · {mn ? "Т" : "L"}3 ×{byLevel[2]}</span>
        </div>
        {mastery && mastery.mastered > 0 && (
          <div className="mt-2.5 flex items-center gap-2">
            <div className="h-1.5 flex-1 max-w-[220px] overflow-hidden rounded-full" style={{ background: "var(--bg-2)" }}>
              <div className="h-full rounded-full" style={{ width: `${pct}%`, background: "#3fb27f" }} />
            </div>
            <span className="mono text-[11px] tabular" style={{ color: "var(--fg-3)" }}>
              {mn ? `Эзэмшсэн хэлбэр: ${mastery.mastered}/${mastery.total}` : `${mastery.mastered}/${mastery.total} forms mastered`}
            </span>
          </div>
        )}
      </div>
      <ArrowRight className="h-4 w-4 flex-shrink-0 mt-1.5" style={{ color: "var(--fg-3)" }} />
    </Link>
  );
}
