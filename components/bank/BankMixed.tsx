"use client";

import { useEffect, useMemo, useState } from "react";
import Link from "next/link";
import { ArrowLeft, RefreshCw } from "lucide-react";
import WorksheetBuilder from "@/components/pdf/WorksheetBuilder";
import { useAuth } from "@/lib/auth-context";
import { useLang } from "@/lib/lang-context";
import { fetchWithAuth } from "@/lib/api";
import { type BankOutline, MIXED_COUNTS, type MixedSet } from "@/lib/bank-payload";
import { localizeTopic } from "@/lib/problem-bank";
import { type CatalogSubject, maxSheets } from "@/lib/worksheet";
import { BankHint, PROBLEM_GRID, ProblemCell } from "./BankBrowser";
import { type BankChrome, defaultBankChrome } from "./bank-chrome";

// Mixed practice on screen: a generated set across the topics the student
// ticks, answered in place. Same picker as the PDF generator, so "easier
// first, no repeats" holds here too, and every problem keeps its own button
// for a similar one. The server picks (/api/bank/mixed) and sends only the
// problems of the set, in both languages, so switching language keeps it.

export default function BankMixed({ topic, catalog, chrome }: { topic: BankOutline; catalog: CatalogSubject; chrome?: BankChrome }) {
  const { lang } = useLang();
  const mn = lang === "mn";
  const title = (mn && topic.titleMn) || topic.title;
  const c = chrome ?? defaultBankChrome(topic);
  const { user } = useAuth();
  const all = topic.units.map((u) => u.id);
  const [units, setUnits] = useState<string[]>(all);
  const [count, setCount] = useState(40);
  // Chosen after mount: the page is prebuilt, so a random draw during render
  // would not match the HTML that was sent.
  const [seed, setSeed] = useState<number | null>(null);
  useEffect(() => setSeed(Math.floor(Math.random() * 2 ** 32)), []);

  const fits = maxSheets(catalog.units.filter((u) => units.includes(u.id)).flatMap((u) => u.pools), count) > 0;
  const asked = topic.units.filter((u) => units.includes(u.id)).map((u) => u.id).join(",");
  const query = seed === null || !fits ? null : new URLSearchParams({ topic: topic.slug, units: asked, count: String(count), seed: String(seed) }).toString();
  const [got, setGot] = useState<{ query: string; set: MixedSet } | null>(null);
  const [failed, setFailed] = useState(false);
  const [attempt, setAttempt] = useState(0);
  useEffect(() => {
    if (!query) return;
    const ctl = new AbortController();
    setFailed(false);
    // A short wait, so ticking three topics in a row asks once.
    const timer = setTimeout(async () => {
      try {
        const res = await fetchWithAuth(`/api/bank/mixed?${query}`, { signal: ctl.signal });
        if (!res.ok) throw new Error(String(res.status));
        const set = (await res.json()) as MixedSet;
        if (!ctl.signal.aborted) setGot({ query, set });
      } catch {
        if (!ctl.signal.aborted) setFailed(true);
      }
    }, got ? 250 : 0);
    return () => {
      clearTimeout(timer);
      ctl.abort();
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [query, attempt]);
  const waiting = !!query && got?.query !== query && !failed;
  const shown = useMemo(() => (got && { topic: mn ? localizeTopic(got.set.topic, got.set.topicMn) : got.set.topic, picks: got.set.picks }), [got, mn]);

  const chip = (on: boolean) =>
    on
      ? { background: "var(--accent-wash)", border: "1px solid var(--accent)", color: "var(--accent)" }
      : { background: "transparent", border: "1px solid var(--line)", color: "var(--fg-2)" };

  return (
    <div className="min-h-screen pt-20" style={{ background: "var(--bg)" }}>
      <div className="mx-auto max-w-6xl px-4 pb-20 pt-6 sm:px-6 lg:px-8">
        <div className="mb-4 flex items-center gap-3">
          <Link href={c.topicBase} aria-label={mn ? "Буцах" : "Back"} className="rounded-md p-2" style={{ background: "var(--bg-2)", border: "1px solid var(--line)", color: "var(--fg-2)" }}>
            <ArrowLeft className="h-4 w-4" />
          </Link>
          <div className="eyebrow">{mn && c.eyebrowMn ? c.eyebrowMn : c.eyebrow} · {title}</div>
        </div>

        <div className="flex flex-wrap items-center justify-between gap-x-6 gap-y-3">
          <h1 className="serif" style={{ fontWeight: 400, fontSize: "clamp(26px, 3.4vw, 36px)", letterSpacing: "-0.03em", lineHeight: 1.1, color: "var(--fg)" }}>
            {mn ? "Холимог дасгал" : "Mixed practice"}
          </h1>
          <WorksheetBuilder subjects={[catalog]} />
        </div>
        <div className="mt-4 flex flex-wrap gap-1.5">
          {topic.units.map((u) => {
            const on = units.includes(u.id);
            return (
              <button
                key={u.id}
                type="button"
                aria-pressed={on}
                // The last ticked topic stays: an empty set has nothing to show.
                onClick={() => setUnits((p) => (on ? (p.length > 1 ? p.filter((x) => x !== u.id) : p) : [...p, u.id]))}
                className="rounded-lg px-2.5 py-1.5 text-left text-[12.5px]"
                style={chip(on)}
              >
                {(mn && u.titleMn) || u.title}
              </button>
            );
          })}
        </div>
        <div className="mt-3 flex flex-wrap items-center gap-2">
          {MIXED_COUNTS.map((k) => (
            <button key={k} type="button" aria-pressed={count === k} onClick={() => setCount(k)} className="rounded-lg px-2.5 py-1.5 text-[12.5px]" style={chip(count === k)}>
              {mn ? `${k} бодлого` : `${k} problems`}
            </button>
          ))}
          <button type="button" onClick={() => setSeed(Math.floor(Math.random() * 2 ** 32))} className="btn btn-line ml-auto">
            <RefreshCw className="h-3.5 w-3.5" /> {mn ? "Шинэ багц гаргах" : "New set"}
          </button>
        </div>

        <BankHint mn={mn} />
        <div aria-busy={waiting} className={`mt-3 pt-3 ${PROBLEM_GRID}`} style={{ borderTop: "1.5px solid var(--accent)", opacity: waiting && shown ? 0.45 : 1 }}>
          {!failed && shown?.picks.map(({ form: fi, variantId }, i) => {
            const form = shown.topic.forms[fi];
            return (
              <ProblemCell
                key={`${got!.query}:${fi}:${variantId}`}
                topic={shown.topic}
                form={form}
                initialIndex={form.variants.findIndex((v) => v.id === variantId)}
                number={String(i + 1)}
                userId={user?.id}
                mn={mn}
              />
            );
          })}
        </div>
        {waiting && !shown && (
          <p role="status" className="py-6 text-[14px]" style={{ color: "var(--fg-2)" }}>
            {mn ? "Бодлого сонгож байна…" : "Choosing problems…"}
          </p>
        )}
        {failed && (
          <div role="alert" className="flex flex-wrap items-center gap-3 py-6 text-[14px]" style={{ color: "var(--fg-1)" }}>
            {mn ? "Бодлогыг ачаалж чадсангүй. Интернэт холболтоо шалгаад дахин оролдоно уу." : "The problems did not load. Check your connection and try again."}
            <button type="button" className="btn btn-line" onClick={() => setAttempt((n) => n + 1)}>
              {mn ? "Дахин оролдох" : "Try again"}
            </button>
          </div>
        )}
      </div>
    </div>
  );
}
