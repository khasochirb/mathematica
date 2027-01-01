"use client";

import { useParams } from "next/navigation";
import UnitTest from "@/components/test/UnitTest";
import { getSolidGeoUnitLocalized } from "@/lib/genmath-data/solid-geometry";
import { useLang } from "@/lib/lang-context";

export default function Page() {
  const slug = useParams().unit as string;
  const { lang } = useLang();
  const unit = getSolidGeoUnitLocalized(slug, lang);
  return (
    <UnitTest
      home={`/math/solid-geometry/${slug}`}
      course={{ en: "Solid Geometry", mn: "Огторгуйн геометр" }}
      courseKey="solid-geometry"
      slug={slug}
      title={unit?.title}
      problems={unit?.testYourself}
    />
  );
}
