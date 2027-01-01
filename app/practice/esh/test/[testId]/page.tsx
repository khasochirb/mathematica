"use client";

import { useCallback, useEffect, useMemo, useState } from "react";
import { useParams, useRouter } from "next/navigation";
import EshFigure from "@/components/esh/EshFigure";
import Section2Problem from "@/components/esh/Section2Problem";
import {
  Options,
  QuestionText,
  TestIntro,
  TestLoading,
  TestMissing,
  TestSitting,
  useT,
  type TestNavItem,
} from "@/components/test/TestKit";
import useTestSession from "@/lib/use-test-session";
import useFlaggedQuestions from "@/lib/use-flagged-questions";
import usePerformance from "@/lib/use-performance";
import { useQuestionTimers } from "@/lib/use-question-timer";
import { getTestInfo, getTestQuestions } from "@/lib/esh-questions";
import {
  composeSlotAnswer,
  getTestSection2,
  gradeSection2Subproblem,
  parseSlotLabel,
  section2FlagNumber,
  section2Problems,
} from "@/lib/esh-section2";
import { ESH_MINUTES, eshTestListHref, eshTestNeedsAccount } from "@/lib/esh-test-access";
import { useAuth } from "@/lib/auth-context";

// An ЭШ paper: 36 multiple-choice questions, then the Section 2 problems, one
// screen each with all their parts, as on the printed paper. The sitting lives
// in useTestSession, which the results page and the progress report read.

