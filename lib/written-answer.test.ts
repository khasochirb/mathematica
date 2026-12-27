import { describe, expect, it } from "vitest";
import { getBankMirrorMn, getBankTopics, getIbBankTopic, getSatBankTopic } from "./bank-data";
import { checkWritten, matchWritten, plainMath } from "./written-answer";
import { practiceTopic } from "./bank-practice";

const k = (typed: string, right: string, wrong: string[] = []) => {
  const r = checkWritten(typed, { options: [right, ...wrong], correctIndex: 0 });
  return r.kind === "compare" && r.sameValue ? "same value" : r.kind;
};

describe("a right answer, however it is typed", () => {
  it.each([
    ["(x+2)(x+1)", "$(x + 1)(x + 2)$"],
    ["x^2-9x+20", "$x^2 - 9x + 20$"],
    ["20 + x² − 9x", "$x^2 - 9x + 20$"],
    ["2√2", "$2\\sqrt{2}$"],
    ["2sqrt(2)", "$2\\sqrt{2}$"],
    ["h=asqrt(3)", "$h = a\\sqrt{3}$"],
    ["msinα/sinβ", "$\\dfrac{m \\sin\\alpha}{\\sin\\beta}$"],
    ["k/cosα + ktgα", "$\\dfrac{k}{\\cos\\alpha} + k \\tan\\alpha$"],
    ["sin beta cos gamma", "$\\sin\\beta\\cos\\gamma$"],
    ["2cos x/30", "$2\\cos\\dfrac{x}{30}$"],
    ["cos x/2", "$\\dfrac{\\cos x}{2}$"],
    ["sin 3x/4 + 1", "$\\sin\\dfrac{3x}{4} + 1$"],
    ["y=-2sinpix/2+1", "$y = -2\\sin\\dfrac{\\pi x}{2} + 1$"],
    ["2pi/5", "$\\dfrac{2\\pi}{5}$ m/s"],
    ["2pi/5 м/с", "$\\dfrac{2\\pi}{5}$ м/с"],
    ["3/2 м/с", "$\\frac{3}{2}$ м/с"],
    ["100pi", "$100\\pi$ см²"],
    ["100π", "$100\\pi$ см²"],
    ["100pi см²", "$100\\pi$ см²"],
    ["100pi см2", "$100\\pi$ см²"],
    ["100pi cm^2", "$100\\pi$ см²"],
    ["12sqrt(3) м^3", "$12\\sqrt{3}$ м³"],
    ["5pi/3 дм", "$\\dfrac{5\\pi}{3}$ дм"],
    ["R tg φ", "$R\\tan\\varphi$"],
    ["6π", "$6\\pi$"],
    ["6pi", "$6\\pi$"],
    ["12π cm²", "$12\\pi$"],
    ["35", "$35^\\circ$"],
    ["35°", "$35^\\circ$"],
    ["pi/6", "$\\dfrac{\\pi}{6}$"],
    ["x=-2 or x=-1", "$x = -2$ or $x = -1$"],
    ["-1, -2", "$x = -2$ or $x = -1$"],
    ["-1,-2", "$x = -2$ or $x = -1$"],
    ["-1 ба -2", "$x = -2$ эсвэл $x = -1$"],
    ["±4", "$x = \\pm 4$"],
    ["1 2 3 6", "$1,\\ 2,\\ 3,\\ 6$"],
    ["0.35", "$0.35$ кг"],
    ["0.35 кг", "$0.35$ кг"],
    ["13.9", "$13.9$ м²"],
    ["12", "$12$ сурагч"],
    ["4 or -4", "$x = \\pm 4$"],
    ["x>3", "$x > 3$"],
    ["3 < x", "$x > 3$"],
    ["-5<x<-3", "$-5 < x < -3$"],
    ["0<=x<=2", "$0 \\le x \\le 2$"],
    ["(-3,1)", "$(-3,\\ 1)$"],
    ["-3, 1", "$(-3,\\ 1)$"],
    ["(-3; 1)", "$(-3,\\ 1)$"],
    ["(1/2; √3/2)", "$(\\frac{1}{2}; \\frac{\\sqrt{3}}{2})$"],
    ["[-8, -5)", "$[-8,\\ -5)$"],
    ["y=2x-5", "$y = 2x - 5$"],
    ["2x - 5", "$y = 2x - 5$"],
    ["(x-2)^2+(y-3)^2=9", "$(x - 2)^2 + (y - 3)^2 = 9$"],
    ["-6-i", "$-6 - i$"],
    ["2^5", "$2^{5}$"],
    ["x^3 + c", "$x^3 + C$"],
    ["3x(2x+3)", "$3x(2x + 3)$"],
    ["x=60+180k", "$x = 60^\\circ + k \\cdot 180^\\circ$"],
    ["99000 ₮", "$99\\,000$"],
    ["99 000 төгрөг", "$99\\,000$"],
    ["step 4", "$4$"],
    ["x=50, y=35", "$(50,\\ 35)$"],
    ["x = 50 ба y = 35", "$(50,\\ 35)$"],
    ["∠ACD", "$ACD$"],
    ["4-р алхам", "$4$"],
    ["2", "Step 2"],
    ["2", "2-р алхам"],
    ["yes", "Yes — every $y \\div x$ is the same"],
    ["Тийм", "Тийм, учир нь"],
    ["no solution", "No solution"],
    ["a circle", "circle"],
    ["infinitely many", "infinitely many — every $x$ works"],
    ["x+2, x≠2", "$x + 2$, with $x \\neq 2$"],
    ["3", "$x = 3$ only"],
    ["log_2(8)=3", "$\\log_{2} 8 = 3$"],
    ["2:3", "$2 : 3$"],
    ["2 1/3", "$2\\frac{1}{3}$"],
    ["y=4|x+3|-5", "$y = 4|x + 3| - 5$"],
    ["10-15", "$10$ to $15$"],
    ["2x4", "$2 \\times 4$"],
    ["2^2*3", "$2^{2} \\times 3$"],
    ["(b)/(2a)", "$\\dfrac{b}{2a}$"],
    [" > ", "$>$"],
    ["=", "$=$"],
    ["8, 0", "$0$, $8$"],
    ["8, 0", "$0,\\ 8$"],
    ["0,8", "$0$, $8$"],
    ["0,8", "$0.8$"],
    ["50 sinθ cosθ", "$50\\sin \\theta \\cos \\theta$"],
    ["50 cos(θ) sin(θ)", "$50\\sin \\theta \\cos \\theta$"],
    ["2sin(theta)", "$2\\sin\\theta$"],
    ["tan α", "$\\tan \\alpha$"],
    ["∛10", "$\\sqrt[3]{10}$"],
    ["2⁴√5", "$2\\sqrt[4]{5}$"],
    ["4⁵√3", "$4\\sqrt[5]{3}$"],
    ["2^4√5", "$2^4\\sqrt{5}$"],
    ["log2(8)", "$\\log_2 8$"],
    ["log2 8", "$\\log_2 8$"],
    ["log₂8", "$\\log_{2} 8$"],
    ["log5(1/25)", "$\\log_5 \\frac{1}{25}$"],
    ["3 + 3log2 x - 1/2 log2 y", "$3 + 3\\log_2 x - \\frac{1}{2}\\log_2 y$"],
    ["log_1.5 2", "$\\log_{1.5} 2$"],
    ["log_(3/2) 2", "$\\log_{\\frac{3}{2}} 2$"],
    ["log_5 1/25", "$\\log_5 \\frac{1}{25}$"],
    ["log_12(5)", "$\\log_{12} 5$"],
    ["0.5<k<1", "$\\frac{1}{2} < k < 1$"],
    ["2<x<=6.5", "$2 < x \\le \\frac{13}{2}$"],
    ["infinitely many", "infinitely many solutions"],
    ["төгсгөлгүй олон шийдтэй", "төгсгөлгүй олон"],
    ["бүх бодит тоо", "дурын тоо"],
    ["all real numbers", "any number"],
    ["15 = 4a + 3", "$4a + 3 = 15$"],
    ["0, 1, 3", "$\\{0,\\ 1,\\ 3\\}$"],
    ["3; 1; 0", "$\\{0,\\ 1,\\ 3\\}$"],
    ["Always true", "always"],
    ["2cos π/9", "$2\\cos\\frac{\\pi}{9}$"],
    ["4cis(π/3)", "$4e^{\\frac{i\\pi}{3}}$"],
    ["4 cis π/3", "$4\\,\\mathrm{cis}\\frac{\\pi}{3}$"],
    ["4e^(iπ/3)", "$4\\,\\mathrm{cis}\\frac{\\pi}{3}$"],
    ["(-5,-7)", "$p = -5$, $q = -7$"],
    ["-5, -7", "$p = -5$, $q = -7$"],
    ["q = -7, p = -5", "$p = -5$, $q = -7$"],
    ["(-3,-8)", "$-3$, $-8$"],
    ["cbrt(10)", "$\\sqrt[3]{10}$"],
    ["5.07x10^-5", "$5.07 \\times 10^{-5}$"],
    ["[-3, 5]", "$-3 \\le f(x) \\le 5$"],
    ["-3 <= y <= 5", "$-3 \\le f(x) \\le 5$"],
    ["[2, ∞)", "$x \\ge 2$"],
    ["-3 < x ≤ 5", "$(-3,\\ 5]$"],
    ["(-∞, 1) ∪ (5, ∞)", "$x < 1$ or $x > 5$"],
    ["9/cos28", "$\\frac{9}{\\cos 28^\\circ}$"],
    ["x = 9/cos(28°)", "$x = \\frac{9}{\\cos 28^{\\circ}}$"],
  ])("%s for %s", (typed, right) => expect(k(typed, right)).toBe("correct"));
});

