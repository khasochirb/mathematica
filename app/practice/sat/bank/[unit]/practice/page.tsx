import { notFound } from "next/navigation";
import BankGate from "@/components/bank/BankGate";
import BankRunner from "@/components/bank/BankRunner";
import { SAT_BANK_CHROME } from "@/components/bank/bank-chrome";
import { getSatBankTopic } from "@/lib/bank-data";
import { unitTopic } from "@/lib/bank-payload";
import { practiceTopic } from "@/lib/bank-practice";
import { getBankUnit } from "@/lib/problem-bank";

export function generateStaticParams() {
  return getSatBankTopic().units.map((u) => ({ unit: u.id }));
}

export function generateMetadata({ params }: { params: { unit: string } }) {
  const unit = getBankUnit(getSatBankTopic(), params.unit);
  return { title: unit ? `SAT Math · ${unit.title} · Practice` : "SAT Math · Topic Practice" };
}

export default function SatBankUnitPracticePage({ params }: { params: { unit: string } }) {
  const topic = practiceTopic(getSatBankTopic());
  const unit = getBankUnit(topic, params.unit);
  if (!unit) notFound();
  return (
    <BankGate topic={topic} unitId={unit.id} backHref={SAT_BANK_CHROME.topicBase}>
      <BankRunner topic={unitTopic(topic, unit.id)} unit={unit} chrome={SAT_BANK_CHROME} />
    </BankGate>
  );
}
