// PRACTICE IS WRITE-IN (Khas, 23 Dec 2026: "multiple choices should only be
// for practice tests ... actual solving problems").
//
// The bank stores four options with every problem, because practice tests need
// them. Practice never shows them. Most problems read the same without their
// options; this module deals with the ones that do not:
//
//   reworded  "Which expression is equivalent to $(x-5)(x-4)$?" asks the
//             student to pick. In practice it says "Expand $(x-5)(x-4)$."
//   left out  "Which statement is true?" has nothing to solve once the
//             statements are gone. These stay in the bank and in tests.
//
// Client-safe: no corpus import. lib/bank-practice.test.ts fails if any
// problem that leans on its options reaches practice.

import type { BankTopic } from "@/lib/problem-bank";

/** Problem types that only make sense with their options in view. */
const TEST_ONLY_FORMS = new Set([
  "G12-VC3", // which of these vectors
  "G9-SI1", "G9-SI2", // which of these points
  "g3-fact-family", "g3-sorting", "g3-receipt",
  "g4-data-question",
  "g5-distributive-split",
  "g8-closure",
  "finding-a-counterexample",
  "triangle-inequality",
  "im1-prove-parallelogram",
  "im1-right-angle-condition",
  "im1-compare-spread",
  "im1-association-claim",
  "im1-outlier-effect",
  "im1-sys-inequality-point",
  "im2-irrational-combination",
  "im3-confidence-interpret",
  "sat-psd-outlier",
  "sat-claim-design",
]);

/** Single problems inside otherwise fine types: the list is in the options. */
const TEST_ONLY_STATEMENT = [
  /^Which is the (largest|greatest|smallest)\?$/,
  /which is a FACTOR of the first term\?$/,
  /^Which equation has the solution/,
  /is the solution of which equation\?$/,
  /^Аль тэгшитгэлийн шийд нь/,
  /аль тэгшитгэлийн шийд вэ\?$/,
];

type Rule = [RegExp, string];

const REWORD: Record<string, Rule[]> = {
  antiderivative: [
    [/^Which of the following is an antiderivative of (.+)\?$/, "Find an antiderivative of $1."],
    [/^Дараахын аль нь (.+) функцийн эх функц вэ\?$/, "$1 функцийн нэг эх функцийг олоорой."],
  ],
  "point-on-circle": [
    [/^The terminal point of (.+) on the unit circle is which of the following\?$/, "Find the terminal point of $1 on the unit circle."],
    [/^(.+) хүрэх цэг аль нь вэ\?$/, "$1 хүрэх цэгийг олоорой."],
  ],
  "general-solution-form": [
    [/^Which of the following lists ALL solutions of (.+)\?$/, "Find all solutions of $1. Let $k$ be any integer."],
    [/^Аль нь (.+) тэгшитгэлийн БҮХ шийдийг заасан бэ\?$/, "$$k$ дурын бүхэл тоо байхад $1 тэгшитгэлийн бүх шийдийг олоорой."],
  ],
  "im2-polynomial-identity": [
    [/^Which expression is equivalent to (.+)\?$/, "Factor $1."],
    [/^Аль илэрхийлэл (.+) илэрхийлэлтэй тэнцүү вэ\?$/, "$1 илэрхийллийг үржигдэхүүн болгон задлаарай."],
  ],
  "sat-adv-factored-form": [[/^Which of the following is equivalent to (.+)\?$/, "Factor $1."]],
  "sat-eq-expand": [[/^Which expression is equivalent to (.+)\?$/, "Expand and simplify $1."]],
  "sat-eq-rational": [[/^For (.+), which expression is equivalent to (.+)\?$/, "For $1, simplify $2."]],
  "g8-first-move": [
    [/^Which line opens the brackets of (.+) correctly\?$/, "Open the brackets in $1. Do not solve."],
    [/^(.+) тэгшитгэлийн хаалтыг зөв нээсэн мөр аль нь вэ\?$/, "$1 тэгшитгэлийн хаалтыг нээгээрэй. Тэгшитгэлийг бодох шаардлагагүй."],
    [/Which equation finds (the week when .+?)\? /, "Write an equation that finds $1. "],
    [/ олох тэгшитгэл аль нь вэ\? /, " олох тэгшитгэлийг бичээрэй. "],
  ],
  "G9-LM3": [
    [/Which model is correct\?$/, "Write the equation of the model."],
    [/Аль загвар нь зөв бэ\?$/, "Загварын тэгшитгэлийг бичээрэй."],
  ],
};
REWORD["g8-find-error"] = REWORD["g8-first-move"];
REWORD["im3-point-on-circle"] = REWORD["point-on-circle"];