describe("a wrong answer", () => {
  it.each([
    ["(x-2)(x-1)", "$(x + 1)(x + 2)$"],
    ["2√3", "$2\\sqrt{2}$"],
    ["x<3", "$x > 3$"],
    ["x≥3", "$x > 3$"],
    ["2 or 1", "$x = -2$ or $x = -1$"],
    ["-2", "$x = -2$ or $x = -1$"],
    ["(1,-3)", "$(-3,\\ 1)$"],
    ["7π", "$6\\pi$"],
    ["3⁴√5", "$2\\sqrt[4]{5}$"],
    ["log3(8)", "$\\log_2 8$"],
    ["0.5<k<2", "$\\frac{1}{2} < k < 1$"],
    ["0, 1, 4", "$\\{0,\\ 1,\\ 3\\}$"],
    ["4cis(π/6)", "$4e^{\\frac{i\\pi}{3}}$"],
    ["-7, -5", "$p = -5$, $q = -7$"],
    ["5.07*10^-3", "$5.07 \\times 10^{-5}$"],
    ["(-3, 5)", "$-3 \\le f(x) \\le 5$"],
    ["[-3, 6]", "$-3 \\le f(x) \\le 5$"],
    ["(-∞, 2]", "$x \\ge 2$"],
    ["0.8", "$0$, $8$"],
    ["2 cos θ", "$2\\sin \\theta$"],
    ["<", "$>$"],
    ["1", "Step 2"],
    ["no", "Yes — every $y \\div x$ is the same"],
    ["y = 2x + 5", "$y = 2x - 5$"],
    ["(-8, -5)", "$[-8,\\ -5)$"],
  ])("%s for %s", (typed, right) => expect(k(typed, right)).toBe("incorrect"));
  it("is an unfinished form listed as a mistake: lowest terms were asked for", () => {
    expect(k("45/100", "$\\frac{9}{20}$", ["$\\frac{45}{100}$"])).toBe("incorrect");
    expect(k("9/20", "$\\frac{9}{20}$", ["$\\frac{45}{100}$"])).toBe("correct");
    expect(k("35", "$0.35$ кг", ["$35$ кг"])).toBe("incorrect");
    expect(k("350", "$0.35$ кг", ["$35$ кг"])).toBe("compare"); // grams, perhaps: the student looks
  });
  it("is recognised in words when it is a known mistake", () => {
    expect(k("composite", "Prime", ["Composite", "Neither"])).toBe("incorrect");
  });
});

