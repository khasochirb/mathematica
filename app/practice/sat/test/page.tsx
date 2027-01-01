import { HubHeader, HubShell, Ht } from "@/components/hub/HubKit";
import SatTestList from "@/components/sat/SatTestList";
import { getSatTest, listSatTests } from "@/lib/sat-test";
import { parseTestId } from "@/lib/test-history";

export const metadata = { title: "SAT Math tests" };

export default function SatTestsPage() {
  // Counted here, on the server: the list must not ship the question banks.
  const tests = listSatTests().map((t, i) => {
    const m1 = getSatTest(t.testId)!.module1;
    return {
      testId: t.testId,
      historyId: parseTestId(m1[0].source),
      number: i + 1,
      questions: 2 * m1.length,
      minutes: 2 * t.minutesPerModule,
    };
  });
  return (
    <HubShell>
      <HubHeader
        back="/practice/sat"
        eyebrow={{ en: "SAT Math", mn: "SAT Math" }}
        title={{ en: "Tests", mn: "Тестүүд" }}
        statsLine={
          <Ht
            text={{
              en: `${tests.length} adaptive practice tests · ${tests[0].minutes} minutes each`,
              mn: `${tests.length} дадлага тест · тус бүр ${tests[0].minutes} минут`,
            }}
          />
        }
      />
      <SatTestList tests={tests} />
    </HubShell>
  );
}