/** "Which equation ...?" with the equations gone: the student writes it. */
const WRITE_IT: Rule[] = [
  [/which equation is right\?/, "write the equation."],
  [/ гэвэл аль тэгшитгэл зөв бэ\?/, " гэж аваад тэгшитгэлийг бичээрэй."],
  [/^Which expression means '(.+)'\?$/, "Write an expression for “$1”."],
  [/^Аль илэрхийлэл нь «(.+)» гэсэн утгатай вэ\?$/, "«$1» гэснийг илэрхийллээр бичээрэй."],
  [/Which model fits\?$/, "Write the equation of the model."],
  [/Аль загвар нь тохирох вэ\?$/, "Загварын тэгшитгэлийг бичээрэй."],
  [/Which equation (finds|gives) (.+)\?$/, "Write an equation that $1 $2."],
  [/ олох тэгшитгэл аль нь вэ\?$/, " олох тэгшитгэлийг бичээрэй."],
  [/Which inequality says so, with (.+)\?$/, "Write an inequality that says so, with $1."],
  [/ авна гэвэл энэ нөхцөлийг аль тэнцэтгэл биш илэрхийлэх вэ\?$/, " авна гэж үзээд энэ нөхцөлийг тэнцэтгэл бишээр бичээрэй."],
  [/Which inequality is it\?$/, "Write the inequality."],
  [/Энэ муж аль тэнцэтгэл бишийг илэрхийлэх вэ\?$/, "Энэ мужийг тэнцэтгэл бишээр бичээрэй."],
  [/Which rule describes this translation\?$/, "Write the rule for this translation."],
  [/Энэ параллель зөөлтийг аль дүрэм илэрхийлэх вэ\?$/, "Энэ параллель зөөлтийн дүрмийг бичээрэй."],
  [/Which expression gives (.+)\?$/, "Write an expression for $1."],
  [/which equation models this\?$/, "write an equation for this."],
  [/Which INEQUALITY describes (.+)\?$/, "Write an inequality for $1."],
  [/ гэвэл (.+) болохыг аль тэгшитгэл илэрхийлэх вэ\?$/, " гэж аваад $1 болох тэгшитгэлийг бичээрэй."],
  [/ПЕРИМЕТРИЙГ аль илэрхийлэл өгөх вэ\?$/, "Периметрийг илэрхийллээр бичээрэй."],
  [/ гэвэл энэ нөхцөлийг аль тэгшитгэл илэрхийлэх вэ\?$/, " гэж аваад энэ нөхцөлийг тэгшитгэлээр бичээрэй."],
  [/ гэвэл үүнийг аль ТЭНЦЭТГЭЛ БИШ илэрхийлэх вэ\?$/, " гэж аваад үүнийг тэнцэтгэл бишээр бичээрэй."],
  [/^Given \$(\\sin .+?) = k\$, which expression also equals \$k\$\?$/, "Write $$$1$ as the cosine of an acute angle."],
  [/^\$(\\sin .+?) = k\$ бол дараах илэрхийллүүдийн аль нь мөн \$k\$ байх вэ\?$/, "$$$1$ утгыг хурц өнцгийн косинусаар бичээрэй."],
  [/Аль илэрхийлэл (.+) өнцгийг өгөх вэ\?$/, "$1 өнцгийг илэрхийллээр бичээрэй."],
  [/^Which function is the inverse of (.+), as confirmed by checking that both compositions give (.+)\?$/, "Find the inverse of $1. Check that both compositions give $2."],
  [/ функцийн урвуу функц аль нь вэ\?/, " функцийн урвуу функцийг олоорой."],
  [/^Which row of an augmented matrix represents the equation (.+)\?$/, "Write the equation $1 as a row of an augmented matrix."],
  [/ тэгшитгэлийг өргөтгөсөн матрицын аль мөр илэрхийлэх вэ\?$/, " тэгшитгэлийг өргөтгөсөн матрицын мөр болгож бичээрэй."],
];

function reword(formId: string, statement: string): string {
  for (const [from, to] of [...(REWORD[formId] ?? []), ...WRITE_IT]) if (from.test(statement)) return statement.replace(from, to);
  return statement;
}

const INSTRUCTIONS: Record<string, string> = {
  "Choose only the first move, the common denominator or the equation. Do not solve.": "Write only the first move, the common denominator or the equation. Do not solve.",
  "Зөвхөн эхний алхам, ерөнхий хуваарь эсвэл тэгшитгэлийг сонго. Бодох шаардлагагүй.": "Зөвхөн эхний алхам, ерөнхий хуваарь эсвэл тэгшитгэлийг бичнэ. Бодох шаардлагагүй.",
};

export function isPracticeForm(formId: string): boolean {
  return !TEST_ONLY_FORMS.has(formId);
}

const CACHE = new WeakMap<BankTopic, BankTopic>();

/**
 * A topic as practice shows it. Apply it to the English topic and to its
 * Mongolian mirror alike: localizeTopic then keeps exactly the problems the
 * English side kept.
 */
export function practiceTopic<T extends BankTopic | null>(topic: T): T {
  if (!topic) return topic;
  const hit = CACHE.get(topic);
  if (hit) return hit as T;
  const out: BankTopic = {
    ...topic,
    forms: topic.forms.flatMap((f) => {
      if (!isPracticeForm(f.id)) return [];
      const variants = f.variants
        .filter((v) => !TEST_ONLY_STATEMENT.some((r) => r.test(v.statement)))
        .map((v) => {
          const statement = reword(f.id, v.statement);
          return statement === v.statement ? v : { ...v, statement };
        });
      const instruction = f.instruction && INSTRUCTIONS[f.instruction];
      return variants.length ? [{ ...f, variants, ...(instruction && { instruction }) }] : [];
    }),
  };
  CACHE.set(topic, out);
  return out as T;
}