describe("the same value in another form is handed to the student", () => {
  it.each([
    ["√8", "$2\\sqrt{2}$"],
    ["x^2+3x+2", "$(x + 1)(x + 2)$"],
    ["32", "$2^{5}$"],
    ["7/3", "$2\\frac{1}{3}$"],
    ["18.85", "$6\\pi$"],
  ])("%s for %s", (typed, right) => expect(k(typed, right)).toBe("same value"));
  it("and so is anything it cannot read", () => {
    expect(k("the slope is the same", "The lines are parallel")).toBe("compare");
    expect(k("x + 2", "$x + 2$, with $x \\neq 2$")).toBe("compare"); // the restriction was asked for
    expect(k("abc def", "$2\\sqrt{2}$")).toBe("compare");
  });
});

// The whole corpus, both languages: an answer typed as authored is right, and
// no authored wrong option is ever accepted.
describe("absolute values and units", () => {
  it("reads a number in front of an absolute value", () => {
    expect(k("y=-2|x-1|+5", "$y = -2|x - 1| + 5$")).toBe("correct");
    expect(k("1/2|x+2|-1", "$y = \\frac{1}{2}|x + 2| - 1$")).toBe("correct");
    expect(k("-2|x+1|+5", "$y = -2|x - 1| + 5$")).toBe("incorrect");
  });
  it("does not take one unit for another", () => {
    expect(k("6 cm²", "$6$ cm", ["$6$ cm²"])).toBe("incorrect");
    expect(k("6 см", "$6$ cm", ["$6$ cm²"])).toBe("correct");
    expect(k("6", "$6$ cm", ["$6$ cm²"])).toBe("correct");
    expect(k("13.9 м^2", "$13.9$ м²")).toBe("correct");
  });
});

