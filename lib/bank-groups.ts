// The order the problem bank page lists the course banks in: by grade, by
// subject, the integrated years, and the primary grades last (their courses
// are off the site, lib/genmath-spines.ts, but their problems are still
// there to practise). lib/bank-groups.test.ts fails if a bank is left out.
export const BANK_GROUPS: {
  id: string;
  title: { en: string; mn: string };
  note?: { en: string; mn: string };
  slugs: string[];
}[] = [
  {
    id: "grades",
    title: { en: "By grade", mn: "Ангиар" },
    note: {
      en: "The school curriculum, year by year. You write in an answer and it is checked.",
      mn: "Сургуулийн хөтөлбөрийн дагуу, анги ангиар. Хариугаа бичээд шалгуулна.",
    },
    slugs: ["6", "7", "8", "9", "10", "11", "12"],
  },
  {
    id: "subjects",
    title: { en: "By subject", mn: "Сэдвээр" },
    slugs: [
      "algebra-1",
      "algebra-2",
      "geometry",
      "solid-geometry",
      "trigonometry",
      "vectors-matrices",
      "prob-stats",
      "precalculus",
      "calculus",
    ],
  },
  {
    id: "integrated",
    title: { en: "Integrated Math", mn: "Нэгдсэн математик" },
    slugs: ["integrated-1", "integrated-2", "integrated-3"],
  },
  {
    id: "primary",
    title: { en: "Primary grades", mn: "Бага анги" },
    slugs: ["2", "3", "4"],
  },
];
