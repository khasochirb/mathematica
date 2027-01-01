"use client";

import { useParams } from "next/navigation";
import UnitTest from "@/components/test/UnitTest";
import { getIbAiSlUnit } from "@/lib/genmath-data/ib-ai-sl";

export default function Page() {
  const slug = useParams().unit as string;
  const unit = getIbAiSlUnit(slug);
  return (
    <UnitTest
      home={`/math/ib-ai-sl/${slug}`}
      course={{ en: "IB Math AI SL", mn: "IB Math AI SL" }}
      courseKey="ib-ai-sl"
      slug={slug}
      title={unit?.title}
      problems={unit?.testYourself}
    />
  );
}
