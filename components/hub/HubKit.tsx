import Link from "next/link";
import { T, Tc } from "@/components/T";
import SignedInOnly from "@/components/hub/SignedInOnly";
import { Archive, ArrowLeft, BarChart3, BookOpen, Check, ChevronRight, Compass, FileDown, FileText, Layers, Target } from "lucide-react";
import type { LucideIcon } from "lucide-react";

// THE hub design system — and the direction matters: the ЭШ hub's original
// design is the REFERENCE (owner, 2026-08-01: "make SAT and IB hubs like the
// old ЭШ design"). These primitives are extracted from that page so SAT and
// IB render in its idiom.
//
// ONE SKELETON (owner, 23 Dec 2026: "it should have the same structure as the
// sat page. also the ib one too. consistency."). Every exam hub is, in order:
//   header → progress banner → three doors (course · problem bank · practice
//   PDFs) → the tests, listed once.
// The tests get no door of their own: they are on the page already. Nothing
// here links to the general courses, and nothing advertises unbuilt features.
//
// Labels follow the EN/MN toggle on all three; the material behind them stays
// in its exam's own language. Server-safe: no hooks; client hubs (ЭШ) can
// pass live values as props/children.

/** Kit text: a chrome-dictionary key, or both languages written side by side. */
export type HubText = string | { en: string; mn: string };

export function Ht({ text }: { text: HubText }) {
  return typeof text === "string" ? <Tc en={text} /> : <T en={text.en} mn={text.mn} />;
}

// ── Icons belong to the ROLE, not to the hub ────────────────────────────
//
// Cards used to carry their own `icon`, and the three hubs drifted into
// contradicting each other: BookOpen meant "course" on ЭШ and IB but
// "foundations" on SAT; the drill card was Target on ЭШ and Layers on
// SAT and IB; the SAT course card was Sparkles, used nowhere else. A
// student moving between hubs was being shown the same glyph for
// different things and different glyphs for the same thing.
//
// So a card declares WHAT IT IS and the kit decides how it looks. Adding
// a hub cannot introduce a new icon for an existing role, because there
// is no longer anywhere to put one.
export type HubCardRole =
  /** Full-length timed papers under exam conditions. */
  | "tests"
  /** Real past papers, as sat in previous years. */
  | "past-papers"
  /** The taught course — lessons in syllabus order. */
  | "course"
  /** Drill a chosen topic; the engine picks what to serve. */
  | "drill"
  /** The general-maths courses under /math, below this hub's level. */
  | "foundations"
  /** Printable practice sheets. */
  | "worksheets"
  /** Find the grade or course to start in. */
  | "placement"
  /** Analytics, score projection, weak-spot report. */
  | "progress";

export const HUB_ROLE_ICON: Record<HubCardRole, LucideIcon> = {
  tests: FileText,
  "past-papers": Archive,
  course: BookOpen,
  drill: Target,
  foundations: Layers,
  worksheets: FileDown,
  placement: Compass,
  progress: BarChart3,
};

export function HubShell({ children }: { children: React.ReactNode }) {
  return (
    <div className="min-h-screen pt-20" style={{ background: "var(--bg)" }}>
      <div className="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8 py-8">{children}</div>
    </div>
  );
}

// Bordered header: eyebrow · big serif title · mono stats line, with an
// optional right-side block (the ЭШ hub puts the live average there).
export function HubHeader({
  eyebrow,
  title,
  statsLine,
  aside,
  back,
}: {
  /** The page above this one: the eyebrow becomes a link to it. */
  back?: string;
  eyebrow: HubText;
  title: HubText;
  statsLine?: React.ReactNode;
  aside?: React.ReactNode;
}) {
  return (
    <div
      className="flex items-end justify-between gap-3 mb-10 pb-6"
      style={{ borderBottom: "1px solid var(--line)" }}
    >
      <div>
        {back ? (
          <Link href={back} className="eyebrow mb-1.5 inline-flex items-center gap-1.5 hover:underline">
            <ArrowLeft className="w-3.5 h-3.5" /> <Ht text={eyebrow} />
          </Link>
        ) : (
          <div className="eyebrow mb-1.5"><Ht text={eyebrow} /></div>
        )}
        <h1
          className="serif"
          style={{
            fontWeight: 400,
            fontSize: "clamp(32px, 4vw, 44px)",
            letterSpacing: "-0.03em",
            lineHeight: 1,
            color: "var(--fg)",
          }}
        >
          <Ht text={title} />
        </h1>
        {statsLine && (
          <p className="mono mt-2 text-[12px]" style={{ color: "var(--fg-2)" }}>
            {statsLine}
          </p>
        )}
      </div>
      {aside}
    </div>
  );
}

