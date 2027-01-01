"use client";

import { useParams } from "next/navigation";
import UnitTest from "@/components/test/UnitTest";
import { getGrade12TopicLocalized } from "@/lib/genmath-data/grade-12";
import { useLang } from "@/lib/lang-context";

export default function Page() {
  const slug = useParams().topic as string;
  const { lang } = useLang();
  const unit = getGrade12TopicLocalized(slug, lang);
  return (
    <UnitTest
      home={`/math/12/${slug}`}
      course={{ en: "Grade 12", mn: "12-р анги" }}
      courseKey="12"
      slug={slug}
      title={unit?.title}
      problems={unit?.testYourself}
    />
  );
}
