import { notFound } from "next/navigation";
import BankGate from "@/components/bank/BankGate";
import BankMixed from "@/components/bank/BankMixed";
import { getBankMirrorMn, getBankTopic, getBankTopics } from "@/lib/bank-data";
import { practiceTopic } from "@/lib/bank-practice";
import type { BankTopic } from "@/lib/problem-bank";

export function generateStaticParams() {
  return getBankTopics().map((t) => ({ topic: t.slug }));
}

export function generateMetadata({ params }: { params: { topic: string } }) {
  const topic = getBankTopic(params.topic);
  return { title: topic ? `Problem Bank · ${topic.title} · Mixed practice` : "Problem Bank" };
}

// The whole subject travels to this page in both languages, so leave out what
// the exercise list never shows (hints, step-by-step tutoring, metadata).
function slim(t: BankTopic): BankTopic {
  return {
    ...t,
    forms: t.forms.map(({ method: _m, ...f }) => ({
      ...f,
      variants: f.variants.map(({ id, statement, options, correctIndex, explanation, geoFigure, figure, answerFormat, modelAnswer, difficulty, type }) => ({
        id, statement, options, correctIndex, explanation, geoFigure, figure, answerFormat, modelAnswer, difficulty, type,
      })),
    })),
  };
}

export default function BankMixedPage({ params }: { params: { topic: string } }) {
  const topic = practiceTopic(getBankTopic(params.topic));
  if (!topic) notFound();
  const mn = practiceTopic(getBankMirrorMn(topic.slug));
  return (
    <BankGate topic={topic} unitId={topic.units[0].id} backHref={`/math/problem-bank/${params.topic}`}>
      <BankMixed topic={slim(topic)} topicMn={mn && slim(mn)} />
    </BankGate>
  );
}