// The full-width accent banner above the action grid — the hub's progress /
// analytics destination.
// The banner is always the progress destination, so it always wears the
// progress icon. It used to take `icon` and all three hubs passed the
// same BarChart3 — a convention held up by nothing but three people
// remembering. Now it cannot differ.
export function HubProgressBanner({
  href,
  eyebrow,
  title,
  subtitle,
  cta,
}: {
  href: string;
  eyebrow: HubText;
  title: HubText;
  subtitle: HubText;
  cta: HubText;
}) {
  const Icon = HUB_ROLE_ICON.progress;
  return (
    <Link
      href={href}
      className="block mb-4 p-5 group transition-colors"
      style={{
        background: "var(--bg-1)",
        border: "1px solid var(--accent-line)",
        borderRadius: 12,
      }}
    >
      <div className="flex items-center gap-4">
        <div
          className="w-11 h-11 rounded-md flex items-center justify-center shrink-0"
          style={{
            background: "var(--accent-wash)",
            border: "1px solid var(--accent-line)",
            color: "var(--accent)",
          }}
        >
          <Icon className="w-5 h-5" />
        </div>
        <div className="flex-1 min-w-0">
          <div className="eyebrow" style={{ color: "var(--accent)" }}>
            <Ht text={eyebrow} />
          </div>
          <h2
            className="serif mt-1"
            style={{ fontWeight: 400, fontSize: 22, letterSpacing: "-0.02em", color: "var(--fg)", lineHeight: 1.1 }}
          >
            <Ht text={title} />
          </h2>
          <p className="text-[13px] mt-1" style={{ color: "var(--fg-2)" }}>
            <Ht text={subtitle} />
          </p>
        </div>
        <span
          className="mono text-[11px] uppercase shrink-0 hidden sm:inline-flex items-center gap-1"
          style={{ color: "var(--accent)", letterSpacing: "0.06em" }}
        >
          <Ht text={cta} />
          <ChevronRight className="w-3.5 h-3.5 transition-transform group-hover:translate-x-0.5" />
        </span>
        <ChevronRight
          className="w-5 h-5 sm:hidden transition-transform group-hover:translate-x-0.5"
          style={{ color: "var(--accent)" }}
        />
      </div>
    </Link>
  );
}

export interface HubActionCardDef {
  href: string;
  title: HubText;
  subtitle: HubText;
  /** What this card IS. The kit picks the icon — see HUB_ROLE_ICON. */
  role: HubCardRole;
  badge?: { label: HubText; tone: "accent" | "muted" };
  /** Two or more destinations: buttons under the text instead of one link. */
  links?: { href: string; label: HubText }[];
}

// The door grid: three equal cards in a row (two when there are two or four),
// icon above the title. On a phone the icon moves beside the text, so three
// doors fit on one screen.
export function HubActionGrid({ cards }: { cards: HubActionCardDef[] }) {
  const cols = cards.length % 3 === 0 ? "md:grid-cols-3" : "sm:grid-cols-2";
  return (
    <div className={`grid grid-cols-1 ${cols} gap-3 sm:gap-4`}>
      {cards.map((c) => {
        const Icon = HUB_ROLE_ICON[c.role];
        const body = (
          <>
            <div
              className="w-10 h-10 rounded-md flex items-center justify-center shrink-0"
              style={{ background: "var(--bg-2)", border: "1px solid var(--line)", color: "var(--accent)" }}
            >
              <Icon className="w-4 h-4" />
            </div>
            <div className="flex-1 min-w-0">
              <div className="flex items-center gap-2 mb-1.5 flex-wrap">
                <h2
                  className="serif"
                  style={{ fontWeight: 400, fontSize: 22, letterSpacing: "-0.02em", color: "var(--fg)", lineHeight: 1.1 }}
                >
                  <Ht text={c.title} />
                </h2>
                {c.badge && (
                  <span
                    className="mono text-[10px] uppercase px-2 py-0.5 rounded-full"
                    style={
                      c.badge.tone === "accent"
                        ? {
                            background: "color-mix(in oklch, var(--accent) 14%, transparent)",
                            color: "var(--accent)",
                            letterSpacing: "0.08em",
                          }
                        : {
                            background: "var(--bg-2)",
                            border: "1px solid var(--line)",
                            color: "var(--fg-3)",
                            letterSpacing: "0.08em",
                          }
                    }
                  >
                    <Ht text={c.badge.label} />
                  </span>
                )}
              </div>
              <p className="text-[13.5px] leading-snug" style={{ color: "var(--fg-2)" }}>
                <Ht text={c.subtitle} />
              </p>
              {c.links && (
                <div className="mt-3 flex flex-wrap gap-2">
                  {c.links.map((l) => (
                    <Link key={l.href} href={l.href} className="btn btn-line text-[13px]" style={{ padding: "6px 12px" }}>
                      <Ht text={l.label} />
                    </Link>
                  ))}
                </div>
              )}
            </div>
          </>
        );
        const frame = "card-edit relative p-5 flex gap-4 md:flex-col";
        if (c.links) {
          return (
            <div key={c.href} className={frame}>
              {body}
            </div>
          );
        }
        return (
          <Link key={c.href} href={c.href} className={`${frame} group`}>
            {body}
            <ChevronRight
              className="w-4 h-4 shrink-0 md:absolute md:right-5 md:top-5 transition-transform group-hover:translate-x-0.5"
              style={{ color: "var(--fg-3)" }}
            />
          </Link>
        );
      })}
    </div>
  );
}

