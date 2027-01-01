"use client";

import { useParams } from "next/navigation";
import UnitTest from "@/components/test/UnitTest";
import { getGrade11TopicLocalized } from "@/lib/genmath-data/grade-11";
import { useLang } from "@/lib/lang-context";

export default function Page() {
  const slug = useParams().topic as string;
  const { lang } = useLang();
  const unit = getGrade11TopicLocalized(slug, lang);
  return (
    <UnitTest
      home={`/math/11/${slug}`}
      course={{ en: "Grade 11", mn: "11-р анги" }}
      courseKey="11"
      slug={slug}
      title={unit?.title}
      problems={unit?.testYourself}
    />
  );
}
