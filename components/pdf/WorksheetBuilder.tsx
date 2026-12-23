"use client";

import { useEffect, useMemo, useRef, useState } from "react";
import Link from "next/link";
import { Check, Download, FileText, Loader2, Printer, RefreshCw, X } from "lucide-react";
import { useLang } from "@/lib/lang-context";
import { useAuth } from "@/lib/auth-context";
import { fetchWithAuth } from "@/lib/api";
import type { SetSource } from "@/lib/pdf/options";
import { type CatalogSubject, BANK_COUNT_CHOICES, COUNT_CHOICES, DEFAULT_BANK_COUNT, DEFAULT_COUNT, MAX_SHEETS, maxSheets } from "@/lib/worksheet";

// The worksheet generator: pick a subject and a topic (or a mix, or an exam),
// how many different PDFs, how long, and the language. Each PDF of a set has
// the same kinds of problems with different numbers (lib/worksheet.ts). The
// server renders one PDF per request, so they arrive one by one.

type Style = "topics" | "mixed" | "exam";
type Sheet =
  | { state: "wait" }
  | { state: "ready"; href: string; name: string }
  | { state: "failed"; fallback?: string };

const L = {
  mn: {
    button: "PDF бэлдэх",
    title: "Дасгалын PDF бэлдэх",
    subject: "Анги, хичээл",
    what: "Юуг дасгалжуулах вэ?",
    topics: "Сэдвээр",
    mixed: "Холимог",
    exam: "Шалгалт",
    mixedNote: "Бүх сэдвийг хамарна.",
    layout: "Ямар хэлбэртэй вэ?",
    bank: "Бодлогын сан",
    sheetStyle: "Дасгалын хуудас",
    bankNote: "Олон бодлого, хоёр баганаар. Бодолтоо дэвтэр дээрээ бичнэ.",
    sheetNote: "Цөөн бодлого, хариу бичих хүрээтэй. Хуудсан дээр нь шууд бодно.",
    examNote: "Бүх сэдвийг хамарсан, хугацаатай, оноо бичих мөртэй шалгалт.",
    topicsNote: "Нэг эсвэл хэд хэдэн сэдэв сонгож болно.",
    sheets: "Хэдэн өөр PDF хэрэгтэй вэ?",
    sheetsNote: "PDF бүрд ижил төрлийн, өөр тоотой бодлого орно. Нэг ч бодлого давхардахгүй.",
    sheetsMax: (n: number) => `Энэ сонголтоор бодлого давхардуулахгүйгээр ${n} хүртэл PDF бэлдэнэ. Илүү олон хэрэгтэй бол бодлогын тоог цөөлөх эсвэл сэдэв нэмнэ үү.`,
    count: "Нэг PDF дэх бодлогын тоо",
    language: "Хэл",
    key: "Төгсгөлд нь хариу хавсаргах",
    space: "Бодолт бичих зай үлдээх",
    name: "Нэр, огнооны мөр",
    make: (n: number) => (n === 1 ? "PDF бэлдэх" : `${n} PDF бэлдэх`),
    pick: "Сэдвээ сонгоно уу",
    signIn: "PDF татахын тулд нэвтэрнэ үү.",
    signInGo: "Нэвтрэх",
    limited: "Нэг цагт 40-өөс олон PDF татах боломжгүй. Дараа дахин оролдоно уу.",
    sheet: (i: number, n: number) => (n === 1 ? "PDF" : `${i}-р хувилбар`),
    working: "Бэлдэж байна",
    save: "Татах",
    saveAll: "Бүгдийг татах",
    retry: "Дахин оролдох",
    failed: "Бэлдэж чадсангүй",
    print: "Хэвлэх хувилбар",
    again: "Өөр бодлогоор дахин бэлдэх",
    back: "Сонголтоо өөрчлөх",
    close: "Хаах",
  },
  en: {
    button: "Make PDFs",
    title: "Make practice PDFs",
    subject: "Subject",
    what: "What should it cover?",
    topics: "By topic",
    mixed: "Mixed",
    exam: "Exam",
    mixedNote: "Covers every topic.",
    layout: "Which layout?",
    bank: "Problem bank",
    sheetStyle: "Worksheet",
    bankNote: "Many problems in two columns. Work them in a notebook.",
    sheetNote: "Fewer problems, each with an answer box. Work on the page.",
    examNote: "One paper across every topic, with a time limit and a score line.",
    topicsNote: "Pick one topic or several.",
    sheets: "How many different PDFs?",
    sheetsNote: "Every PDF has the same kinds of problems with different numbers. No problem repeats.",
    sheetsMax: (n: number) => `This choice makes up to ${n} without repeating a problem. For more, use fewer problems or add a topic.`,
    count: "Problems in each PDF",
    language: "Language",
    key: "Answer key at the end",
    space: "Space for working",
    name: "Name and date line",
    make: (n: number) => (n === 1 ? "Make 1 PDF" : `Make ${n} PDFs`),
    pick: "Pick a topic",
    signIn: "Sign in to download PDFs.",
    signInGo: "Sign in",
    limited: "That's more than 40 PDFs in an hour. Try again later.",
    sheet: (i: number, n: number) => (n === 1 ? "PDF" : `Version ${i}`),
    working: "Preparing",
    save: "Download",
    saveAll: "Download all",
    retry: "Try again",
    failed: "Couldn't make this one",
    print: "Printable version",
    again: "Make new ones with other problems",
    back: "Change choices",
    close: "Close",
  },
};

