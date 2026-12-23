import IbHubTests from "@/components/ib/IbHubTests";
import { getIbBankTopic } from "@/lib/bank-data";
import { practiceTopic } from "@/lib/bank-practice";
import { bankSize } from "@/lib/problem-bank";
import { listIbPracticeSets } from "@/lib/ib-test";
import {
  HubShell,
  HubHeader,
  HubProgressBanner,
  HubActionGrid,
  HubSection,
  Ht,
  type HubActionCardDef,
} from "@/components/hub/HubKit";

export const metadata = { title: "IB Math Hub" };

// The IB hub. Same skeleton as ЭШ and SAT — see components/hub/HubKit.tsx.
// The three courses (/math/ib-sl, /math/ib-hl, /math/ib-ai-sl) sit behind one
// door, the Learn tab's landing, which lists all three.
export default function IbHubPage() {
  const problems = bankSize(practiceTopic(getIbBankTopic("sl"))) + bankSize(practiceTopic(getIbBankTopic("hl")));
  const sets = listIbPracticeSets();

  const cards: HubActionCardDef[] = [
    {
      href: "/practice/ib/learn",
      title: { en: "IB Math courses", mn: "IB Math курсууд" },
      subtitle: {
        en: "AA SL, AA HL and AI SL. Lessons follow the syllabus topic by topic.",
        mn: "AA SL, AA HL, AI SL. Хичээлүүд хөтөлбөрийн сэдвийн дарааллаар явна.",
      },
      role: "course",
    },
    {
      href: "/practice/ib/bank",
      title: { en: "Problem bank", mn: "Бодлогын сан" },
      subtitle: {
        en: `${problems} problems sorted by topic, each with a worked solution.`,
        mn: `Сэдвээр ангилсан ${problems} бодлого. Бодлого бүр бодолттой.`,
      },
      role: "drill",
    },
    {
      href: "/practice/ib/bank#pdf",
      title: { en: "Practice PDFs", mn: "Дасгалын PDF" },
      subtitle: {
        en: "Choose topics and download up to six different sheets to print.",
        mn: "Сэдвээ сонгоод, өөр өөр бодлоготой 6 хүртэл PDF татаж хэвлэнэ.",
      },
      role: "worksheets",
    },
  ];

  const note = (minutes: number) => ({
    en: `Paper 1 without a calculator, Paper 2 with one, ${minutes} minutes each. You mark your work with the full markscheme.`,
    mn: `Paper 1 тооны машингүй, Paper 2 тооны машинтай, тус бүр ${minutes} минут. Дууссаны дараа оноо өгөх зааврын дагуу өөрөө шалгана.`,
  });
  const link = { href: "/practice/ib/test", label: { en: "Printable papers", mn: "Хэвлэх хувилбар" } };

  return (
    <HubShell>
      <HubHeader
        eyebrow={{ en: "AA SL · AA HL · AI SL", mn: "AA SL · AA HL · AI SL" }}
        title={{ en: "IB Math", mn: "IB Math" }}
        statsLine={
          <Ht
            text={{
              en: `${sets.length} practice exams · 3 courses · ${problems} problems`,
              mn: `${sets.length} жишиг шалгалт · 3 курс · ${problems} бодлого`,
            }}
          />
        }
      />

      <HubProgressBanner
        href="/ib-analytics"
        eyebrow="Progress"
        title={{ en: "Your IB performance", mn: "Таны IB-ийн гүйцэтгэл" }}
        subtitle="Per-component accuracy and weakest areas, once you start practicing"
        cta="See the full report"
      />

      <HubActionGrid cards={cards} />

      <HubSection title={{ en: "AA SL practice exams", mn: "AA SL жишиг шалгалт" }} note={note(90)} link={link}>
        <IbHubTests level="sl" />
      </HubSection>
      <HubSection title={{ en: "AA HL practice exams", mn: "AA HL жишиг шалгалт" }} note={note(120)}>
        <IbHubTests level="hl" />
      </HubSection>
    </HubShell>
  );
}
