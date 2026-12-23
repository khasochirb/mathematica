import EshPractice from "@/components/esh/EshPractice";
import { getBankTopic, getBankTopicMn } from "@/lib/bank-data";
import { practiceTopic } from "@/lib/bank-practice";
import { ESH_BANKS } from "@/lib/esh-banks";
import { bankSize } from "@/lib/problem-bank";
import { catalogSubject } from "@/lib/worksheet";

export const metadata = { title: "ЭШ · Бодлогын сан" };

// Server shell: sizes and the PDF catalogue are read here, where the corpus
// is free; the client gets the numbers only.
export default function EshPracticePage() {
  const topics = ESH_BANKS.map((slug) => practiceTopic(getBankTopic(slug))!);
  return (
    <EshPractice
      sizes={Object.fromEntries(topics.map((t) => [t.slug, bankSize(t)]))}
      catalog={topics.map((t) => catalogSubject(t, getBankTopicMn(t.slug)))}
    />
  );
}
