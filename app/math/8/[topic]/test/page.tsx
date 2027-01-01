"use client";

import { useParams } from "next/navigation";
import UnitTest from "@/components/test/UnitTest";
import { getGrade8TopicLocalized } from "@/lib/genmath-data/grade-8";
import { useLang } from "@/lib/lang-context";

export default function Page() {
  const slug = useParams().topic as string;
  const { lang } = useLang();
  const unit = getGrade8TopicLocalized(slug, lang);
  return (
    <UnitTest
      home={`/math/8/${slug}`}
      course={{ en: "Grade 8", mn: "8-р анги" }}
      courseKey="8"
      slug={slug}
      title={unit?.title}
      problems={unit?.testYourself}
    />
  );
}
