"use client";

import Link from "next/link";
import DownloadPdfButton from "@/components/pdf/DownloadPdfButton";
import { Ht, type HubText } from "@/components/hub/HubKit";
import { useT } from "@/components/test/TestKit";

// The list of tests, the same for ЭШ, SAT, IB and the course exams: one row
// per test, what it contains, the last score, the PDF and one button.

export interface TestListRow {
  key: string;
  href: string;
  title: HubText;
  questions: number;
  minutes: number;
  /** One more fact: "No calculator". */
  extra?: HubText;
  /** open: unfinished. done: finished on this device, so results exist. */
  state: "new" | "open" | "done";
  /** The last score: "31/44", "84%". */
  score?: string;
  pdf: React.ComponentProps<typeof DownloadPdfButton>["source"];
  pdfLangs?: React.ComponentProps<typeof DownloadPdfButton>["langs"];
}

export interface TestListSection {
  key: string;
  title?: HubText;
  rows: TestListRow[];
}

export default function TestList({ sections }: { sections: TestListSection[] }) {
  const { t } = useT();
  return (
    <div className="space-y-9">
      {sections.map((s) => (
        <section key={s.key} id={s.key} className="scroll-mt-28">
          {s.title && (
            <h2 className="title mb-3" style={{ fontSize: 19 }}>
              <Ht text={s.title} />
            </h2>
          )}
          <ul className="card-edit overflow-hidden">
            {s.rows.map((r, i) => (
              <li key={r.key} className="flex items-center gap-x-3 gap-y-2 flex-wrap sm:flex-nowrap px-4 sm:px-5 py-3" style={{ borderTop: i === 0 ? undefined : "1px solid var(--line)" }}>
                <div className="basis-full sm:basis-auto flex-1 min-w-0">
                  <Link href={r.href} className="hover:underline text-[15.5px]" style={{ color: "var(--fg)", fontWeight: 600 }}>
                    <Ht text={r.title} />
                  </Link>
                  <p className="text-[13.5px] mt-0.5 tabular" style={{ color: "var(--fg-2)" }}>
                    {t(`${r.questions} questions`, `${r.questions} бодлого`)} · {t(`${r.minutes} min`, `${r.minutes} мин`)}
                    {r.extra && (
                      <>
                        {" · "}
                        <Ht text={r.extra} />
                      </>
                    )}
                  </p>
                </div>
                {r.score && (
                  <span className="tabular text-[14px] sm:mr-2" style={{ color: "var(--accent)", fontWeight: 600 }}>
                    {t("Score", "Оноо")}: {r.score}
                  </span>
                )}
                <span className="flex gap-2 ml-auto shrink-0">
                  <DownloadPdfButton source={r.pdf} langs={r.pdfLangs} className="btn btn-line" />
                  <Link href={r.href} className={r.state === "done" ? "btn btn-line" : "btn btn-primary"} style={{ minWidth: 112 }}>
                    {r.state === "open" ? t("Continue", "Үргэлжлүүлэх") : r.state === "done" ? t("Results", "Үр дүн") : t("Start", "Эхлэх")}
                  </Link>
                </span>
              </li>
            ))}
          </ul>
        </section>
      ))}
    </div>
  );
}

/** The state of a sitting kept by useTestRun. Call it after mount only. */
export function runState(key: string): TestListRow["state"] {
  try {
    const phase = (JSON.parse(localStorage.getItem(key) ?? "null") as { phase?: string } | null)?.phase;
    return !phase || phase === "intro" ? "new" : phase === "done" ? "done" : "open";
  } catch {
    return "new";
  }
}
