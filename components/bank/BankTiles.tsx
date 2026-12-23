"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { useAuth } from "@/lib/auth-context";
import { useLang } from "@/lib/lang-context";
import { bankManifest, manifestMastery } from "@/lib/bank-manifest";
import { loadBankProgress } from "@/lib/problem-bank";

// Problem banks as tiles: name, how many units and problems, and how far the
// student has got. The one look a bank has wherever banks are listed — the
// problem bank page, the ЭШ hub's and the IB hub's.
export default function BankTiles({
  slugs,
  sizes,
  hrefs,
  columns = 3,
}: {
  columns?: 3 | 4;
  slugs: readonly string[];
  /** slug → number of practice problems, counted on the server. */
  sizes: Record<string, number>;
  /** slug → address, where it is not /math/problem-bank/<slug>. */
  hrefs?: Record<string, string>;
}) {
  const { user } = useAuth();
  const { lang } = useLang();
  const mn = lang === "mn";
  const [mastered, setMastered] = useState<Record<string, number>>({});
  const topics = slugs.flatMap((s) => bankManifest().find((t) => t.slug === s) ?? []);

  useEffect(() => {
    const m: Record<string, number> = {};
    for (const t of topics) {
      const { mastered: n, total } = manifestMastery(t, loadBankProgress(t.slug, user?.id));
      if (n > 0) m[t.slug] = Math.max(1, Math.round((n / total) * 100));
    }
    setMastered(m);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [user?.id, slugs.join()]);

  return (
    <div className={`grid grid-cols-2 ${columns === 4 ? "md:grid-cols-4" : "md:grid-cols-3"} gap-2.5`}>
      {topics.map((t) => (
        <Link
          key={t.slug}
          href={hrefs?.[t.slug] ?? `/math/problem-bank/${t.slug}`}
          className="card-edit flex flex-col px-4 py-3.5 sm:px-5 sm:py-4"
        >
          <span className="serif" style={{ fontWeight: 400, fontSize: 19, letterSpacing: "-0.01em", lineHeight: 1.2, color: "var(--fg)" }}>
            {mn ? t.titleMn : t.title}
          </span>
          <span className="mt-auto pt-1.5 text-[13px] tabular" style={{ color: "var(--fg-2)" }}>
            <span className="hidden sm:inline">{mn ? `${t.unitCount} бүлэг · ` : `${t.unitCount} units · `}</span>
            {mn ? `${sizes[t.slug]} бодлого` : `${sizes[t.slug]} problems`}
          </span>
          {mastered[t.slug] > 0 && (
            <span className="mt-2 flex items-center gap-2">
              <span className="h-1 flex-1 overflow-hidden rounded-full" style={{ background: "var(--bg-2)" }}>
                <span className="block h-full rounded-full" style={{ width: `${mastered[t.slug]}%`, background: "var(--accent)" }} />
              </span>
              <span className="text-[12px] tabular" style={{ color: "var(--fg-3)" }}>
                {mn ? `${mastered[t.slug]}% эзэмшсэн` : `${mastered[t.slug]}% mastered`}
              </span>
            </span>
          )}
        </Link>
      ))}
    </div>
  );
}
