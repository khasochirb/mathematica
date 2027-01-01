"use client";

import { useParams } from "next/navigation";
import UnitTest from "@/components/test/UnitTest";
import { getProbStatUnitLocalized } from "@/lib/genmath-data/prob-stats";
import { useLang } from "@/lib/lang-context";

export default function Page() {
  const slug = useParams().unit as string;
  const { lang } = useLang();
  const unit = getProbStatUnitLocalized(slug, lang);
  return (
    <UnitTest
      home={`/math/prob-stats/${slug}`}
      course={{ en: "Probability & Statistics", mn: "Магадлал ба статистик" }}
      courseKey="prob-stats"
      slug={slug}
      title={unit?.title}
      problems={unit?.testYourself}
    />
  );
}