describe("an unnamed function is not a number", () => {
  it("tells a reflection in one axis from the other", () => {
    expect(k("g(x) = -f(x)", "$g(x) = f(-x)$")).toBe("incorrect");
    expect(k("f(-x)", "$g(x) = -f(x)$")).toBe("incorrect");
    expect(k("f(x+2)-3", "$g(x) = f(x - 2) - 3$")).toBe("incorrect");
  });
  it("still takes the right one however it is typed", () => {
    expect(k("f(-x)", "$g(x) = f(-x)$")).toBe("correct");
    // The order of two inverse functions counts, and a number does not slip out of the bracket.
    expect(k("g^-1(f^-1(x))", "$f^{-1}(g^{-1}(x))$")).toBe("incorrect");
    expect(k("f^-1(g^-1(x))", "$f^{-1}(g^{-1}(x))$")).toBe("correct");
    expect(k("1/5 f^-1(x)", "$f^{-1}(\\frac{x}{5})$")).toBe("incorrect");
    expect(k("-3 + 2f(x-2)", "$g(x) = 2f(x - 2) - 3$")).toBe("correct");
    expect(k("f(g(x))", "$f(g(x))$")).toBe("correct");
    expect(k("x(x+1)", "$x(x + 1)$")).toBe("correct");
  });
});

describe("infinity", () => {
  const v = (right: string) => ({ options: [right, "$0$"], correctIndex: 0 });
  const k = (typed: string, right: string) => checkWritten(typed, v(right)).kind;
  it("reads the usual ways to type it, with its sign", () => {
    for (const t of ["∞", "+∞", "inf", "infinity", "хязгааргүй"]) expect(k(t, "$\\infty$"), t).toBe("correct");
    for (const t of ["-∞", "−∞", "- inf", "-infinity", "хасах хязгааргүй"]) expect(k(t, "$-\\infty$"), t).toBe("correct");
    expect(k("∞", "$-\\infty$")).toBe("incorrect");
    expect(k("-∞", "$\\infty$")).toBe("incorrect");
  });
  it("is not a number", () => {
    expect(k("5", "$\\infty$")).toBe("incorrect");
    expect(k("∞", "$5$")).toBe("incorrect");
    expect(k("∞", "хязгаар оршихгүй")).not.toBe("correct");
  });
});

describe("tangent as Mongolian schools write it", () => {
  const k = (typed: string, right: string) => checkWritten(typed, { options: [right, "$7$"], correctIndex: 0 }).kind;
  it("takes tg and tan as one function", () => {
    for (const t of ["tg x", "tgx", "tan x", "tanx", "tg(x)"]) expect(k(t, "$\\text{tg} x$"), t).toBe("correct");
    for (const t of ["tg^2 x", "tan^2 x", "(tg x)^2"]) expect(k(t, "$\\tan^2 x$"), t).toBe("correct");
    expect(k("ctg x", "$\\cot x$")).toBe("correct");
    expect(k("ctg x", "$\\text{tg} x$")).toBe("incorrect");
    expect(k("tg x", "$\\sin x$")).toBe("incorrect");
  });
  it("separates a letter from the function after it", () => {
    for (const t of ["2sin xcos x", "2sinxcosx", "2 sin x cos x"]) expect(k(t, "$2\\sin x\\cos x$"), t).toBe("correct");
    expect(k("arcsin x", "$\\arcsin x$")).toBe("correct");
  });
});

