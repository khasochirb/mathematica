"use client";

import { useParams } from "next/navigation";
import UnitTest from "@/components/test/UnitTest";
import { getIbHlUnit } from "@/lib/genmath-data/ib-hl";

export default function Page() {
  const slug = useParams().unit as string;
  const unit = getIbHlUnit(slug);
  return (
    <UnitTest
      home={`/math/ib-hl/${slug}`}
      course={{ en: "IB Math AA HL", mn: "IB Math AA HL" }}
      courseKey="ib-hl"
      slug={slug}
      title={unit?.title}
      problems={unit?.testYourself}
    />
  );
}
