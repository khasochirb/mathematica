"use client";

import { useParams } from "next/navigation";
import UnitTest from "@/components/test/UnitTest";
import { getAlg2UnitLocalized } from "@/lib/genmath-data/algebra-2";
import { useLang } from "@/lib/lang-context";

export default function Page() {
  const slug = useParams().unit as string;
  const { lang } = useLang();
  const unit = getAlg2UnitLocalized(slug, lang);
  return (
    <UnitTest
      home={`/math/algebra-2/${slug}`}
      course={{ en: "Algebra 2", mn: "Алгебр 2" }}
      courseKey="algebra-2"
      slug={slug}
      title={unit?.title}
      problems={unit?.testYourself}
    />
  );
}
