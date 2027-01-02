"use client";

import { isUnpublished, publishedOnly } from "@/lib/unpublished";
import Link from "next/link";
// Spines, not the registry: the catalog lists courses, it renders no
// lesson, so it must not ship the course corpus (lib/genmath-spines.ts).
import { listGrades, GRADE6_SPINE, GRADE7_SPINE, GRADE8_SPINE, GRADE9_SPINE, GRADE10_SPINE, GRADE11_SPINE, GRADE12_SPINE, ALG1_SPINE, ALG2_SPINE, GEOMETRY_SPINE, SOLIDGEO_SPINE, TRIG_SPINE, VECMAT_SPINE, PROBSTAT_SPINE, PRECALC_SPINE, CALC_SPINE, IM1_SPINE, IM2_SPINE, IM3_SPINE } from "@/lib/genmath-spines";
import useRatings from "@/lib/use-ratings";
import {
  COURSE_DEFAULT_ATTRIBUTE,
  attributeInfo,
  recommendedCourse,
  type Band,
} from "@/lib/ratings";
import RecommendedNextCard from "@/components/ratings/RecommendedNextCard";
import {
  HubShell,
  HubHeader,
  HubActionGrid,
  HubSection,
  Ht,
  type HubActionCardDef,
} from "@/components/hub/HubKit";
import { useLang } from "@/lib/lang-context";

const BAND_COLOR: Record<Band, string> = {
  beginner: "var(--danger)",
  developing: "var(--warn)",
  strong: "var(--accent)",
  mastery: "var(--accent)",
};

const TOPIC_COUNTS: Record<number, number> = {
  // Grades 1-5 are absent because the primary band is withdrawn from the site
  // (see lib/genmath-spines.ts). Restoring the band restores their rows here,
  // counting only `live` topics as the primary spines did.
  6: GRADE6_SPINE.length,
  7: GRADE7_SPINE.length,
  8: GRADE8_SPINE.length,
  9: GRADE9_SPINE.length,
  10: GRADE10_SPINE.length,
  11: GRADE11_SPINE.length,
  12: GRADE12_SPINE.length,
};

type CourseCardDef = {
  href: string;
  title: string;
  // Mongolian title: exactly the established course name
  // (data/problembank-mn/<slug>.json "title").
  titleMn: string;
  blurb: string;
  blurbMn: string;
  // Counted from the spine, never typed: a typed count once said 8 for a
  // nine-unit course and "first three units live" for a finished one.
  units: number;
  exams: string[];
};

