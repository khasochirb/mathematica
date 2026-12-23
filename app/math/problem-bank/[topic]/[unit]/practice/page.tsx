import { notFound } from "next/navigation";
import BankGate from "@/components/bank/BankGate";
import BankRunner from "@/components/bank/BankRunner";
import { getBankTopic, getBankTopicMn, getBankTopics } from "@/lib/bank-data";
import { unitTopic } from "@/lib/bank-payload";
import { practiceTopic } from "@/lib/bank-practice";
import { getBankUnit } from "@/lib/problem-bank";

export function generateStaticParams() {
  return getBankTopics().flatMap((t) =>
    t.units.map((u) => ({ topic: t.slug, unit: u.id })),
  );
}

export function generateMetadata({ params }: { params: { topic: string; unit: string } }) {
  const topic = getBankTopic(params.topic);
  const unit = topic ? getBankUnit(topic, params.unit) : null;
  return {
    title:
      topic && unit
        ? `Problem Bank · ${unit.title} · Practice`
        : "Problem Bank",
  };
}

export default function BankUnitPracticePage({ params }: { params: { topic: string; unit: string } }) {
  const topic = practiceTopic(getBankTopic(params.topic));
  if (!topic) notFound();
  const unit = getBankUnit(topic, params.unit);
  if (!unit) notFound();
  return (
    <BankGate topic={topic} unitId={unit.id} backHref={`/math/problem-bank/${params.topic}`}>
      <BankRunner topic={unitTopic(topic, unit.id)} topicMn={practiceTopic(getBankTopicMn(topic.slug, unit.id))} unit={unit} />
    </BankGate>
  );
}