describe("a derivative with its name in front", () => {
  const k = (typed: string, right: string) => checkWritten(typed, { options: [right, "$7$"], correctIndex: 0 }).kind;
  it("needs only the right side, and takes any prime sign", () => {
    for (const t of ["f'(x) = 4x - 1", "f’(x)=4x-1", "f′(x) = -1 + 4x", "4x - 1"]) expect(k(t, "$f'(x) = 4x - 1$"), t).toBe("correct");
    expect(k("f'(x) = 4x + 1", "$f'(x) = 4x - 1$")).toBe("incorrect");
    expect(k("f''(x) = 6x", "$f''(x) = 6x$")).toBe("correct");
    expect(k("dy/dx = 2x", "$y' = 2x$")).toBe("correct");
  });
});

describe("every practice problem", () => {
  const topics = [...getBankTopics(), getSatBankTopic(), getIbBankTopic("sl"), getIbBankTopic("hl")];
  const all = topics.flatMap((t) => {
    const mn = getBankMirrorMn(t.slug);
    return [{ name: `${t.slug} en`, t }, ...(mn ? [{ name: `${t.slug} mn`, t: mn }] : [])];
  });
  // 38,000 problems in all, on cores the rest of the suite is using too.
  it.each(all)("$name: accepts its own answer and none of its distractors", { timeout: 60000 }, ({ t: topic }) => {
    const t = practiceTopic(topic);
    const bad: string[] = [];
      for (const f of t.forms)
        for (const v of f.variants) {
          if (v.answerFormat === "self") continue;
          const right = v.options[v.correctIndex];
          if (checkWritten(plainMath(right), v).kind !== "correct" && !/pmatrix|\\;/.test(right) && right.length < 50) bad.push(`${v.id} own: ${right} => ${plainMath(right)}`);
          v.options.forEach((o, i) => {
            if (i !== v.correctIndex && checkWritten(plainMath(o), v).kind === "correct") bad.push(`${v.id} accepts ${o} for ${right}`);
          });
        }
    expect(bad.length, bad.filter((_, i) => i % Math.ceil(bad.length / 40) === 0).join("\n")).toBe(0);
  });
});

describe("names in a figure", () => {
  it.each([
    ["∠CBA", "$\\angle ABC$"],
    ["abc", "$\\angle ABC$"],
    ["В", "$\\angle B$"], // typed with a Cyrillic letter
    ["DC = BA", "$AB = CD$"],
    ["∠D=∠A", "$\\angle A = \\angle D$"],
    ["angle D = angle A", "$\\angle A = \\angle D$"],
    ["a=d", "$\\angle A = \\angle D$"],
    ["CD || AB", "$AB \\parallel CD$"],
    ["△BCA ≅ △EFD", "$\\triangle ABC \\cong \\triangle DEF$"],
    ["∠COD+∠BOC", "$\\angle BOC + \\angle COD$"],
    ["∠3 + ∠2", "$\\angle 2 + \\angle 3$"],
    ["AC = BC + AB", "$AB + BC = AC$"],
    ["S => P", "$S \\Rightarrow P$"],
    ["s->p", "$S \\Rightarrow P$"],
    ["x^2<=25 => x<=5", "$x^2 \\le 25 \\Rightarrow x \\le 5$"],
    ["x² ≤ 25 ⇒ x ≤ 5", "$x^2 \\le 25 \\Rightarrow x \\le 5$"],
    ["∠3 ба ∠1", "$\\angle 1$, $\\angle 3$"],
    ["1, 3", "$\\angle 1$, $\\angle 3$"],
    ["1,104", "$1.104$"],
    ["1,104", "$1104$"],
    ["1,104 м", "$1.104$ м"],
    ["2,125", "$2,\\ 125$"],
  ])("%s is %s", (typed, right) => expect(k(typed, right)).toBe("correct"));

  it("marks a recorded mistake wrong and asks the pupil to compare another name", () => {
    expect(k("∠ACB", "$\\angle ABC$", ["$\\angle BCA$"])).toBe("incorrect");
    expect(k("12,500", "$1250$", ["$125$"])).toBe("incorrect");
    expect(k("P => S", "$S \\Rightarrow P$", ["$P \\Rightarrow S$"])).toBe("incorrect");
    expect(k("x^2<25 => x<5", "$x^2 \\le 25 \\Rightarrow x \\le 5$")).toBe("incorrect");
    expect(k("∠DBE", "$\\angle ABC$", ["$\\angle BCA$"])).toBe("compare");
    expect(k("70%", "$70$", ["$30$"])).toBe("compare");
    expect(k("70%", "$70$", ["$70\\%$"])).toBe("incorrect");
    expect(k("0.7%", "$0.7$", ["$0.3$"])).toBe("incorrect");
    expect(k("30%", "$70$", ["$30$"])).toBe("incorrect");
    expect(k("△ABC ≅ △EDF", "$\\triangle ABC \\cong \\triangle DEF$")).toBe("compare");
  });
});

