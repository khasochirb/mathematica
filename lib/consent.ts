// Research consent: the text a student reads WITH a parent or guardian, and
// its version. Owner's call (21 Dec 2026): the student ticks it together with
// a parent; a separate parent confirmation is not built.
//
// The Mongolian is written natively, not translated; the English is the gist
// the owner supplied, for reference. Change the wording => bump the version,
// so every stored decision says exactly which text it answered.
//
// Without consent a student keeps every stat of their own; they are only left
// out of research exports (research_export_* in migration 019).

export const CONSENT_VERSION = "2026-12-21.mn1";

export const CONSENT_TEXT = {
  mn: {
    eyebrow: "Эцэг эх, асран хамгаалагчид",
    title: "Судалгаанд оролцох зөвшөөрөл",
    readTogether: "Энэ хэсгийг эцэг эх эсвэл асран хамгаалагчтайгаа хамт уншаад сонголтоо хамтдаа хийгээрэй.",
    body: [
      "Mongol Potential таны хүүхэд хэрхэн дасгал ажиллаж байгааг (хариулт, зарцуулсан хугацаа, оноо) бүртгэж, хичээлээ сайжруулахад ашигладаг.",
      "Та зөвшөөрвөл бид эдгээр мэдээллийг нэр, имэйл, утасны дугаарыг нь бүрэн хассан хэлбэрээр сурагчид хэрхэн хамгийн сайн сурдаг талаарх судалгаанд ашиглаж болно.",
      "Зөвшөөрлөө хүссэн үедээ эндээс цуцалж болно. Зөвшөөрөхгүй байсан ч хүүхэд тань өөрийн бүх үр дүнгээ харсаар байх бөгөөд сайт өөрчлөгдөхгүй.",
    ],
    agree: "Бид зөвшөөрч байна",
    decline: "Зөвшөөрөхгүй",
    current: "Одоогийн сонголт",
    granted: "Зөвшөөрсөн",
    declined: "Зөвшөөрөөгүй",
    none: "Сонголт хийгээгүй",
    saving: "Хадгалж байна…",
    failed: "Хадгалж чадсангүй. Дахин оролдоно уу.",
  },
  en: {
    eyebrow: "For parents and guardians",
    title: "Permission to take part in research",
    readTogether: "Read this with a parent or guardian and make the choice together.",
    body: [
      "We record how your child practices on Mongol Potential (answers, time, scores) to improve teaching.",
      "With your permission, we may also use this information, with names removed, in studies about how students learn best.",
      "You can withdraw at any time, here. If you say no, your child still sees all of their own results and nothing on the site changes.",
    ],
    agree: "We agree",
    decline: "No thanks",
    current: "Current choice",
    granted: "Agreed",
    declined: "Declined",
    none: "Not decided yet",
    saving: "Saving…",
    failed: "Could not save. Please try again.",
  },
} as const;

export type ConsentState = { granted: boolean; version: string; decidedAt: string } | null;