// The nine subject courses in three columns. Down a column is the order to
// take them in. One course serves every exam instead of per-exam duplicates;
// the card names the exams.
const STRANDS: { key: string; title: { en: string; mn: string }; courses: CourseCardDef[] }[] = [
  {
    key: "algebra",
    title: { en: "Algebra and data", mn: "Алгебр, өгөгдөл" },
    courses: [
      {
        href: "/math/algebra-1",
        title: "Algebra 1",
        titleMn: "Алгебр 1",
        blurb: "Equations, inequalities, lines, systems, quadratics.",
        blurbMn: "Тэгшитгэл, тэнцэтгэл биш, шулуун, систем, квадрат тэгшитгэл.",
        units: ALG1_SPINE.length,
        exams: ["ЭШ", "SAT"],
      },
      {
        href: "/math/algebra-2",
        title: "Algebra 2",
        titleMn: "Алгебр 2",
        blurb: "Polynomials, radicals, exponentials and logarithms, sequences.",
        blurbMn: "Олон гишүүнт, язгуур, илтгэгч ба логарифм функц, дараалал.",
        units: ALG2_SPINE.length,
        exams: ["ЭШ", "SAT", "IB"],
      },
      {
        href: "/math/prob-stats",
        title: "Probability & Statistics",
        titleMn: "Магадлал ба статистик",
        blurb: "Counting, probability, distributions, reading data.",
        blurbMn: "Комбинаторик, магадлал, тархалт, өгөгдлийн шинжилгээ.",
        units: PROBSTAT_SPINE.length,
        exams: ["ЭШ", "SAT", "IB"],
      },
    ],
  },
  {
    key: "geometry",
    title: { en: "Geometry", mn: "Геометр" },
    courses: [
      {
        href: "/math/geometry",
        title: "Geometry",
        titleMn: "Геометр",
        blurb: "Lines and angles, triangles, proof, circles, area.",
        blurbMn: "Шулуун ба өнцөг, гурвалжин, баталгаа, тойрог, талбай.",
        units: GEOMETRY_SPINE.length,
        exams: ["ЭШ", "SAT"],
      },
      {
        href: "/math/trigonometry",
        title: "Trigonometry",
        titleMn: "Тригонометр",
        blurb: "Right triangles, the unit circle, graphs, identities.",
        blurbMn: "Тэгш өнцөгт гурвалжин, нэгж тойрог, график, адилтгал.",
        units: TRIG_SPINE.length,
        exams: ["ЭШ", "SAT", "IB"],
      },
      {
        href: "/math/solid-geometry",
        title: "Solid Geometry",
        titleMn: "Огторгуйн геометр",
        blurb: "Lines and planes in space, prisms, pyramids, spheres.",
        blurbMn: "Огторгуй дахь шулуун ба хавтгай, призм, пирамид, бөмбөрцөг.",
        units: SOLIDGEO_SPINE.length,
        exams: ["ЭШ", "SAT", "IB"],
      },
    ],
  },
  {
    key: "advanced",
    title: { en: "Advanced", mn: "Ахисан түвшин" },
    courses: [
      {
        href: "/math/precalculus",
        title: "Precalculus",
        titleMn: "Прекалькулюс",
        blurb: "Functions and their graphs, trigonometric functions, conics.",
        blurbMn: "Функц ба график, тригонометр функц, конус огтлол.",
        units: PRECALC_SPINE.length,
        exams: ["ЭШ", "IB"],
      },
      {
        href: "/math/vectors-matrices",
        title: "Vectors & Matrices",
        titleMn: "Вектор ба матриц",
        blurb: "Components, dot product, determinants, inverse matrices.",
        blurbMn: "Координат, скаляр үржвэр, тодорхойлогч, урвуу матриц.",
        units: VECMAT_SPINE.length,
        exams: ["ЭШ", "IB"],
      },
      {
        href: "/math/calculus",
        title: "Calculus",
        titleMn: "Калькулюс",
        blurb: "Limits, derivatives, integrals and their uses.",
        blurbMn: "Хязгаар, уламжлал, интеграл ба тэдгээрийн хэрэглээ.",
        units: CALC_SPINE.length,
        exams: ["ЭШ", "IB"],
      },
    ],
  },
];

// The IM pathway sits BESIDE the school bands (blueprint): a different route
// through the same mathematics, each year mixing algebra, geometry and
// statistics.
const IM_COURSES: CourseCardDef[] = [
  {
    href: "/math/integrated-1",
    title: "Integrated Math 1",
    titleMn: "Нэгдсэн математик 1",
    blurb: "Linear functions, systems, transformations, data.",
    blurbMn: "Шугаман функц, систем, хувиргалт, өгөгдөл.",
    units: IM1_SPINE.length,
    exams: ["SAT"],
  },
  {
    href: "/math/integrated-2",
    title: "Integrated Math 2",
    titleMn: "Нэгдсэн математик 2",
    blurb: "Quadratics, similarity, circles, probability.",
    blurbMn: "Квадрат функц, төсөөтэй дүрс, тойрог, магадлал.",
    units: IM2_SPINE.length,
    exams: ["SAT"],
  },
  {
    href: "/math/integrated-3",
    title: "Integrated Math 3",
    titleMn: "Нэгдсэн математик 3",
    blurb: "Polynomials, logarithms, trigonometric functions, inference.",
    blurbMn: "Олон гишүүнт, логарифм, тригонометр функц, статистик дүгнэлт.",
    units: IM3_SPINE.length,
    exams: ["SAT"],
  },
];

const BANDS: { id: string; title: { en: string; mn: string }; grades: number[] }[] = [
  { id: "mid-school", title: { en: "Middle school", mn: "Дунд анги" }, grades: [6, 7, 8, 9] },
  { id: "high-school", title: { en: "High school", mn: "Ахлах анги" }, grades: [10, 11, 12] },
];

