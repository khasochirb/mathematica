import { notFound } from "next/navigation";
import BankBrowser from "@/components/bank/BankBrowser";
import BankGate from "@/components/bank/BankGate";
import { IB_BANK_CHROME } from "@/components/bank/bank-chrome";
import { getIbBankTopic, type IbBankTier } from "@/lib/bank-data";
import { slimTopic, unitTopic } from "@/lib/bank-payload";
import { practiceTopic } from "@/lib/bank-practice";
import { catalogSubject } from "@/lib/worksheet";
import { getBankUnit } from "@/lib/problem-bank";

const TIERS: IbBankTier[] = ["sl", "hl"];

export function generateStaticParams() {
  return TIERS.flatMap((tier) =>
    getIbBankTopic(tier).units.map((u) => ({ tier, unit: u.id })),
  );
}

export function generateMetadata({ params }: { params: { tier: string; unit: string } }) {
  if (!TIERS.includes(params.tier as IbBankTier)) return { title: "IB Math · Topic Practice" };
  const unit = getBankUnit(getIbBankTopic(params.tier as IbBankTier), params.unit);
  return { title: unit ? `IB Math · ${unit.title}` : "IB Math · Topic Practice" };
}

// One syllabus topic's browsable collection; the quiz runner lives at ./practice.
export default function IbBankUnitPage({ params }: { params: { tier: string; unit: string } }) {
  if (!TIERS.includes(params.tier as IbBankTier)) notFound();
  const tier = params.tier as IbBankTier;
  const topic = practiceTopic(getIbBankTopic(tier));
  const unit = getBankUnit(topic, params.unit);
  if (!unit) notFound();
  return (
    <BankGate topic={topic} unitId={unit.id} backHref={IB_BANK_CHROME[tier].topicBase}>
      <BankBrowser topic={slimTopic(unitTopic(topic, unit.id))} catalog={catalogSubject(topic, null)} unit={unit} chrome={IB_BANK_CHROME[tier]} />
    </BankGate>
  );
}
