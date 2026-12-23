import { notFound } from "next/navigation";
import BankBrowser from "@/components/bank/BankBrowser";
import BankGate from "@/components/bank/BankGate";
import { getBankTopic, getBankTopicMn, getBankTopics } from "@/lib/bank-data";
import { slimTopic, unitTopic } from "@/lib/bank-payload";
import { practiceTopic } from "@/lib/bank-practice";
import { catalogSubject } from "@/lib/worksheet";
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
        ? `Problem Bank · ${topic.title} · ${unit.title}`
        : "Problem Bank",
  };
}

// The unit's browsable problem collection — every problem for this course
// unit on one page. The quiz-style runner lives at ./practice.
export default function BankUnitPage({ params }: { params: { topic: string; unit: string } }) {
  const topic = practiceTopic(getBankTopic(params.topic));
  if (!topic) notFound();
  const unit = getBankUnit(topic, params.unit);
  if (!unit) notFound();
  return (
    <BankGate topic={topic} unitId={unit.id} backHref={`/math/problem-bank/${params.topic}`}>
      <BankBrowser
        topic={slimTopic(unitTopic(topic, unit.id))}
        topicMn={slimTopic(practiceTopic(getBankTopicMn(topic.slug, unit.id)))}
        unit={unit}
        catalog={catalogSubject(topic, getBankTopicMn(topic.slug))}
      />
    </BankGate>
  );
}
