"use client";

import MathText from "@/components/esh/MathText";
import { useEffect, useState } from "react";
import Link from "next/link";
import TopicLink from "@/components/genmath/TopicLink";
import { ArrowLeft, ArrowRight, Sparkles } from "lucide-react";
import { getGeometrySpine, getGeometryUnitLocalized } from "@/lib/genmath-data/geometry";
import { useLang } from "@/lib/lang-context";
import { useAuth } from "@/lib/auth-context";
import { loadPlacement, type StoredPlacement } from "@/lib/placement-result";
import CoursePersonalization from "@/components/course/CoursePersonalization";

// The Geometry course hub — one continuous spine, taught from absolute zero.
// Live units link in; the rest show the road ahead.
export default function GeometryCoursePage() {
  const spine = getGeometrySpine();
  const { lang } = useLang();
  const mn = lang === "mn";
  const { user } = useAuth();
  const [placement, setPlacement] = useState<StoredPlacement | null>(null);

  useEffect(() => {
    setPlacement(loadPlacement(user?.id, "geometry"));
  }, [user?.id]);

  const prioritySet = new Set(placement?.priorityTopics ?? []);
  const priorityTitles = (placement?.priorityTopics ?? [])
    .map((slug) => getGeometryUnitLocalized(slug, lang)?.title ?? spine.find((u) => u.slug === slug)?.title)
    .filter(Boolean) as string[];

  return (
    <div className="min-h-screen pt-20" style={{ background: "var(--bg)" }}>
      <div className="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8 pt-10 pb-16">
        {/* Back + eyebrow */}
        <div className="flex items-center gap-3 mb-6">
          <Link href="/math" className="p-2 rounded-md transition-colors" style={{ background: "var(--bg-2)", border: "1px solid var(--line)", color: "var(--fg-2)" }}>
            <ArrowLeft className="w-4 h-4" />
          </Link>
          <div className="eyebrow">{mn ? "Курсууд" : "Courses"}</div>
        </div>

        <h1 className="serif" style={{ fontWeight: 400, fontSize: "clamp(36px, 5vw, 60px)", letterSpacing: "-0.04em", lineHeight: 1, color: "var(--fg)" }}>
          {mn ? "Геометр" : "Geometry"}
        </h1>
        <p className="mt-4 mb-8" style={{ color: "var(--fg-1)", fontSize: 17, maxWidth: "56ch" }}>
          {mn
            ? "Энэ курсын бүлгүүд: үндэс (цэг, шулуун, өнцөг), сэтгэхүй ба баталгаа, параллель ба перпендикуляр шулуун, гурвалжин ба тэнцүү байдал, гурвалжин доторх хамаарлууд, дөрвөн өнцөгт ба олон өнцөгт, төстэй байдал, тэгш өнцөгт гурвалжин ба тригонометр, тойрог, талбай ба периметр, гадаргуугийн талбай ба эзэлхүүн, хувиргалт, координатын геометр. Бүлэг бүрийг интерактив, өөрийгөө шалгадаг хичээлүүдээр сууриас нь зааж өгнө."
            : "A complete geometry course, taught from the very beginning — no prior geometry assumed. One continuous track: every unit names what it builds on, every term is defined before it's used, and every idea comes with a figure you can touch."}
        </p>

        {/* Placement CTA / summary */}
        {placement ? (
          <Link href="/math/geometry/placement" className="card-edit p-4 mb-8 flex items-center gap-4" style={{ textDecoration: "none", borderColor: "var(--accent-line)", background: "var(--accent-wash)" }}>
            <span className="grid h-9 w-9 flex-shrink-0 place-items-center rounded-full" style={{ background: "var(--accent)", color: "var(--accent-ink, #fff)" }}>
              <Sparkles className="h-4.5 w-4.5" />
            </span>
            <div className="flex-1 min-w-0">
              <p className="serif" style={{ fontSize: 16, color: "var(--fg)" }}>
                {mn ? <>Таны түвшин: <b style={{ color: "var(--accent)" }}>{placement.level}</b></> : <>You&apos;re at the <b style={{ color: "var(--accent)" }}>{placement.level}</b> level</>}
              </p>
              <p className="text-[13px] mt-0.5" style={{ color: "var(--fg-2)" }}>
                {priorityTitles.length > 0
                  ? (mn ? <>Түрүүнд анхаарах зүйлс: <b>{priorityTitles.slice(0, 3).join(", ")}</b> — доор тэмдэглэсэн.</> : <>Focus first on <b>{priorityTitles.slice(0, 3).join(", ")}</b> — marked below.</>)
                  : (mn ? <>Та бүх сэдэвт хүчтэй байна. Хүссэн үедээ дахин өгөөрэй.</> : <>You&apos;re strong across the board. Retake anytime.</>)}
              </p>
            </div>
            <span className="mono text-[11px] flex-shrink-0" style={{ color: "var(--accent)" }}>{mn ? "Дахин өгөх →" : "Retake →"}</span>
          </Link>
        ) : (
          <Link href="/math/geometry/placement" className="card-edit p-4 mb-8 flex items-center gap-4" style={{ textDecoration: "none", borderColor: "var(--accent-line)", background: "var(--accent-wash)" }}>
            <span className="grid h-9 w-9 flex-shrink-0 place-items-center rounded-full" style={{ background: "var(--accent)", color: "var(--accent-ink, #fff)" }}>
              <Sparkles className="h-4.5 w-4.5" />
            </span>
            <div className="flex-1 min-w-0">
              <p className="serif" style={{ fontSize: 16, color: "var(--fg)" }}>{mn ? "Түвшин тогтоох тест өгөх" : "Take the placement test"}</p>
              <p className="text-[13px] mt-0.5" style={{ color: "var(--fg-2)" }}>
                {mn ? "Богино дасан зохицдог тест таны түвшинг тогтоож, танд хамгийн чухал бүлгүүдийг тэмдэглэнэ." : "A quick adaptive test finds your level and marks the units most important for you."}
              </p>
            </div>
            <ArrowRight className="h-4 w-4 flex-shrink-0" style={{ color: "var(--accent)" }} />
          </Link>
        )}

        <CoursePersonalization context="course:geometry" />

        {/* The spine */}
        <div className="eyebrow mb-4">{mn ? `Хөтөлбөр — ${spine.length} бүлэг, дарааллаар` : "The course — 13 units, in order"}</div>
        <ol className="space-y-3">
          {spine.map((u) => {
            const unit = u.live ? getGeometryUnitLocalized(u.slug, lang) : null;
            const cardTitle = unit?.title ?? u.title;
            const cardBlurb = unit?.blurb ?? u.blurb;
            const important = prioritySet.has(u.slug);
            return u.live ? (
              <li key={u.slug}>
                <TopicLink courseKey="geometry" topicSlug={u.slug}                   href={`/math/geometry/${u.slug}`}
                  className="card-edit p-5 flex items-start gap-4 transition-colors"
                  style={{ textDecoration: "none", ...(important ? { borderColor: "var(--accent-line)" } : {}) }}
                  onMouseEnter={(e) => {
                    (e.currentTarget as HTMLAnchorElement).style.borderColor = "var(--accent-line)";
                    (e.currentTarget as HTMLAnchorElement).style.background = "var(--accent-wash)";
                  }}
                  onMouseLeave={(e) => {
                    (e.currentTarget as HTMLAnchorElement).style.borderColor = important ? "var(--accent-line)" : "";
                    (e.currentTarget as HTMLAnchorElement).style.background = "";
                  }}
                >
                  <span className="mono text-[11px] flex-shrink-0 tabular mt-1" style={{ color: "var(--accent)", letterSpacing: "0.04em", minWidth: 24 }}>
                    {String(u.unit).padStart(2, "0")}
                  </span>
                  <span className="flex-1 min-w-0">
                    <span className="flex items-center gap-2 flex-wrap">
                      <span className="serif" style={{ fontWeight: 400, fontSize: 18, letterSpacing: "-0.01em", color: "var(--fg)" }}>
                        {cardTitle}
                      </span>
                      {important && (
                        <span className="rounded-full px-2 py-0.5 text-[10px] font-medium" style={{ background: "var(--accent-wash)", border: "1px solid var(--accent-line)", color: "var(--accent)" }}>
                          {mn ? "Танд чухал зүйл" : "Important for you"}
                        </span>
                      )}
                    </span>
                    <span className="block mt-1 text-[13px]" style={{ color: "var(--fg-2)" }}>
                      <MathText text={cardBlurb} />
                    </span>
                  </span>
                  <span className="mono text-[10px] uppercase mt-1 flex-shrink-0" style={{ color: "var(--accent)", letterSpacing: "0.08em" }}>
                    {mn ? "Эхлэх" : "Start"}
                  </span>
                </TopicLink>
              </li>
            ) : (
              <li key={u.slug}>
                <div className="card-edit p-5 flex items-start gap-4" style={{ opacity: 0.45, cursor: "default" }}>
                  <span className="mono text-[11px] flex-shrink-0 tabular mt-1" style={{ color: "var(--fg-3)", letterSpacing: "0.04em", minWidth: 24 }}>
                    {String(u.unit).padStart(2, "0")}
                  </span>
                  <span className="flex-1 min-w-0">
                    <span className="serif block" style={{ fontWeight: 400, fontSize: 18, letterSpacing: "-0.01em", color: "var(--fg)" }}>
                      {u.title}
                    </span>
                    <span className="block mt-1 text-[13px]" style={{ color: "var(--fg-2)" }}>
                      <MathText text={u.blurb} />
                    </span>
                  </span>
                  <span className="mono text-[10px] uppercase mt-1 flex-shrink-0" style={{ color: "var(--fg-3)", letterSpacing: "0.08em" }}>
                    {mn ? "Удахгүй" : "Soon"}
                  </span>
                </div>
              </li>
            );
          })}
        </ol>
      </div>
    </div>
  );
}