function saveFile(href: string, name: string) {
  const a = document.createElement("a");
  a.href = href;
  a.download = name;
  document.body.appendChild(a);
  a.click();
  a.remove();
}

export default function WorksheetBuilder({
  subjects,
  unitId,
  className = "btn btn-line text-[13px]",
  label,
}: {
  /** One subject on its own pages; every subject on the bank's hub. */
  subjects: CatalogSubject[];
  /** Start with this topic ticked (a unit page). */
  unitId?: string;
  className?: string;
  label?: string;
}) {
  const { lang } = useLang();
  const mn = lang === "mn";
  const t = L[mn ? "mn" : "en"];
  const { user } = useAuth();
  const [open, setOpen] = useState(false);
  const [slug, setSlug] = useState(subjects.find((s) => s.slug === "8")?.slug ?? subjects[0].slug);
  const [style, setStyle] = useState<Style>("topics");
  const [picked, setPicked] = useState<string[]>(unitId ? [unitId] : []);
  const [n, setN] = useState(1);
  const [bank, setBank] = useState(true);
  const [sheetCount, setSheetCount] = useState<number>(DEFAULT_COUNT);
  const [bankCount, setBankCount] = useState<number>(DEFAULT_BANK_COUNT);
  const [wantLang, setWantLang] = useState<"mn" | "en" | null>(null);
  const [answers, setAnswers] = useState(true);
  const [space, setSpace] = useState(false);
  const [nameLine, setNameLine] = useState(true);
  const [sheets, setSheets] = useState<Sheet[] | null>(null);
  const [error, setError] = useState<"signIn" | "limited" | null>(null);
  // Bumped when a run is abandoned, so late answers do not land in a new set.
  const run = useRef(0);
  const seed = useRef(0);
  const hrefs = useRef<string[]>([]);

  const subject = subjects.find((s) => s.slug === slug) ?? subjects[0];
  const bilingual = subject.units.some((u) => u.titleMn);
  const pdfLang = bilingual ? wantLang ?? (mn ? "mn" : "en") : "en";
  const units = useMemo(
    () => (style === "topics" ? subject.units.filter((u) => picked.includes(u.id)) : subject.units),
    [style, subject, picked],
  );
  const pools = units.flatMap((u) => u.pools);
  const asBank = bank && style !== "exam";
  // Only the lengths this choice can fill; a small topic steps down.
  const fits = (c: number) => units.length === 0 || maxSheets(pools, c) > 0;
  const counts: readonly number[] = asBank ? BANK_COUNT_CHOICES : COUNT_CHOICES;
  const wanted = asBank ? bankCount : sheetCount;
  const count = [...counts].reverse().find((c) => c <= wanted && fits(c)) ?? counts[0];
  const max = units.length ? maxSheets(pools, count) : MAX_SHEETS;
  const making = Math.min(n, Math.max(max, 1));
  const busy = !!sheets?.some((s) => s.state === "wait") && !error;

  function drop() {
    run.current++;
    hrefs.current.forEach((h) => URL.revokeObjectURL(h));
    hrefs.current = [];
    setSheets(null);
    setError(null);
  }
  function close() {
    drop();
    setOpen(false);
  }
  // A link ending in #pdf (the hubs' "Practice PDFs" door) opens the dialog.
  useEffect(() => {
    if (window.location.hash === "#pdf") setOpen(true);
  }, []);
  useEffect(() => {
    if (!open) return;
    const onKey = (e: KeyboardEvent) => e.key === "Escape" && close();
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [open]);
  useEffect(() => () => hrefs.current.forEach((h) => URL.revokeObjectURL(h)), []);

  async function one(i: number, of: number, id: number): Promise<boolean> {
    const put = (s: Sheet) => run.current === id && setSheets((all) => all && all.map((x, k) => (k === i ? s : x)));
    put({ state: "wait" });
    const source: SetSource = {
      kind: "set",
      bank: subject.slug,
      units: style === "topics" ? units.map((u) => u.id) : [],
      style: style === "exam" ? "exam" : bank ? "bank" : "practice",
      count,
      seed: seed.current,
      sheet: i + 1,
      of,
    };
    try {
      const res = await fetchWithAuth("/api/pdf", {
        method: "POST",
        body: JSON.stringify({ ...source, lang: pdfLang, answers: answers ? "key" : "none", space: space && !asBank, nameLine, mode: "pdf" }),
      });
      if (run.current !== id) return false;
      if (res.ok && res.headers.get("content-type")?.includes("application/pdf")) {
        const href = URL.createObjectURL(await res.blob());
        hrefs.current.push(href);
        const name = (res.headers.get("content-disposition") ?? "").split("filename=")[1]?.replace(/["']/g, "").trim();
        put({ state: "ready", href, name: name || "MongolPotential.pdf" });
        return true;
      }
      if (res.status === 401 || res.status === 429) {
        setError(res.status === 401 ? "signIn" : "limited");
        put({ state: "failed" });
        return false;
      }
      const json = (await res.json().catch(() => ({}))) as { fallback?: string };
      put({ state: "failed", fallback: json.fallback });
      return true;
    } catch {
      put({ state: "failed" });
      return true;
    }
  }

  async function make() {
    drop();
    if (!user) return setError("signIn");
    const id = run.current;
    const of = making;
    seed.current = crypto.getRandomValues(new Uint32Array(1))[0];
    setSheets(Array.from({ length: of }, () => ({ state: "wait" })));
    // Two at a time: each one is a browser starting up on the server.
    let next = 0;
    let stop = false;
    const worker = async () => {
      while (!stop && next < of) if (!(await one(next++, of, id))) stop = true;
    };
    await Promise.all([worker(), worker()]);
  }

  function saveAll() {
    // Spaced out: browsers drop downloads started in the same instant.
    sheets?.forEach((s, i) => s.state === "ready" && setTimeout(() => saveFile(s.href, s.name), i * 400));
  }

  const chip = (active: boolean, off = false) =>
    ({
      minHeight: 38,
      padding: "7px 14px",
      fontSize: 14,
      borderRadius: 8,
      border: `1px solid ${active ? "var(--accent)" : "var(--line)"}`,
      background: active ? "var(--accent-wash)" : "transparent",
      color: active ? "var(--accent)" : "var(--fg-1)",
      opacity: off ? 0.4 : 1,
    }) as const;
  const legend = "mb-2 block text-[14px] font-medium";
  const note = "mt-2 text-[12.5px] leading-snug";
  const ready = sheets?.filter((s) => s.state === "ready").length ?? 0;
  const disabled = style === "topics" && units.length === 0;

  return (
    <>
      <button type="button" onClick={() => setOpen(true)} className={className}>
        <FileText className="h-4 w-4" /> {label ?? t.button}
      </button>
      {open && (
        <div
          className="fixed inset-0 z-50 flex items-end justify-center sm:items-center sm:p-4"
          style={{ background: "rgba(10,20,35,0.5)" }}
          onClick={() => !busy && close()}
          role="dialog"
          aria-modal="true"
          aria-label={t.title}
        >
          <div
            className="flex max-h-[92vh] w-full max-w-xl flex-col rounded-t-2xl sm:rounded-2xl"
            style={{ background: "var(--bg)", border: "1px solid var(--line)" }}
            onClick={(e) => e.stopPropagation()}
          >
            <div className="flex items-center justify-between px-5 pb-3 pt-5 sm:px-6">
              <h2 className="serif" style={{ fontSize: 24, fontWeight: 400, margin: 0, color: "var(--fg)" }}>{t.title}</h2>
              <button type="button" onClick={close} aria-label={t.close} className="grid h-9 w-9 place-items-center" style={{ color: "var(--fg-2)" }}>
                <X className="h-5 w-5" />
              </button>
            </div>

            {sheets ? (
              <div className="overflow-y-auto px-5 pb-2 sm:px-6">
                <p className="mb-3 text-[14px]" style={{ color: "var(--fg-2)" }}>
                  {[
                    mn ? subject.titleMn : subject.title,
                    style === "topics" ? units.map((u) => (mn && u.titleMn) || u.title).join(", ") : t[style],
                  ].join(" · ")}
                </p>
                <ul aria-live="polite">
                  {sheets.map((s, i) => (
                    <li key={i} className="flex min-h-[56px] items-center gap-3 py-2" style={{ borderTop: "1px solid var(--line)" }}>
                      <span className="flex-1 text-[15px]" style={{ color: "var(--fg)" }}>{t.sheet(i + 1, sheets.length)}</span>
                      {s.state === "wait" && !error && (
                        <span className="inline-flex items-center gap-2 text-[13px]" style={{ color: "var(--fg-2)" }}>
                          <Loader2 className="h-4 w-4 animate-spin" /> {t.working}
                        </span>
                      )}
                      {s.state === "ready" && (
                        <button type="button" onClick={() => saveFile(s.href, s.name)} className="btn btn-line">
                          <Download className="h-3.5 w-3.5" /> {t.save}
                        </button>
                      )}
                      {s.state === "failed" && !error && (
                        <span className="flex flex-wrap items-center justify-end gap-2 text-[13px]" style={{ color: "#c05a49" }}>
                          {t.failed}
                          <button type="button" onClick={() => one(i, sheets.length, run.current)} className="btn btn-line">{t.retry}</button>
                          {s.fallback && (
                            <a href={s.fallback} target="_blank" rel="noopener" className="btn btn-line">
                              <Printer className="h-3.5 w-3.5" /> {t.print}
                            </a>
                          )}
                        </span>
                      )}
                    </li>
                  ))}
                </ul>
              </div>
            ) : (
              <div className="space-y-5 overflow-y-auto px-5 pb-4 sm:px-6">
                {subjects.length > 1 && (
                  <label className="block">
                    <span className={legend} style={{ color: "var(--fg)" }}>{t.subject}</span>
                    <select
                      value={slug}
                      onChange={(e) => {
                        setSlug(e.target.value);
                        setPicked([]);
                      }}
                      className="h-11 w-full rounded-lg px-3 text-[15px]"
                      style={{ background: "var(--bg)", border: "1px solid var(--line-strong, var(--line))", color: "var(--fg)" }}
                    >
                      {subjects.map((s) => (
                        <option key={s.slug} value={s.slug}>{mn ? s.titleMn : s.title}</option>
                      ))}
                    </select>
                  </label>
                )}

                <fieldset>
                  <legend className={legend} style={{ color: "var(--fg)" }}>{t.what}</legend>
                  <div className="flex flex-wrap gap-2">
                    {(["topics", "mixed", "exam"] as const).map((s) => (
                      <button key={s} type="button" aria-pressed={style === s} style={chip(style === s)} onClick={() => setStyle(s)}>{t[s]}</button>
                    ))}
                  </div>
                  <p className={note} style={{ color: "var(--fg-2)" }}>
                    {style === "topics" ? t.topicsNote : style === "mixed" ? t.mixedNote : t.examNote}
                  </p>
                  {style === "topics" && (
                    <div className="mt-2" style={{ borderBottom: "1px solid var(--line)" }}>
                      {subject.units.map((u) => {
                        const on = picked.includes(u.id);
                        return (
                          <label key={u.id} className="flex min-h-[42px] cursor-pointer items-center gap-3 py-2 text-[14.5px]" style={{ borderTop: "1px solid var(--line)", color: on ? "var(--accent)" : "var(--fg-1)" }}>
                            <input
                              type="checkbox"
                              checked={on}
                              onChange={() => setPicked((p) => (on ? p.filter((x) => x !== u.id) : [...p, u.id]))}
                              className="h-4 w-4 flex-shrink-0"
                              style={{ accentColor: "var(--accent)" }}
                            />
                            {(mn && u.titleMn) || u.title}
                          </label>
                        );
                      })}
                    </div>
                  )}
                </fieldset>

                {style !== "exam" && (
                  <fieldset>
                    <legend className={legend} style={{ color: "var(--fg)" }}>{t.layout}</legend>
                    <div className="flex flex-wrap gap-2">
                      <button type="button" aria-pressed={bank} style={chip(bank)} onClick={() => setBank(true)}>{t.bank}</button>
                      <button type="button" aria-pressed={!bank} style={chip(!bank)} onClick={() => setBank(false)}>{t.sheetStyle}</button>
                    </div>
                    <p className={note} style={{ color: "var(--fg-2)" }}>{bank ? t.bankNote : t.sheetNote}</p>
                  </fieldset>
                )}

                <fieldset>
                  <legend className={legend} style={{ color: "var(--fg)" }}>{t.sheets}</legend>
                  <div className="flex flex-wrap gap-2">
                    {Array.from({ length: MAX_SHEETS }, (_, i) => i + 1).map((k) => (
                      <button key={k} type="button" disabled={k > max} aria-pressed={making === k} style={{ ...chip(making === k, k > max), minWidth: 44 }} onClick={() => setN(k)}>{k}</button>
                    ))}
                  </div>
                  <p className={note} style={{ color: "var(--fg-2)" }}>{max < MAX_SHEETS ? t.sheetsMax(max) : t.sheetsNote}</p>
                </fieldset>

                <fieldset>
                  <legend className={legend} style={{ color: "var(--fg)" }}>{t.count}</legend>
                  <div className="flex flex-wrap gap-2">
                    {counts.map((c) => (
                      <button key={c} type="button" disabled={!fits(c)} aria-pressed={count === c} style={{ ...chip(count === c, !fits(c)), minWidth: 44 }} onClick={() => (asBank ? setBankCount : setSheetCount)(c)}>{c}</button>
                    ))}
                  </div>
                </fieldset>

                {bilingual && (
                  <fieldset>
                    <legend className={legend} style={{ color: "var(--fg)" }}>{t.language}</legend>
                    <div className="flex gap-2">
                      <button type="button" aria-pressed={pdfLang === "mn"} style={chip(pdfLang === "mn")} onClick={() => setWantLang("mn")}>Монгол</button>
                      <button type="button" aria-pressed={pdfLang === "en"} style={chip(pdfLang === "en")} onClick={() => setWantLang("en")}>English</button>
                    </div>
                  </fieldset>
                )}

                <div className="text-[14.5px]" style={{ color: "var(--fg-1)" }}>
                  {([[answers, setAnswers, t.key], ...(asBank ? [] : [[space, setSpace, t.space] as const]), [nameLine, setNameLine, t.name]] as const).map(([v, set, text]) => (
                    <label key={text} className="flex min-h-[36px] cursor-pointer items-center gap-3">
                      <input type="checkbox" checked={v} onChange={(e) => set(e.target.checked)} className="h-4 w-4" style={{ accentColor: "var(--accent)" }} /> {text}
                    </label>
                  ))}
                </div>
              </div>
            )}

            <div className="space-y-3 px-5 pb-5 pt-3 sm:px-6" style={{ borderTop: "1px solid var(--line)" }}>
              {error && (
                <p className="flex items-center justify-between gap-3 text-[14px]" style={{ color: "#c05a49" }}>
                  {error === "signIn" ? t.signIn : t.limited}
                  {error === "signIn" && <Link href="/sign-in" className="btn btn-line">{t.signInGo}</Link>}
                </p>
              )}
              {sheets ? (
                <div className="flex flex-wrap items-center gap-2">
                  {sheets.length > 1 && (
                    <button type="button" onClick={saveAll} disabled={busy || ready === 0} className="btn btn-primary" style={{ opacity: busy || ready === 0 ? 0.5 : 1 }}>
                      <Download className="h-4 w-4" /> {t.saveAll}
                    </button>
                  )}
                  <button type="button" onClick={make} disabled={busy} className="btn btn-line" style={{ opacity: busy ? 0.5 : 1 }}>
                    <RefreshCw className="h-3.5 w-3.5" /> {t.again}
                  </button>
                  <button type="button" onClick={drop} className="btn btn-ghost">{t.back}</button>
                </div>
              ) : (
                <button type="button" onClick={make} disabled={disabled} className="btn btn-primary w-full" style={{ fontSize: 15, padding: "12px 16px", opacity: disabled ? 0.5 : 1 }}>
                  {disabled ? t.pick : <><Check className="h-4 w-4" /> {t.make(making)}</>}
                </button>
              )}
            </div>
          </div>
        </div>
      )}
    </>
  );
}
