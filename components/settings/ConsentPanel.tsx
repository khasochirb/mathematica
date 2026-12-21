"use client";

// Research consent, read by the student together with a parent or guardian
// (owner's call, 21 Dec 2026). Text and version: lib/consent.ts.
//
// Hidden entirely while the learning-data switch is off (GET /api/consent
// says writable: false), so production never shows a choice it cannot save.
// Saying no changes nothing for the student: their own stats stay; they are
// only left out of research exports.

import { useEffect, useState } from "react";
import { ShieldCheck } from "lucide-react";
import { fetchWithAuth } from "@/lib/api";
import { useLang } from "@/lib/lang-context";
import { CONSENT_TEXT, CONSENT_VERSION, type ConsentState } from "@/lib/consent";

export default function ConsentPanel() {
  const { lang } = useLang();
  const t = CONSENT_TEXT[lang === "en" ? "en" : "mn"];
  const [loaded, setLoaded] = useState(false);
  const [writable, setWritable] = useState(false);
  const [consent, setConsent] = useState<ConsentState>(null);
  const [saving, setSaving] = useState(false);
  const [failed, setFailed] = useState(false);

  useEffect(() => {
    let alive = true;
    fetchWithAuth("/api/consent")
      .then((r) => (r.ok ? r.json() : null))
      .then((j) => {
        if (!alive || !j) return;
        setWritable(j.writable === true);
        setConsent(j.consent ?? null);
      })
      .catch(() => undefined)
      .finally(() => alive && setLoaded(true));
    return () => {
      alive = false;
    };
  }, []);

  async function decide(granted: boolean) {
    setSaving(true);
    setFailed(false);
    try {
      const r = await fetchWithAuth("/api/consent", { method: "POST", body: JSON.stringify({ granted, version: CONSENT_VERSION }) });
      const j = r.ok ? await r.json() : null;
      if (j?.saved) setConsent(j.consent);
      else setFailed(true);
    } catch {
      setFailed(true);
    } finally {
      setSaving(false);
    }
  }

  if (!loaded || !writable) return null;

  const current = consent && consent.version === CONSENT_VERSION ? consent : null;
  const status = current ? (current.granted ? t.granted : t.declined) : t.none;
  const date = current ? new Date(current.decidedAt).toLocaleDateString(lang === "en" ? "en-GB" : "mn-MN") : null;

  return (
    <section className="mb-10" aria-labelledby="consent-title">
      <div className="eyebrow mb-1.5">{t.eyebrow}</div>
      <h2 id="consent-title" className="text-[20px] font-medium" style={{ color: "var(--fg)" }}>
        {t.title}
      </h2>
      <div className="card-edit mt-4 p-5">
        <p className="flex items-start gap-2 text-[14px] font-medium" style={{ color: "var(--fg)" }}>
          <ShieldCheck className="mt-0.5 h-4 w-4 flex-shrink-0" style={{ color: "var(--accent)" }} />
          {t.readTogether}
        </p>
        <div className="mt-3 space-y-2">
          {t.body.map((p) => (
            <p key={p} className="text-[14.5px] leading-relaxed" style={{ color: "var(--fg-1)" }}>
              {p}
            </p>
          ))}
        </div>
        <p className="mono mt-4 text-[12px]" style={{ color: "var(--fg-2)" }}>
          {t.current}: <b style={{ color: "var(--fg)" }}>{status}</b>
          {date ? ` · ${date}` : ""}
        </p>
        <div className="mt-4 flex flex-wrap gap-3">
          <button type="button" className="btn btn-primary text-[13px]" disabled={saving || current?.granted === true} onClick={() => decide(true)}>
            {t.agree}
          </button>
          <button type="button" className="btn btn-line text-[13px]" disabled={saving || current?.granted === false} onClick={() => decide(false)}>
            {t.decline}
          </button>
          {saving && (
            <span className="mono self-center text-[12px]" style={{ color: "var(--fg-3)" }}>
              {t.saving}
            </span>
          )}
        </div>
        {failed && (
          <p className="mt-3 text-[13px]" style={{ color: "#c05a49" }}>
            {t.failed}
          </p>
        )}
      </div>
    </section>
  );
}
