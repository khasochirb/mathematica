"use client";

import { useLang } from "@/lib/lang-context";
import { chrome } from "@/lib/i18n/chrome";

import { useState, useEffect } from "react";
import Link from "next/link";
import { ArrowLeft, ArrowRight, Play, Lock } from "lucide-react";
import { eshCoursesByDomain, liveUnitCount, totalUnitCount } from "@/lib/esh-course";
import topicsData from "@/data/learn/topics.json";
import EshLevelAdvisor from "@/components/esh/course/EshLevelAdvisor";
import ComingSoonBadge from "@/components/ComingSoonBadge";
import { useAuth } from "@/lib/auth-context";
import { useUpgradeModal } from "@/lib/upgrade-modal-context";

export default function LearnPage() {
  const { lang } = useLang();
  const upgrade = useUpgradeModal();
  const { user, loading } = useAuth();
  const [mounted, setMounted] = useState(false);

  useEffect(() => setMounted(true), []);

  // Auth wall for anonymous users — full-page card with sign-in/sign-up CTAs.
  if (mounted && !loading && !user) {
    return (
      <div className="min-h-screen pt-20" style={{ background: "var(--bg)" }}>
        <div className="max-w-xl mx-auto px-4 sm:px-6 lg:px-8 py-16">
          <Link
            href="/practice/esh"
            className="btn btn-ghost mb-8 inline-flex"
            style={{ padding: "8px 10px" }}
            aria-label={chrome("Back", lang)}
          >
            <ArrowLeft className="w-4 h-4" />
          </Link>
          <div
            className="card-edit p-8 text-center"
            style={{ background: "var(--bg-1)" }}
          >
            <div
              className="w-12 h-12 rounded-md flex items-center justify-center mx-auto mb-5"
              style={{
                background: "var(--accent-wash)",
                border: "1px solid var(--accent-line)",
                color: "var(--accent)",
              }}
            >
              <Lock className="w-5 h-5" />
            </div>
            <div className="eyebrow mb-2">БҮРТГҮҮЛСЭН ХЭРЭГЛЭГЧДЭД</div>
            <h1
              className="title"
              style={{
                fontSize: 24,
                letterSpacing: "-0.02em",
                color: "var(--fg)",
                lineHeight: 1.1,
              }}
            >
              Сэдвээр{" "}
              <em className="title-em" style={{ color: "var(--accent)" }}>
                суралцах
              </em>
            </h1>
            <p
              className="text-[14px] mt-4 mb-6"
              style={{ color: "var(--fg-2)" }}
            >
              Сэдэв бүрийн томьёо, зөвлөгөө, материалыг үзэхийн тулд бүртгүүлнэ
              үү. Бүртгүүлэх нь үнэгүй.
            </p>
            <div className="flex gap-2 justify-center">
              <Link
                href={`/sign-in?next=${encodeURIComponent("/practice/esh/learn")}`}
                className="btn btn-line"
              >
                Нэвтрэх
              </Link>
              <Link href="/sign-up" className="btn btn-primary">
                Бүртгүүлэх
              </Link>
            </div>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen pt-20" style={{ background: "var(--bg)" }}>
      <div className="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8 pt-10 pb-12">
        {/* Header */}
        <div className="flex items-center gap-3 mb-6">
          <Link
            href="/practice/esh"
            className="p-2 rounded-md transition-colors"
            style={{ background: "var(--bg-2)", border: "1px solid var(--line)", color: "var(--fg-2)" }}
          >
            <ArrowLeft className="w-4 h-4" />
          </Link>
          <div className="eyebrow">ЭШ · Суралцах</div>
        </div>

        <h1
          className="title"
          style={{
            fontSize: "clamp(34px, 5vw, 50px)",
            letterSpacing: "-0.04em",
            lineHeight: 0.98,
            color: "var(--fg)",
          }}
        >
          Сэдвээр <em className="title-em" style={{ color: "var(--accent)" }}>суралцах</em>.
        </h1>
        <p className="mt-4 max-w-2xl" style={{ fontSize: 17, lineHeight: 1.55, color: "var(--fg-1)" }}>
          Сэдэв бүр өөрийн курстэй: хичээл, дадлага, өөрийгөө шалгах тест, дээр
          нь гол томьёоны хураангуй.
        </p>

        {/* Coming-soon disclosure — video lessons are the next layer on top of the current text content. */}
        <button
          type="button"
          onClick={() =>
            upgrade.open({
              source: "coming_soon_suraltsah",
              title: "Видео хичээл удахгүй",
              description:
                "Сэдэв тус бүрт зориулсан видео хичээл бэлдэж байна. Имэйлээ үлдээвэл эхэлмэгц мэдэгдэнэ.",
            })
          }
          className="mt-6 w-full sm:w-auto inline-flex items-center gap-3 rounded-md p-3 pr-4 transition-colors text-left"
          style={{
            background: "var(--bg-2)",
            border: "1px solid var(--line)",
          }}
        >
          <span
            className="w-8 h-8 rounded-md flex items-center justify-center shrink-0"
            style={{
              background: "var(--bg)",
              border: "1px solid var(--line)",
              color: "var(--fg-2)",
            }}
          >
            <Play className="w-3.5 h-3.5" />
          </span>
          <span className="flex-1 min-w-0">
            <span className="flex items-center gap-2">
              <ComingSoonBadge variant="inline" />
              <span
                className="meta text-[12px]"
                style={{ color: "var(--fg-3)" }}
              >
                Видео хичээл
              </span>
            </span>
            <span className="block text-[13px] mt-1" style={{ color: "var(--fg-1)" }}>
              Сэдэв тус бүрийн видео хичээл удахгүй. Имэйлээ үлдээх үү?
            </span>
          </span>
          <span
            className="meta text-[12px] shrink-0"
            style={{ color: "var(--accent)" }}
          >
            Мэдэгдэх →
          </span>
        </button>

        {/* Readiness routing: below ~650 → General Math first. */}
        <EshLevelAdvisor />

        {/* Five MAIN topics — the ministry's strands — each with its
            subtopic courses. The flat 14-card grid used to put Logarithms
            next to Probability as equals; the strand layer is how the
            curriculum (and the exam) actually group them. */}
        {eshCoursesByDomain().map(({ domain, courses }, di) => {
          if (courses.length === 0) return null;
          return (
            <section key={domain.key} className="mt-12">
              <div className="flex items-baseline justify-between gap-4 flex-wrap">
                <div>
                  <div className="meta text-[12px]" style={{ color: "var(--fg-3)" }}>
                    {String(di + 1).padStart(2, "0")} · ҮНДСЭН СЭДЭВ
                  </div>
                  <h2 className="title mt-1" style={{ fontSize: 24, letterSpacing: "-0.02em", color: "var(--fg)" }}>
                    {domain.titleMn}
                  </h2>
                </div>
                <span className="meta text-[12px]" style={{ color: "var(--fg-3)" }}>
                  {courses.length} дэд сэдэв
                </span>
              </div>
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-3 mt-4">
                {courses.map((course, i) => {
                  const data = (topicsData as Record<string, { title: string; overview: string; formulas: unknown[]; tips: unknown[] }>)[course.topic];
                  const topic = { value: course.topic };

                  const title = course.title;
                  const overview = course.intro;
                  const live = liveUnitCount(topic.value);
                  const total = totalUnitCount(topic.value);

                  return (
                    <Link
                      key={topic.value}
                      href={`/practice/esh/learn/${topic.value}`}
                      className="card-edit p-5 group"
                    >
                      <div className="flex items-start justify-between mb-3">
                        <div className="meta text-[12px]" style={{ color: "var(--fg-3)" }}>
                          {String(di + 1)}.{String(i + 1)} · ДЭД СЭДЭВ
                        </div>
                        <ArrowRight className="w-4 h-4" style={{ color: "var(--fg-3)" }} />
                      </div>
                <h3 className="title" style={{ fontSize: 19, letterSpacing: "-0.02em", color: "var(--fg)" }}>
                  {title}
                </h3>
                <p className="meta text-[12px] mt-1" style={{ color: "var(--fg-3)" }}>
                  {course.titleMn}
                </p>
                <p className="text-[13px] mt-2 line-clamp-2" style={{ color: "var(--fg-2)" }}>
                  {overview}
                </p>
                <div className="flex items-center gap-4 mt-4">
                  {total > 0 && (
                    <div className="flex items-baseline gap-1">
                      <span
                        className="title tabular"
                        style={{
                          fontSize: 17,
                          color: live > 0 ? "var(--accent)" : "var(--fg-3)",
                          letterSpacing: "-0.02em",
                        }}
                      >
                        {live}/{total}
                      </span>
                      <span className="meta text-[12px]" style={{ color: "var(--fg-3)" }}>
                        нэгж бэлэн
                      </span>
                    </div>
                  )}
                        {data && (
                          <div className="flex items-baseline gap-1">
                            <span className="title tabular" style={{ fontSize: 17, color: "var(--accent)", letterSpacing: "-0.02em" }}>
                              {data.formulas.length}
                            </span>
                            <span className="meta text-[12px]" style={{ color: "var(--fg-3)" }}>
                              томьёо
                            </span>
                          </div>
                        )}
                      </div>
                    </Link>
                  );
                })}
              </div>
            </section>
          );
        })}
      </div>
    </div>
  );
}