// The three doors above the catalog, the same row the exam hubs have. The
// problem bank is linked from here and from inside each course, nowhere else
// on this page.
const DOORS: HubActionCardDef[] = [
  {
    href: "/math/placement/mid",
    title: { en: "Find your grade", mn: "Түвшин тогтоох" },
    subtitle: {
      en: "A short test that shows which grade to start in.",
      mn: "Аль ангиас эхлэхийг тань богино тестээр тогтооно.",
    },
    role: "placement",
    links: [
      { href: "/math/placement/mid", label: { en: "Grades 6–9", mn: "6-9-р анги" } },
      { href: "/math/placement/high", label: { en: "Grades 10–12", mn: "10-12-р анги" } },
    ],
  },
  {
    href: "/math/problem-bank",
    title: { en: "Problem bank", mn: "Бодлогын сан" },
    subtitle: {
      en: "Problems for every course on this page, sorted by grade, subject and unit.",
      mn: "Энд байгаа бүх курсын бодлогыг анги, сэдэв, бүлгээр нь ангилсан.",
    },
    role: "drill",
  },
  {
    href: "/math/problem-bank#pdf",
    title: { en: "Practice PDFs", mn: "Дасгалын PDF" },
    subtitle: {
      en: "Choose topics and download up to six different sheets to print.",
      mn: "Сэдвээ сонгоод, өөр өөр бодлоготой 6 хүртэл PDF татаж хэвлэнэ.",
    },
    role: "worksheets",
  },
];

// Year-end exams sit with the courses they close: two grades, and every
// Integrated Math year.
const GRADE_EXAMS = [
  { slug: "9", label: { en: "Grade 9", mn: "9-р анги" } },
  { slug: "12", label: { en: "Grade 12", mn: "12-р анги" } },
];
const INTEGRATED_EXAMS = [1, 2, 3].map((n) => ({
  slug: `integrated-${n}`,
  label: { en: `Integrated Math ${n}`, mn: `Нэгдсэн математик ${n}` },
}));

function ExamLinks({ id, exams }: { id?: string; exams: { slug: string; label: { en: string; mn: string } }[] }) {
  return (
    <p id={id} className="flex flex-wrap items-center gap-2 mt-3 text-[14px]" style={{ color: "var(--fg-2)", scrollMarginTop: 96 }}>
      <span className="mr-1">
        <Ht text={{ en: "Year-end exams:", mn: "Жилийн эцсийн шалгалт:" }} />
      </span>
      {exams.map((e) => (
        <Link key={e.slug} href={`/math/${e.slug}/exam`} className="btn btn-line">
          <Ht text={e.label} />
        </Link>
      ))}
    </p>
  );
}

function GradeCard({ grade }: { grade: number }) {
  const n = TOPIC_COUNTS[grade] ?? 0;
  return (
    <Link href={`/math/${grade}`} className="card-edit flex flex-col items-center text-center px-2 py-4">
      <span className="title" style={{ fontSize: 20, lineHeight: 1.2, color: "var(--fg)" }}>
        <Ht text={{ en: `Grade ${grade}`, mn: `${grade}-р анги` }} />
      </span>
      <span className="text-[13px] mt-1" style={{ color: "var(--fg-2)" }}>
        <Ht text={{ en: `${n} topics`, mn: `${n} сэдэв` }} />
      </span>
    </Link>
  );
}