describe("matrices", () => {
  const v = { options: ["$\\begin{pmatrix} \\frac{3}{2} & -1 \\\\ 0 & 4 \\end{pmatrix}$", "$\\begin{pmatrix} 4 & 1 \\\\ 0 & \\frac{3}{2} \\end{pmatrix}$"], correctIndex: 0 };
  it("compares entry by entry", () => {
    for (const ok of ["[3/2, -1; 0, 4]", "[1.5, −1; 0, 4]", "[6/4, -1; 0, 8/2]"]) expect(checkWritten(ok, v).kind, ok).toBe("correct");
    for (const no of ["[3/2, 1; 0, 4]", "[3/2, 0; -1, 4]", "[3/2, -1]", "[3/2, -1, 0; 0, 4, 0]"]) expect(checkWritten(no, v).kind, no).toBe("incorrect");
  });
  it("knows the authored mistake that was made", () => {
    expect(matchWritten("[4, 1; 0, 3/2]", v.options)).toBe(1);
    expect(matchWritten("[9, 9; 9, 9]", v.options)).toBeNull();
  });
  it("reads roots and columns", () => {
    const r = { options: ["$\\begin{pmatrix} \\frac{\\sqrt{3}}{2} \\\\ -\\frac{1}{2} \\end{pmatrix}$"], correctIndex: 0 };
    expect(checkWritten("[√3/2; -1/2]", r).kind).toBe("correct");
    expect(checkWritten("[1/2; -√3/2]", r).kind).toBe("incorrect");
  });
});

describe("vectors by name, and units run into the number", () => {
  const one = (k: string, t: string) => checkWritten(t, { options: [k, "$99$"], correctIndex: 0 }).kind;
  it("a vector has a direction", () => {
    for (const t of ["BC", "bc", "→BC", "ВС", "вектор BC"]) expect(one("$\\overrightarrow{BC}$", t), t).toBe("correct");
    expect(one("$\\overrightarrow{BC}$", "CB")).toBe("incorrect");
    expect(one("$\\overrightarrow{BC}$", "AD")).toBe("compare");
  });
  it("2кг is 2 кг", () => {
    expect(one("$2$ кг", "2кг")).toBe("correct");
    expect(one("$8$ минут", "8минут")).toBe("correct");
    expect(one("$2$ кг", "3кг")).toBe("incorrect");
  });
});

describe("a fraction typed on one line without brackets", () => {
  it("is compared, not marked wrong", () => {
    expect(k("C²/4π", "$\\dfrac{C^2}{4\\pi}$")).toBe("compare");
    expect(k("C^2/4pi", "$\\dfrac{C^2}{4\\pi}$")).toBe("compare");
    expect(k("1/2x", "$\\dfrac{1}{2x}$")).toBe("compare");
  });
  it("still marks a real mistake wrong", () => {
    expect(k("C²/2π", "$\\dfrac{C^2}{4\\pi}$")).toBe("incorrect");
    expect(k("C²/(4π)", "$\\dfrac{C^2}{4\\pi}$")).toBe("correct");
    expect(k("1/2x", "$\\dfrac{x}{2}$")).toBe("correct");
  });
});

describe("a sign alone", () => {
  it("reads ≤ and ≥ however they are typed", () => {
    expect(k("<=", "$\\le$")).toBe("correct");
    expect(k("≥", "$\\ge$")).toBe("correct");
    expect(k("<", "$\\le$")).toBe("incorrect");
    expect(k("≥", "$\\le$")).toBe("incorrect");
  });
});
