import { notFound } from "next/navigation";
import BankGate from "@/components/bank/BankGate";
import BankMixed from "@/components/bank/BankMixed";
import { getBankTopicMn, getBankTopic, getBankTopics } from "@/lib/bank-data";
import { bankOutline } from "@/lib/bank-payload";
import { practiceTopic } from "@/lib/bank-practice";
import { catalogSubject } from "@/lib/worksheet";

export function generateStaticParams() {
  return getBankTopics().map((t) => ({ topic: t.slug }));
}

export function generateMetadata({ params }: { params: { topic: string } }) {
  const topic = getBankTopic(params.topic);
  return { title: topic ? `Problem Bank · ${topic.title} · Mixed practice` : "Problem Bank" };
}

// The page carries names and counts. Each set comes from /api/bank/mixed.
export default function BankMixedPage({ params }: { params: { topic: string } }) {
  const topic = practiceTopic(getBankTopic(params.topic));
  if (!topic) notFound();
  const mn = getBankTopicMn(topic.slug);
  return (
    <BankGate topic={topic} unitId={topic.units[0].id} backHref={`/math/problem-bank/${params.topic}`}>
      <BankMixed topic={bankOutline(topic, mn)} catalog={catalogSubject(topic, mn)} />
    </BankGate>
  );
}
