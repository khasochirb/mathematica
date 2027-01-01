"use client";

import { useParams } from "next/navigation";
import UnitTest from "@/components/test/UnitTest";
import { getAlg1UnitLocalized } from "@/lib/genmath-data/algebra-1";
import { useLang } from "@/lib/lang-context";

export default function Page() {
  const slug = useParams().unit as string;
  const { lang } = useLang();
  const unit = getAlg1UnitLocalized(slug, lang);
  return (
    <UnitTest
      home={`/math/algebra-1/${slug}`}
      course={{ en: "Algebra 1", mn: "Алгебр 1" }}
      courseKey="algebra-1"
      slug={slug}
      title={unit?.title}
      problems={unit?.testYourself}
    />
  );
}
