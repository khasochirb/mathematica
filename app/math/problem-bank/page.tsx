import BankTiles from "@/components/bank/BankTiles";
import ExtraHelp from "@/components/hub/ExtraHelp";
import TakeAnyTest from "@/components/hub/TakeAnyTest";
import WorksheetBuilder from "@/components/pdf/WorksheetBuilder";
import { HubShell, HubHeader, HubSection, Ht } from "@/components/hub/HubKit";
import { getBankTopics, getBankTopicMn } from "@/lib/bank-data";
import { practiceTopic } from "@/lib/bank-practice";
import { BANK_GROUPS } from "@/lib/bank-groups";
import { bankSize } from "@/lib/problem-bank";
import { catalogSubject } from "@/lib/worksheet";

export const metadata = { title: "Problem Bank" };

// The Problem Bank index. A SERVER page: it counts problems and builds the PDF
// catalogue where the corpus is free, and only those numbers and topic names
// cross to the client (lib/bank-split.test.ts guards this).
export default function ProblemBankPage() {
  const bySlug = new Map(getBankTopics().map((t) => [t.slug, practiceTopic(t)]));
  const ordered = BANK_GROUPS.flatMap((g) => g.slugs).map((s) => bySlug.get(s)!);
  const sizes = Object.fromEntries(ordered.map((t) => [t.slug, bankSize(t)]));
  const total = ordered.reduce((n, t) => n + sizes[t.slug], 0);

  return (
    <HubShell>
      <HubHeader
        back="/math"
        eyebrow={{ en: "Courses", mn: "Курсууд" }}
        title={{ en: "Problem bank", mn: "Бодлогын сан" }}
        statsLine={<Ht text={{ en: `${total} problems, each with a worked solution`, mn: `${total} бодлого, бүгд бодолттой` }} />}
        aside={
          <WorksheetBuilder
            subjects={ordered.map((t) => catalogSubject(t, getBankTopicMn(t.slug)))}
            className="btn btn-primary shrink-0 text-[13px]"
          />
        }
      />
      <TakeAnyTest />
      <div className="-mt-3">
        {BANK_GROUPS.map((g) => (
          <HubSection key={g.id} id={g.id} title={g.title} note={g.note}>
            <BankTiles slugs={g.slugs} sizes={sizes} columns={g.id === "grades" ? 4 : 3} />
          </HubSection>
        ))}
      </div>
      <ExtraHelp className="mt-12" />
    </HubShell>
  );
}
