"use client";

import { useParams } from "next/navigation";
import UnitTest from "@/components/test/UnitTest";
import { getGrade3TopicLocalized } from "@/lib/genmath-data/grade-3";
import { useLang } from "@/lib/lang-context";

export default function Page() {
  const slug = useParams().topic as string;
  const { lang } = useLang();
  const unit = getGrade3TopicLocalized(slug, lang);
  return (
    <UnitTest
      home={`/math/3/${slug}`}
      course={{ en: "Grade 3", mn: "3-р анги" }}
      courseKey="4"
      slug={slug}
      title={unit?.title}
      problems={unit?.testYourself}
    />
  );
}
