"use client";

import { useParams } from "next/navigation";
import UnitTest from "@/components/test/UnitTest";
import { getGrade9TopicLocalized } from "@/lib/genmath-data/grade-9";
import { useLang } from "@/lib/lang-context";

export default function Page() {
  const slug = useParams().topic as string;
  const { lang } = useLang();
  const unit = getGrade9TopicLocalized(slug, lang);
  return (
    <UnitTest
      home={`/math/9/${slug}`}
      course={{ en: "Grade 9", mn: "9-р анги" }}
      courseKey="9"
      slug={slug}
      title={unit?.title}
      problems={unit?.testYourself}
    />
  );
}