// A titled block below the doors. `note` says once what is true of every row
// in it, so the rows themselves can stay short.
export function HubSection({
  id,
  title,
  note,
  link,
  children,
}: {
  id?: string;
  title: HubText;
  note?: HubText;
  /** Shown to signed-in students: the Tests tab, where the PDFs are. */
  link?: { href: string; label: HubText };
  children: React.ReactNode;
}) {
  return (
    <section id={id} className="mt-12" style={{ scrollMarginTop: 120 }}>
      <div className="flex items-baseline justify-between gap-4 mb-1">
        <h2 className="serif" style={{ fontWeight: 400, fontSize: 26, letterSpacing: "-0.02em", color: "var(--fg)", lineHeight: 1.15 }}>
          <Ht text={title} />
        </h2>
        {link && (
          <SignedInOnly>
            <Link href={link.href} className="text-[13px] shrink-0 hover:underline" style={{ color: "var(--accent)" }}>
              <Ht text={link.label} />
            </Link>
          </SignedInOnly>
        )}
      </div>
      {note && (
        <p className="text-[13.5px]" style={{ color: "var(--fg-2)", maxWidth: "72ch" }}>
          <Ht text={note} />
        </p>
      )}
      <div className="mt-4">{children}</div>
    </section>
  );
}

export interface HubTestRow {
  key: string;
  title: HubText;
  meta?: HubText;
  /** One: the whole row opens it. Several: one button per paper or variant. */
  actions: {
    href: string;
    label: HubText;
    /** What a screen reader hears; the short label alone ("А") says nothing. */
    aria?: string;
    /** Finished before: a tick, and the score when there is one. */
    done?: boolean;
    score?: string;
  }[];
}

// THE test list, the same on every hub: a row per test, its papers or
// variants as buttons on the right.
export function HubTestRows({ rows }: { rows: HubTestRow[] }) {
  return (
    <div className="grid grid-cols-1 md:grid-cols-2 gap-2.5">
      {rows.map((r) => {
        const single = r.actions.length === 1;
        return (
          <div key={r.key} className="card-edit relative flex items-center gap-3 pl-5 pr-3 py-2.5">
            <div className="flex-1 min-w-0">
              <div className="text-[15px]" style={{ color: "var(--fg)", fontWeight: 500 }}>
                <Ht text={r.title} />
              </div>
              {r.meta && (
                <div className="text-[12.5px] mt-0.5" style={{ color: "var(--fg-3)" }}>
                  <Ht text={r.meta} />
                </div>
              )}
            </div>
            <div className="flex gap-1.5 shrink-0">
              {r.actions.map((a) => (
                <Link
                  key={a.href}
                  href={a.href}
                  aria-label={a.aria}
                  className={`btn btn-line text-[13px] ${single ? "after:absolute after:inset-0 after:content-['']" : ""}`}
                  style={{
                    padding: "7px 12px",
                    minWidth: 40,
                    justifyContent: "center",
                    ...(a.done
                      ? { color: "var(--accent)", borderColor: "var(--accent-line)", background: "var(--accent-wash)" }
                      : {}),
                  }}
                >
                  {a.done && !a.score && <Check className="w-3.5 h-3.5" />}
                  <Ht text={a.label} />
                  {a.score && <span className="tabular text-[12px]">{a.score}</span>}
                </Link>
              ))}
            </div>
          </div>
        );
      })}
    </div>
  );
}
