"use client";

import { useParams } from "next/navigation";
import UnitTest from "@/components/test/UnitTest";
import { getTrigUnitLocalized } from "@/lib/genmath-data/trigonometry";
import { useLang } from "@/lib/lang-context";

export default function Page() {
  const slug = useParams().unit as string;
  const { lang } = useLang();
  const unit = getTrigUnitLocalized(slug, lang);
  return (
    <UnitTest
      home={`/math/trigonometry/${slug}`}
      course={{ en: "Trigonometry", mn: "Тригонометр" }}
      courseKey="trigonometry"
      slug={slug}
      title={unit?.title}
      problems={unit?.testYourself}
    />
  );
}
