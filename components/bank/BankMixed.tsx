"use client";

import { useEffect, useMemo, useState } from "react";
import Link from "next/link";
import { ArrowLeft, RefreshCw } from "lucide-react";
import WorksheetBuilder from "@/components/pdf/WorksheetBuilder";
import { useAuth } from "@/lib/auth-context";
import { formAnswerMode } from "@/lib/bank-answer";
import { useLang } from "@/lib/lang-context";
import { type BankTopic, localizeTopic } from "@/lib/problem-bank";
import { catalogSubject, maxSheets, pickSheets } from "@/lib/worksheet";
import { ExerciseRow } from "./BankBrowser";
import { type BankChrome, defaultBankChrome } from "./bank-chrome";

// Mixed practice on screen: a generated set across the topics the student
// ticks, answered in place. Same picker as the PDF generator, so "easier
// first, no repeats" holds here too, and every problem keeps its own button
// for a similar one.

const COUNTS = [10, 20, 30];

export default function BankMixed({ topic: topicEn, topicMn, chrome }: { topic: BankTopic; topicMn: BankTopic | null; chrome?: BankChrome }) {
  const { lang } = useLang();
  const mn = lang === "mn";
  const topic = useMemo(() => (mn ? localizeTopic(topicEn, topicMn) : topicEn), [mn, topicEn, topicMn]);
  const catalog = useMemo(() => catalogSubject(topicEn, topicMn), [topicEn, topicMn]);
  const c = chrome ?? defaultBankChrome(topic);
  const { user } = useAuth();
  const all = topicEn.units.map((u) => u.id);
  const [units, setUnits] = useState<string[]>(all);
  const [count, setCount] = useState(10);
  // Chosen after mount: the page is prebuilt, so a random draw during render
  // would not match the HTML that was sent.
  const [seed, setSeed] = useState<number | null>(null);
  useEffect(() => setSeed(Math.floor(Math.random() * 2 ** 32)), []);

  const fits = maxSheets(catalog.units.filter((u) => units.includes(u.id)).flatMap((u) => u.pools), count) > 0;
  const picks = useMemo(
    () => (seed === null || !fits ? [] : pickSheets(topic, all.filter((u) => units.includes(u)), count, 1, seed)?.[0] ?? []),
    // eslint-disable-next-line react-hooks/exhaustive-deps
    [topic, units, count, seed, fits],
  );
  const unitTitle = new Map(topic.units.map((u) => [u.id, u.title]));

  const chip = (on: boolean) =>
    on
      ? { background: "var(--accent-wash)", border: "1px solid var(--accent)", color: "var(--accent)" }
      : { background: "transparent", border: "1px solid var(--line)", color: "var(--fg-2)" };

  return (
    <div className="min-h-screen pt-20" style={{ background: "var(--bg)" }}>
      <div className="mx-auto max-w-3xl px-4 pb-20 pt-10 sm:px-6 lg:px-8">
        <div className="mb-6 flex items-center gap-3">
          <Link href={c.topicBase} aria-label={mn ? "Буцах" : "Back"} className="rounded-md p-2" style={{ background: "var(--bg-2)", border: "1px solid var(--line)", color: "var(--fg-2)" }}>
            <ArrowLeft className="h-4 w-4" />
          </Link>
          <div className="eyebrow">{mn && c.eyebrowMn ? c.eyebrowMn : c.eyebrow} · {topic.title}</div>
        </div>

        <div className="flex flex-wrap items-start justify-between gap-4">
          <h1 className="serif" style={{ fontWeight: 400, fontSize: "clamp(30px, 5vw, 48px)", letterSpacing: "-0.04em", lineHeight: 1.05, color: "var(--fg)" }}>
            {mn ? "Холимог дасгал" : "Mixed practice"}
          </h1>
          <WorksheetBuilder subjects={[catalog]} />
        </div>
        <p className="mt-3" style={{ color: "var(--fg-1)", fontSize: 15.5, maxWidth: "58ch" }}>
          {mn
            ? "Сонгосон сэдвүүдийн бодлого холилдож, хялбараас хүнд рүү эрэмбэлэгдэнэ. Бодлого бүрийн хажуугийн товчоор ижил төрлийн өөр бодлого гаргана."
            : "Problems from the topics you choose, mixed together, easier ones first. The button beside each problem gives you a similar one."}
        </p>

        <div className="mt-6 flex flex-wrap gap-2">
          {topic.units.map((u) => {
            const on = units.includes(u.id);
            return (
              <button
                key={u.id}
                type="button"
                aria-pressed={on}
                // The last ticked topic stays: an empty set has nothing to show.
                onClick={() => setUnits((p) => (on ? (p.length > 1 ? p.filter((x) => x !== u.id) : p) : [...p, u.id]))}
                className="rounded-lg px-3 py-2 text-left text-[13px]"
                style={chip(on)}
              >
                {u.title}
              </button>
            );
          })}
        </div>
        <div className="mt-4 flex flex-wrap items-center gap-2">
          {COUNTS.map((k) => (
            <button key={k} type="button" aria-pressed={count === k} onClick={() => setCount(k)} className="rounded-lg px-3 py-2 text-[13px]" style={chip(count === k)}>
              {mn ? `${k} бодлого` : `${k} problems`}
            </button>
          ))}
          <button type="button" onClick={() => setSeed(Math.floor(Math.random() * 2 ** 32))} className="btn btn-line ml-auto">
            <RefreshCw className="h-3.5 w-3.5" /> {mn ? "Шинэ багц гаргах" : "New set"}
          </button>
        </div>

        <div className="mt-6" style={{ borderTop: "1px solid var(--line)" }}>
          {picks.map(({ form, vi }, i) => (
            <ExerciseRow
              key={`${seed}:${form.unit}:${form.id}:${vi}`}
              topic={topic}
              form={form}
              mode={formAnswerMode(form)}
              initialIndex={vi}
              number={i + 1}
              userId={user?.id}
              mn={mn}
              label={unitTitle.get(form.unit)}
            />
          ))}
        </div>
      </div>
    </div>
  );
}
