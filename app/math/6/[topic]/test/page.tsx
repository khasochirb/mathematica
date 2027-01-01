"use client";

import { useParams } from "next/navigation";
import UnitTest from "@/components/test/UnitTest";
import { getGrade6TopicLocalized } from "@/lib/genmath-data/grade-6";
import { useLang } from "@/lib/lang-context";

export default function Page() {
  const slug = useParams().topic as string;
  const { lang } = useLang();
  const unit = getGrade6TopicLocalized(slug, lang);
  return (
    <UnitTest
      home={`/math/6/${slug}`}
      course={{ en: "Grade 6", mn: "6-р анги" }}
      courseKey="6"
      slug={slug}
      title={unit?.title}
      problems={unit?.testYourself}
    />
  );
}
