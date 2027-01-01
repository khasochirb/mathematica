"use client";

import { useParams } from "next/navigation";
import UnitTest from "@/components/test/UnitTest";
import { getGeometryUnitLocalized } from "@/lib/genmath-data/geometry";
import { useLang } from "@/lib/lang-context";

export default function Page() {
  const slug = useParams().unit as string;
  const { lang } = useLang();
  const unit = getGeometryUnitLocalized(slug, lang);
  return (
    <UnitTest
      home={`/math/geometry/${slug}`}
      course={{ en: "Geometry", mn: "Геометр" }}
      courseKey="geometry"
      slug={slug}
      title={unit?.title}
      problems={unit?.testYourself}
    />
  );
}
