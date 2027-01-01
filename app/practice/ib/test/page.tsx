import { HubHeader, HubShell, Ht } from "@/components/hub/HubKit";
import IbTestList from "@/components/ib/IbTestList";
import { listIbPapers } from "@/lib/ib-test";

export const metadata = { title: "IB Math papers" };

export default function IbTestsPage() {
  const n = (level: string) => listIbPapers().filter((p) => p.level === level).length;
  return (
    <HubShell>
      <HubHeader
        back="/practice/ib"
        eyebrow={{ en: "IB Math AA", mn: "IB Math AA" }}
        title={{ en: "Tests", mn: "Тестүүд" }}
        statsLine={<Ht text={{ en: `AA SL: ${n("sl")} papers · AA HL: ${n("hl")} papers`, mn: `AA SL: ${n("sl")} тест · AA HL: ${n("hl")} тест` }} />}
      />
      <IbTestList />
    </HubShell>
  );
}