export default function EshTestPage() {
  const testKey = (useParams().testId as string).toUpperCase();
  const router = useRouter();
  const { t } = useT();
  const { isAuthenticated, loading: authLoading } = useAuth();
  const sessions = useTestSession();
  const flaggedHook = useFlaggedQuestions();
  const perf = usePerformance();
  // A question's time is the sum of its visits; attempts are recorded at the end.
  const timers = useQuestionTimers();

  const [mounted, setMounted] = useState(false);
  const [open, setOpen] = useState(false);
  const [leaving, setLeaving] = useState(false);
  const [index, setIndex] = useState(0);
  useEffect(() => setMounted(true), []);

  const info = getTestInfo(testKey);
  const questions = useMemo(() => getTestQuestions(testKey), [testKey]);
  const section2 = useMemo(() => getTestSection2(testKey) ?? [], [testKey]);
  const problems = useMemo(() => section2Problems(section2), [section2]);
  const home = { href: eshTestListHref(info) };

  const session = mounted ? sessions.getActiveSessionForTest(testKey) : undefined;
  const question = index < questions.length ? questions[index] : undefined;
  const problem = question ? undefined : problems[index - questions.length];

  // Section 2 screens focus null: one screen holds several sub-answers, so
  // per-part time is not something this page can honestly measure.
  const focus = open ? question?.source ?? null : null;
  useEffect(() => {
    timers.focus(focus);
  }, [focus, timers]);

  const finish = useCallback(async () => {
    if (!session) return;
    setLeaving(true);
    const completed = sessions.completeSession(session.id);
    for (const q of questions) {
      const answer = completed?.answers[q.questionNumber];
      if (!answer) continue;
      perf.recordAttempt({
        questionSource: q.source,
        topic: q.topic,
        subtopic: q.subtopic,
        selectedAnswer: answer,
        correctAnswer: q.answer,
        isCorrect: answer === q.answer,
        source: "test",
        timeSpentSeconds: timers.secondsFor(q.source),
      });
    }
    // Section 2 goes into the same stream, one row per part the student
    // touched, and as a batch to its own table for the per-box detail.
    const s2 = session.section2Answers ?? {};
    for (const item of section2) {
      const letters = s2[item.source];
      if (!letters || Object.values(letters).every((v) => !v)) continue;
      perf.recordAttempt({
        questionSource: item.source,
        topic: item.topic ?? "other",
        subtopic: item.subtopic ?? "",
        selectedAnswer: item.slots.map((s) => composeSlotAnswer(s, letters)).join(","),
        correctAnswer: item.slots.map((s) => s.answer).join(","),
        isCorrect: gradeSection2Subproblem(item, letters).correct,
        source: "test",
      });
    }
    if (section2.length && Object.keys(s2).length > 0) {
      try {
        await sessions.submitSection2Attempts(session.id);
      } catch {
        // Signed out or offline: already queued for retry, and the results
        // page grades Section 2 on the device anyway.
      }
    }
    router.push(`/practice/esh/test/${testKey.toLowerCase()}/results?session=${session.id}`);
  }, [session, sessions, questions, section2, perf, timers, router, testKey]);

  if (!info) return <TestMissing home={home} />;
  if (!mounted || authLoading || leaving) return <TestLoading />;

  // ── intro ──────────────────────────────────────────────────────────
  if (!session || !open) {
    const needsAccount = !isAuthenticated && eshTestNeedsAccount(info);
    const start = () => {
      if (needsAccount) {
        router.push(`/sign-in?next=${encodeURIComponent(`/practice/esh/test/${testKey.toLowerCase()}`)}`);
        return;
      }
      if (session) sessions.abandonSession(session.id);
      sessions.startSession(testKey);
      setIndex(0);
      setOpen(true);
    };
    return (
      <TestIntro
        home={home}
        title={info.label}
        kind={t("ЭШ · Mathematics", "ЭШ · Математик")}
        questions={questions.length + problems.length}
        minutes={ESH_MINUTES}
        marks={2 * questions.length + section2.reduce((s, x) => s + x.points, 0)}
        rules={[
          problems.length
            ? t(
                `Section 1 has ${questions.length} multiple-choice questions, 2 points each. Section 2 has ${problems.length} problems where you fill in the digits.`,
                `1-р хэсэг ${questions.length} сонгох бодлоготой, тус бүр 2 оноо. 2-р хэсэгт цифр нөхөх ${problems.length} бодлого бий.`,
              )
            : t(`${questions.length} multiple-choice questions, 2 points each.`, `Сонгох ${questions.length} бодлого, тус бүр 2 оноо.`),
          t("You can move freely between the questions.", "Бодлогуудын хооронд чөлөөтэй шилжиж болно."),
          t("When the time is up, the test closes by itself.", "Хугацаа дуусахад тест өөрөө хаагдана."),
          t("You see the answers and solutions after you finish.", "Хариу, бодолтыг тестээ дуусгасны дараа харна."),
          ...(needsAccount ? [t("You need a free account to start this test.", "Энэ тестийг эхлэхийн тулд үнэгүй бүртгүүлнэ.")] : []),
        ]}
        inProgress={!!session}
        onStart={start}
        onContinue={() => setOpen(true)}
      />
    );
  }

  // ── sitting ────────────────────────────────────────────────────────
  const s2Answers = session.section2Answers ?? {};
  const problemState = (items: typeof section2): TestNavItem["state"] => {
    let filled = 0;
    let all = 0;
    for (const item of items) {
      for (const slot of item.slots) {
        for (const letter of parseSlotLabel(slot.label).varPart) {
          all += 1;
          if (s2Answers[item.source]?.[letter]) filled += 1;
        }
      }
    }
    return filled === 0 ? "empty" : filled === all ? "done" : "part";
  };

  const number = question ? question.questionNumber : section2FlagNumber(index - questions.length);
  const answer = question ? session.answers[question.questionNumber] || null : null;

  return (
    <TestSitting
      title={info.label}
      clock={{ startedAt: session.startedAt, minutes: ESH_MINUTES }}
      exitHref={home.href}
      groups={[
        {
          title: t("Section 1", "1-р хэсэг"),
          items: questions.map((q) => ({
            key: q.source,
            label: String(q.questionNumber),
            state: session.answers[q.questionNumber] ? "done" : "empty",
            flagged: session.flagged.includes(q.questionNumber),
          })),
        },
        ...(problems.length
          ? [
              {
                title: t("Section 2", "2-р хэсэг"),
                items: problems.map((p, i) => ({
                  key: p.id,
                  label: p.id,
                  state: problemState(p.items),
                  flagged: session.flagged.includes(section2FlagNumber(i)),
                })),
              },
            ]
          : []),
      ]}
      index={index}
      onIndex={setIndex}
      note={
        question
          ? problems.length
            ? t("Section 1 · 2 points", "1-р хэсэг · 2 оноо")
            : t("2 points", "2 оноо")
          : t(
              `Section 2 · ${problem?.items.reduce((s, x) => s + x.points, 0)} points`,
              `2-р хэсэг · ${problem?.items.reduce((s, x) => s + x.points, 0)} оноо`,
            )
      }
      onFlag={() => {
        sessions.toggleFlag(session.id, number);
        if (question) flaggedHook.toggleFlag(question.source, testKey, question.topic, question.difficulty, session.id);
      }}
      onFinish={finish}
    >
      {question && (
        <>
          {question.figure && <EshFigure {...question.figure} />}
          <QuestionText text={question.body} />
          <Options
            options={Object.entries(question.options ?? {}).map(([key, text]) => ({ key, text }))}
            selected={answer}
            onSelect={(k) => sessions.setAnswer(session.id, question.questionNumber, k === answer ? "" : k)}
          />
        </>
      )}
      {problem && (
        <Section2Problem
          items={problem.items}
          section2Answers={s2Answers}
          onAnswerChange={(source, slotLabel, full) => {
            // The card hands back a slot's whole answer; the session stores
            // one digit per letter.
            const { prefix, varPart } = parseSlotLabel(slotLabel);
            const digits = full.slice(prefix.length);
            for (let i = 0; i < varPart.length; i++) {
              const ch = digits[i];
              sessions.setSection2Answer(session.id, source, varPart[i], ch && ch !== " " ? ch : "");
            }
          }}
        />
      )}
    </TestSitting>
  );
}
