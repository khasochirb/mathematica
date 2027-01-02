"use client";

import Link from "next/link";
import { useLang } from "@/lib/lang-context";

// For a visitor who does not know where to begin: any test will do, because
// its results name the topics to work on. Used on the landing page and at the
// top of the problem bank.

export const TAKE_ANY_TEST = {
  title: { en: "Don't know where to start?", mn: "Хаанаас эхлэхээ мэдэхгүй байна уу?" },
  body: {
    en: "Take any test. Your results show which topic to begin with.",
    mn: "Дурын нэг тест өгөөд үзээрэй. Ямар сэдвээс эхлэхээ үр дүнгээсээ харна.",
  },
};

const TESTS = [
  { href: "/math/placement/mid", label: { en: "Grades 6-9", mn: "6-9-р анги" } },
  { href: "/math/placement/high", label: { en: "Grades 10-12", mn: "10-12-р анги" } },
  { href: "/practice/esh/test", label: { en: "ЭШ", mn: "ЭШ" } },
  { href: "/practice/sat/test", label: { en: "SAT", mn: "SAT" } },
  { href: "/practice/ib/test", label: { en: "IB", mn: "IB" } },
];

export function TestLinks({ className = "" }: { className?: string }) {
  const l = useLang().lang === "mn" ? "mn" : "en";
  return (
    <div className={`flex flex-wrap gap-2 ${className}`}>
      {TESTS.map((t) => (
        <Link key={t.href} href={t.href} className="btn btn-line text-[13px]">
          {t.label[l]}
        </Link>
      ))}
    </div>
  );
}

export default function TakeAnyTest() {
  const l = useLang().lang === "mn" ? "mn" : "en";
  return (
    <section
      className="flex flex-col lg:flex-row lg:items-center justify-between gap-4 rounded-[14px] p-5 mb-10"
      style={{ background: "var(--accent-wash)", border: "1px solid var(--accent-line)" }}
    >
      <div>
        <h2 className="title text-[18px]" style={{ color: "var(--fg)", textWrap: "balance" }}>
          {TAKE_ANY_TEST.title[l]}
        </h2>
        <p className="mt-1 text-[14px]" style={{ color: "var(--fg-1)" }}>
          {TAKE_ANY_TEST.body[l]}
        </p>
      </div>
      <TestLinks className="shrink-0" />
    </section>
  );
}
