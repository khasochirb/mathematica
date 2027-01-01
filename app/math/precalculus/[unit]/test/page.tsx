"use client";

import { useParams } from "next/navigation";
import UnitTest from "@/components/test/UnitTest";
import { getPrecalcUnitLocalized } from "@/lib/genmath-data/precalculus";
import { useLang } from "@/lib/lang-context";

export default function Page() {
  const slug = useParams().unit as string;
  const { lang } = useLang();
  const unit = getPrecalcUnitLocalized(slug, lang);
  return (
    <UnitTest
      home={`/math/precalculus/${slug}`}
      course={{ en: "Precalculus", mn: "Прекалькулюс" }}
      courseKey="precalculus"
      slug={slug}
      title={unit?.title}
      problems={unit?.testYourself}
    />
  );
}
