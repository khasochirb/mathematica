"use client";

import { useParams } from "next/navigation";
import UnitTest from "@/components/test/UnitTest";
import { getGrade4TopicLocalized } from "@/lib/genmath-data/grade-4";
import { useLang } from "@/lib/lang-context";

export default function Page() {
  const slug = useParams().topic as string;
  const { lang } = useLang();
  const unit = getGrade4TopicLocalized(slug, lang);
  return (
    <UnitTest
      home={`/math/4/${slug}`}
      course={{ en: "Grade 4", mn: "4-р анги" }}
      courseKey="5"
      slug={slug}
      title={unit?.title}
      problems={unit?.testYourself}
    />
  );
}
