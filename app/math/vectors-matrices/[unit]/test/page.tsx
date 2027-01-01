"use client";

import { useParams } from "next/navigation";
import UnitTest from "@/components/test/UnitTest";
import { getVecMatUnitLocalized } from "@/lib/genmath-data/vectors-matrices";
import { useLang } from "@/lib/lang-context";

export default function Page() {
  const slug = useParams().unit as string;
  const { lang } = useLang();
  const unit = getVecMatUnitLocalized(slug, lang);
  return (
    <UnitTest
      home={`/math/vectors-matrices/${slug}`}
      course={{ en: "Vectors & Matrices", mn: "Вектор ба матриц" }}
      courseKey="vectors-matrices"
      slug={slug}
      title={unit?.title}
      problems={unit?.testYourself}
    />
  );
}