export default function MathLandingPage() {
  const grades = listGrades();
  const { profile } = useRatings();
  const { lang } = useLang();
  const mn = lang === "mn";
  const rec = recommendedCourse(profile);
  const isLive = (grade: number) =>
    !isUnpublished(`/math/${grade}`) && (grades.find((g) => g.grade === grade)?.active ?? false);
  // The student's attribute rating behind each course card ("your rating on
  // this course's domain") — only for RATED attributes; unrated shows nothing.
  const courseChip = (href: string) => {
    if (!profile.hasAnyEvidence) return null;
    const attrKey = COURSE_DEFAULT_ATTRIBUTE[`course:${href.slice("/math/".length)}`];
    if (!attrKey) return null;
    const a = profile.attributes.find((x) => x.key === attrKey)!;
    if (!a.rated) return null;
    return { info: attributeInfo(attrKey), score: a.score, band: a.band, provisional: a.provisional };
  };

  const renderCourseCard = (c: CourseCardDef) => {
    const chip = courseChip(c.href);
    return (
      <Link key={c.href} href={c.href} className="card-edit flex flex-col gap-1.5 px-5 py-4">
        <span className="title" style={{ fontSize: 18, letterSpacing: "-0.01em", color: "var(--fg)", lineHeight: 1.15 }}>
          {mn ? c.titleMn : c.title}
        </span>
        <span className="text-[13px]" style={{ color: "var(--fg-2)" }}>
          {mn ? c.blurbMn : c.blurb}
        </span>
        <span className="mt-auto pt-1 text-[12.5px]" style={{ color: "var(--fg-3)" }}>
          {mn ? `${c.units} бүлэг` : `${c.units} units`} · {c.exams.join(", ")}
          {chip && (
            <span className="tabular" title={mn ? chip.info.mn : chip.info.en} style={{ color: BAND_COLOR[chip.band] }}>
              {" · "}
              {mn ? "Таны үнэлгээ" : "Your rating"} {chip.score}
              {chip.provisional ? "*" : ""}
            </span>
          )}
        </span>
      </Link>
    );
  };

  const subjects = publishedOnly(STRANDS.flatMap((s) => s.courses));
  const integrated = publishedOnly(IM_COURSES);

  return (
    <HubShell>
      <HubHeader
        eyebrow={{ en: "Grades 6–12", mn: "6-12-р анги" }}
        title="Courses"
        statsLine={
          <Ht
            text={{
              en: `7 grades · ${subjects.length} subjects · ${integrated.length} Integrated Math years`,
              mn: `7 анги · ${subjects.length} сэдвийн курс · Нэгдсэн математикийн ${integrated.length} жил`,
            }}
          />
        }
      />

      {/* Course recommendation from the ratings profile, once there is one. */}
      {rec && (
        <div className="mb-4">
          <RecommendedNextCard rec={rec} />
        </div>
      )}

      <HubActionGrid cards={DOORS} />

      {/* PRIMARY BAND WITHDRAWN 2026-08-13 (owner: "elementary is the last
          last thing we worry about — you can even remove them from the
          website now"). The grades 2-4 courses stay in the repo and in the
          gates; lib/genmath-spines ALL_GRADES marks 1-5 inactive. Bringing
          the band back is one more entry in BANDS. */}
      <HubSection
        id="grades"
        title={{ en: "By grade", mn: "Ангиар" }}
        note={{ en: "The Mongolian school curriculum, year by year.", mn: "Монголын сургуулийн хөтөлбөрийн дагуу, анги ангиар." }}
      >
        {/* Seven equal tiles in one row on a desktop: four, then three. */}
        <div className="grid md:grid-cols-7 gap-x-2.5 gap-y-5">
          {BANDS.map((b) => (
            <div key={b.id} id={b.id} className={b.grades.length === 4 ? "md:col-span-4" : "md:col-span-3"} style={{ scrollMarginTop: 96 }}>
              <h3 className="text-[14px] mb-2" style={{ fontWeight: 600, color: "var(--fg-1)" }}>
                <Ht text={b.title} />
              </h3>
              <div className={`grid gap-2.5 ${b.grades.length === 4 ? "grid-cols-2 sm:grid-cols-4" : "grid-cols-3"}`}>
                {b.grades.filter(isLive).map((g) => (
                  <GradeCard key={g} grade={g} />
                ))}
              </div>
            </div>
          ))}
        </div>
        <ExamLinks id="exams" exams={GRADE_EXAMS} />
      </HubSection>

      {/* `#topics` is a public deep link. */}
      {subjects.length > 0 && (
        <HubSection
          id="topics"
          title={{ en: "By subject", mn: "Сэдвийн курсууд" }}
          note={{
            en: "Each group runs from first to last. The card names the exams the course helps with.",
            mn: "Курсүүдийг дээрээс доош дарааллаар нь үзнэ. Карт дээр аль шалгалтад хэрэг болохыг бичсэн.",
          }}
        >
          <div className="grid grid-cols-1 md:grid-cols-3 gap-x-2.5 gap-y-5">
            {STRANDS.map((s) => (
              <div key={s.key} className="flex flex-col">
                <h3 className="text-[14px] mb-2" style={{ fontWeight: 600, color: "var(--fg-1)" }}>
                  <Ht text={s.title} />
                </h3>
                <div className="grid md:grid-rows-3 flex-1 gap-2.5">{publishedOnly(s.courses).map(renderCourseCard)}</div>
              </div>
            ))}
          </div>
        </HubSection>
      )}

      {integrated.length > 0 && (
        <HubSection
          id="integrated"
          title={{ en: "Integrated Math", mn: "Нэгдсэн математик" }}
          note={{
            en: "Algebra, geometry and statistics together in each year. After the third year comes Precalculus.",
            mn: "Жил бүр алгебр, геометр, статистикийг хамтад нь заана. Гурав дахь жилийн дараа Прекалькулюс үзнэ.",
          }}
        >
          <div className="grid grid-cols-1 md:grid-cols-3 gap-2.5">{integrated.map(renderCourseCard)}</div>
          <ExamLinks exams={INTEGRATED_EXAMS} />
        </HubSection>
      )}
    </HubShell>
  );
}
