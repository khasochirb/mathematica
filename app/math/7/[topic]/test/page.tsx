"use client";

import { useParams } from "next/navigation";
import UnitTest from "@/components/test/UnitTest";
import { getGrade7TopicLocalized } from "@/lib/genmath-data/grade-7";
import { useLang } from "@/lib/lang-context";

export default function Page() {
  const slug = useParams().topic as string;
  const { lang } = useLang();
  const unit = getGrade7TopicLocalized(slug, lang);
  return (
    <UnitTest
      home={`/math/7/${slug}`}
      course={{ en: "Grade 7", mn: "7-р анги" }}
      courseKey="7"
      slug={slug}
      title={unit?.title}
      problems={unit?.testYourself}
    />
  );
}
