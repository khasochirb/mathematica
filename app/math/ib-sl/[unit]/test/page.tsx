"use client";

import { useParams } from "next/navigation";
import UnitTest from "@/components/test/UnitTest";
import { getIbSlUnit } from "@/lib/genmath-data/ib-sl";

export default function Page() {
  const slug = useParams().unit as string;
  const unit = getIbSlUnit(slug);
  return (
    <UnitTest
      home={`/math/ib-sl/${slug}`}
      course={{ en: "IB Math AA SL", mn: "IB Math AA SL" }}
      courseKey="ib-sl"
      slug={slug}
      title={unit?.title}
      problems={unit?.testYourself}
    />
  );
}
