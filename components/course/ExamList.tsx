"use client";

import { useEffect, useState } from "react";
import type { HubText } from "@/components/hub/HubKit";
import TestList, { runState, type TestListRow } from "@/components/test/TestList";
import { useAuth } from "@/lib/auth-context";
import { examRunKey, loadExamResult } from "@/lib/course-exam";

export interface ExamListItem {
  examId: string;
  course: string;
  title: HubText;
  questions: number;
  minutes: number;
}

/** A course's exams with the last score, read from this device after mount. */
export default function ExamList({ exams }: { exams: ExamListItem[] }) {
  const { user } = useAuth();
  const [mine, setMine] = useState<Record<string, Pick<TestListRow, "state" | "score">>>({});

  useEffect(() => {
    setMine(
      Object.fromEntries(
        exams.map(({ examId }) => {
          const r = user?.id ? loadExamResult(user.id, examId) : null;
          return [examId, { state: runState(examRunKey(examId, user?.id)), score: r ? `${r.correct}/${r.total}` : undefined }];
        }),
      ),
    );
  }, [user?.id, exams]);

  return (
    <TestList
      sections={[
        {
          key: "exams",
          rows: exams.map((e) => ({
            key: e.examId,
            href: `/math/${e.course}/exam/${e.examId}`,
            title: e.title,
            questions: e.questions,
            minutes: e.minutes,
            state: mine[e.examId]?.state ?? "new",
            score: mine[e.examId]?.score,
            pdf: { kind: "exam" as const, examId: e.examId },
          })),
        },
      ]}
    />
  );
}
