"use client";

import { useParams } from "next/navigation";
import UnitTest from "@/components/test/UnitTest";
import { getCalcUnitLocalized } from "@/lib/genmath-data/calculus";
import { useLang } from "@/lib/lang-context";

export default function Page() {
  const slug = useParams().unit as string;
  const { lang } = useLang();
  const unit = getCalcUnitLocalized(slug, lang);
  return (
    <UnitTest
      home={`/math/calculus/${slug}`}
      course={{ en: "Calculus", mn: "Математик анализ" }}
      courseKey="calculus"
      slug={slug}
      title={unit?.title}
      problems={unit?.testYourself}
    />
  );
}
