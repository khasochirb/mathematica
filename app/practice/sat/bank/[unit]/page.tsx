import { notFound } from "next/navigation";
import BankBrowser from "@/components/bank/BankBrowser";
import BankGate from "@/components/bank/BankGate";
import { SAT_BANK_CHROME } from "@/components/bank/bank-chrome";
import { getSatBankTopic } from "@/lib/bank-data";
import { slimTopic, unitTopic } from "@/lib/bank-payload";
import { practiceTopic } from "@/lib/bank-practice";
import { catalogSubject } from "@/lib/worksheet";
import { getBankUnit } from "@/lib/problem-bank";

export function generateStaticParams() {
  return getSatBankTopic().units.map((u) => ({ unit: u.id }));
}

export function generateMetadata({ params }: { params: { unit: string } }) {
  const unit = getBankUnit(getSatBankTopic(), params.unit);
  return { title: unit ? `SAT Math · ${unit.title}` : "SAT Math · Topic Practice" };
}

// One SAT domain's browsable problem collection; the quiz-style runner lives
// at ./practice.
export default function SatBankUnitPage({ params }: { params: { unit: string } }) {
  const topic = practiceTopic(getSatBankTopic());
  const unit = getBankUnit(topic, params.unit);
  if (!unit) notFound();
  return (
    <BankGate topic={topic} unitId={unit.id} backHref={SAT_BANK_CHROME.topicBase}>
      <BankBrowser topic={slimTopic(unitTopic(topic, unit.id))} catalog={catalogSubject(topic, null)} unit={unit} chrome={SAT_BANK_CHROME} />
    </BankGate>
  );
}
