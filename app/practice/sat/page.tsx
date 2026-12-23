import { listSatTests } from "@/lib/sat-test";
import { getSatBankTopic } from "@/lib/bank-data";
import { practiceTopic } from "@/lib/bank-practice";
import { bankSize } from "@/lib/problem-bank";
import {
  HubShell,
  HubHeader,
  HubProgressBanner,
  HubActionGrid,
  HubSection,
  HubTestRows,
  Ht,
  type HubActionCardDef,
} from "@/components/hub/HubKit";

export const metadata = { title: "SAT Math Hub" };

// The SAT hub. Same skeleton as ЭШ and IB — see components/hub/HubKit.tsx.
// The tests and lessons are in English by design (memory/expansion-vision.md
// §4.7); the labels around them follow the language toggle.
export default function SatHubPage() {
  const tests = listSatTests();
  const problems = bankSize(practiceTopic(getSatBankTopic()));

  const cards: HubActionCardDef[] = [
    {
      href: "/practice/sat/learn",
      title: { en: "SAT Math course", mn: "SAT Math курс" },
      subtitle: {
        en: "4 domains, 20 units. Every unit has lessons, practice and a test.",
        mn: "4 хэсэг, 20 бүлэг. Бүлэг бүр хичээл, дасгал, тесттэй.",
      },
      role: "course",
    },
    {
      href: "/practice/sat/bank",
      title: { en: "Problem bank", mn: "Бодлогын сан" },
      subtitle: {
        en: `${problems} problems sorted by topic, each with a worked solution.`,
        mn: `Сэдвээр ангилсан ${problems} бодлого. Бодлого бүр бодолттой.`,
      },
      role: "drill",
    },
    {
      href: "/practice/sat/bank#pdf",
      title: { en: "Practice PDFs", mn: "Дасгалын PDF" },
      subtitle: {
        en: "Choose topics and download up to six different sheets to print.",
        mn: "Сэдвээ сонгоод, өөр өөр бодлоготой 6 хүртэл PDF татаж хэвлэнэ.",
      },
      role: "worksheets",
    },
  ];

  return (
    <HubShell>
      <HubHeader
        eyebrow={{ en: "Digital SAT", mn: "Digital SAT" }}
        title={{ en: "SAT Math", mn: "SAT Math" }}
        statsLine={
          <Ht
            text={{
              en: `${tests.length} practice tests · 20 units · ${problems} problems`,
              mn: `${tests.length} жишиг тест · 20 бүлэг · ${problems} бодлого`,
            }}
          />
        }
      />

      <HubProgressBanner
        href="/sat-analytics"
        eyebrow="Progress"
        title={{ en: "Your SAT performance", mn: "Таны SAT-ийн гүйцэтгэл" }}
        subtitle="Per-domain accuracy and your weakest areas, once you've taken a test"
        cta="See the full report"
      />

      <HubActionGrid cards={cards} />

      <HubSection
        id="practice-tests"
        title="Practice tests"
        note={{
          en: `44 questions in two ${tests[0].minutesPerModule}-minute modules, in the Bluebook format. The second module adapts to how you do in the first.`,
          mn: `44 бодлого, тус бүр ${tests[0].minutesPerModule} минутын хоёр модуль, Bluebook-ийн хэлбэрээр. Хоёр дахь модулийн түвшин эхний модулийн дүнгээс хамаарна.`,
        }}
        link={{ href: "/practice/sat/test", label: { en: "Printable tests", mn: "Хэвлэх хувилбар" } }}
      >
        <HubTestRows
          rows={tests.map((t, i) => ({
            key: t.testId,
            title: { en: `Test ${i + 1}`, mn: `Тест ${i + 1}` },
            actions: [{ href: `/practice/sat/test/${t.testId}`, label: { en: "Start", mn: "Эхлэх" }, aria: t.label }],
          }))}
        />
      </HubSection>
    </HubShell>
  );
}
