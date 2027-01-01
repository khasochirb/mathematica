"use client";

import { useParams } from "next/navigation";
import UnitTest from "@/components/test/UnitTest";
import { getGrade10TopicLocalized } from "@/lib/genmath-data/grade-10";
import { useLang } from "@/lib/lang-context";

export default function Page() {
  const slug = useParams().topic as string;
  const { lang } = useLang();
  const unit = getGrade10TopicLocalized(slug, lang);
  return (
    <UnitTest
      home={`/math/10/${slug}`}
      course={{ en: "Grade 10", mn: "10-р анги" }}
      courseKey="10"
      slug={slug}
      title={unit?.title}
      problems={unit?.testYourself}
    />
  );
}
