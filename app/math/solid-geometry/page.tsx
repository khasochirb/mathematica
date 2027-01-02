"use client";

import MathText from "@/components/esh/MathText";
import Link from "next/link";
import TopicLink from "@/components/genmath/TopicLink";
import { ArrowLeft } from "lucide-react";
import { getSolidGeoSpine, getSolidGeoUnitLocalized } from "@/lib/genmath-data/solid-geometry";
import { useLang } from "@/lib/lang-context";
import CoursePersonalization from "@/components/course/CoursePersonalization";
import CoursePlacementCta from "@/components/course/CoursePlacementCta";

// The Solid Geometry (stereometry) course hub — Geometry 2: lines & planes
// in space, then the five solid families (prism, pyramid, cylinder, cone,
// sphere), cross-sections, similar-solid scaling, and the extract-the-flat-
// triangle exam strategy. Full ЭШ stereometry scope; SAT/IB volume and
// surface questions ride along. A diagram on nearly every step.
export default function SolidGeoCoursePage() {
  const spine = getSolidGeoSpine();
  const { lang } = useLang();
  const mn = lang === "mn";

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

        <h1 className="title" style={{ fontSize: "clamp(27px, 4.2vw, 42px)", letterSpacing: "-0.01em", lineHeight: 1.05, color: "var(--fg)" }}>
          {mn ? "Огторгуйн геометр" : "Solid Geometry"}
        </h1>
        <p className="mt-4 mb-8" style={{ color: "var(--fg-1)", fontSize: 17, maxWidth: "56ch" }}>
          {mn
            ? "Энэ курсын бүлгүүд: огторгуй дахь шулуун ба хавтгай, призм ба куб, пирамид, цилиндр ба конус, бөмбөрцөг, огтлол ба төстэй биет. Бүлэг бүрийг интерактив, өөрийгөө шалгадаг хичээлүүдээр сууриас нь зааж өгнө."
            : "Geometry, off the page: how lines and planes behave in space, then the five solid families — prisms, pyramids, cylinders, cones, spheres — their surfaces and volumes, the cuts that reveal them, and the scaling law (k, k², k³) that runs them all. Every 3D problem hides a flat right triangle; this course teaches you to find it, with a diagram at nearly every step."}
        </p>

        <CoursePlacementCta
          namespace="solid-geometry"
          href="/math/solid-geometry/placement"
          unitTitle={(s) => getSolidGeoUnitLocalized(s, lang)?.title ?? spine.find((u) => u.slug === s)?.title}
        />

        <CoursePersonalization context="course:solid-geometry" />

        {/* The spine */}
        <div className="eyebrow mb-4">{mn ? `Хөтөлбөр — ${spine.length} бүлэг, дарааллаар` : "The course — 6 units, in order"}</div>
        <ol className="space-y-3">
          {spine.map((u) => {
            const unit = u.live ? getSolidGeoUnitLocalized(u.slug, lang) : null;
            const cardTitle = unit?.title ?? u.title;
            const cardBlurb = unit?.blurb ?? u.blurb;
            return u.live ? (
              <li key={u.slug}>
                <TopicLink courseKey="solid-geometry" topicSlug={u.slug}                   href={`/math/solid-geometry/${u.slug}`}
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
                  <span className="meta text-[12px] flex-shrink-0 tabular mt-1" style={{ color: "var(--accent)", minWidth: 24 }}>
                    {String(u.unit).padStart(2, "0")}
                  </span>
                  <span className="flex-1 min-w-0">
                    <span className="title block" style={{ fontSize: 17, letterSpacing: "-0.01em", color: "var(--fg)" }}>
                      {cardTitle}
                    </span>
                    <span className="block mt-1 text-[13px]" style={{ color: "var(--fg-2)" }}>
                      <MathText text={cardBlurb} />
                    </span>
                  </span>
                  <span className="meta text-[12px] mt-1 flex-shrink-0" style={{ color: "var(--accent)" }}>
                    {mn ? "Эхлэх" : "Start"}
                  </span>
                </TopicLink>
              </li>
            ) : (
              <li key={u.slug}>
                <div className="card-edit p-5 flex items-start gap-4" style={{ opacity: 0.45, cursor: "default" }}>
                  <span className="meta text-[12px] flex-shrink-0 tabular mt-1" style={{ color: "var(--fg-3)", minWidth: 24 }}>
                    {String(u.unit).padStart(2, "0")}
                  </span>
                  <span className="flex-1 min-w-0">
                    <span className="title block" style={{ fontSize: 17, letterSpacing: "-0.01em", color: "var(--fg)" }}>
                      {u.title}
                    </span>
                    <span className="block mt-1 text-[13px]" style={{ color: "var(--fg-2)" }}>
                      <MathText text={u.blurb} />
                    </span>
                  </span>
                  <span className="meta text-[12px] mt-1 flex-shrink-0" style={{ color: "var(--fg-3)" }}>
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
