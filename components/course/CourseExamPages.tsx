import { notFound } from "next/navigation";
import ExamRunner from "@/components/course/ExamRunner";
import ExamList from "@/components/course/ExamList";
import { getCourseExam, getCourseExams } from "@/lib/course-exam";
import ContentGate from "@/components/genmath/ContentGate";
import { HubHeader, HubShell, Ht } from "@/components/hub/HubKit";
import { EXAMS_MN } from "@/lib/course-exam-mn";

// Server components for the two exam routes. The runner itself is a client
// component; these only resolve the exam and render chrome, which keeps the
// 204-question payload off every course page that merely LINKS to an exam.

export function generateExamParams(course: string) {
  return getCourseExams(course).map((e) => ({ examId: e.meta.examId }));
}

export function CourseExamListPage({ course }: { course: string }) {
  const exams = getCourseExams(course);
  if (exams.length === 0) notFound();
  const title = exams[0].meta.courseTitle;
  // Mongolian meta exists only for papers with a full Mongolian mirror
  // (scripts/i18n/mn_exams.py); the rest stay English in both languages.
  const mn = (e: (typeof exams)[number]) => EXAMS_MN[e.meta.examId]?.meta;
  return (
    <HubShell>
      <HubHeader
        back={`/math/${course}`}
        eyebrow={{ en: title, mn: mn(exams[0])?.courseTitle ?? title }}
        title={{ en: "Year-end exams", mn: "Жилийн эцсийн шалгалт" }}
        statsLine={
          <Ht
            text={{
              en: `${exams.length} versions with different questions · every unit of the course`,
              mn: `Өөр өөр бодлоготой ${exams.length} хувилбар · курсийн бүх бүлэг`,
            }}
          />
        }
      />
      <ExamList
        exams={exams.map((e) => ({
          examId: e.meta.examId,
          course,
          title: { en: e.meta.label, mn: mn(e)?.label ?? e.meta.label },
          questions: e.meta.totalQuestions,
          minutes: e.meta.minutes,
        }))}
      />
    </HubShell>
  );
}

export function CourseExamPage({ examId }: { examId: string }) {
  const exam = getCourseExam(examId);
  if (!exam) notFound();
  // Every paper is free for a signed-in user (policy: lib/course-access.ts);
  // ContentGate keeps the sign-in wall for anonymous visitors.
  return (
    <ContentGate
      backHref={`/math/${exam.meta.course}/exam`}
      backLabel="Back to exams"
    >
      <ExamRunner exam={exam} examMn={EXAMS_MN[examId] ?? null} />
    </ContentGate>
  );
}
