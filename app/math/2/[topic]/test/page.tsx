"use client";

import { useParams } from "next/navigation";
import UnitTest from "@/components/test/UnitTest";
import { getGrade2TopicLocalized } from "@/lib/genmath-data/grade-2";
import { useLang } from "@/lib/lang-context";

export default function Page() {
  const slug = useParams().topic as string;
  const { lang } = useLang();
  const unit = getGrade2TopicLocalized(slug, lang);
  return (
    <UnitTest
      home={`/math/2/${slug}`}
      course={{ en: "Grade 2", mn: "2-р анги" }}
      courseKey="3"
      slug={slug}
      title={unit?.title}
      problems={unit?.testYourself}
    />
  );
}
