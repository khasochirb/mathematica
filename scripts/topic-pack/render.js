// Draws a topic pack's PDFs from topic-packs/<code>/source.json.
//   node scripts/topic-pack/render.js G8-ALG-04 [DocType ...]
// One fixed template per document type. A4, 18 mm margins (20 mm at the foot
// for the QR code), Liberation Serif/Sans (the Tinos/Arimo designs), KaTeX
// maths, vector figures, readable in black and white.
const fs = require("fs");
const path = require("path");
const { pathToFileURL } = require("url");
const katex = require("katex");
const QRCode = require("qrcode");
const { chromium } = require("playwright");
const { draw } = require("./figures.js");

const ROOT = path.join(__dirname, "..", "..");
const [code, ...only] = process.argv.slice(2);
const DIR = path.join(ROOT, "topic-packs", code);
const S = JSON.parse(fs.readFileSync(path.join(DIR, "source.json"), "utf8"));
const LETTERS = "ABCD", SUB = "абвг";

// ---------- text ----------
const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
// full-size fractions everywhere: inline ones print too small to read
const tex = (t, displayMode) => katex.renderToString(t.replace(/\\frac/g, "\\dfrac"), { displayMode, throwOnError: true, strict: "ignore" });
function rich(s) {
  return String(s)
    .split(/(\$\$[^$]+\$\$|\$[^$]+\$₮?(?:-[а-яөүё]+)?[.,:;?!)»]*)/)
    .map((p) => {
      if (p.startsWith("$$")) return tex(p.slice(2, -2), true);
      const m = p.match(/^\$([^$]+)\$(.*)$/s);
      // the case ending and the full stop stay on the same line as the number
      if (m) return m[2] ? `<span class="nb">${tex(m[1], false)}${esc(m[2])}</span>` : tex(m[1], false);
      return esc(p);
    })
    .join("")
    .replace(/\*\*(.+?)\*\*/g, "<b>$1</b>")
    .replace(/\n/g, "<br>");
}
const star = (on) => `<svg class="star" viewBox="0 0 20 20"><path d="M10 1.6l2.6 5.5 6 .8-4.4 4.2 1.1 6L10 15.2 4.7 18.1l1.1-6L1.4 7.9l6-.8z" fill="${on ? "#000" : "#fff"}" stroke="#000" stroke-width="1.2"/></svg>`;
const stars = (n) => `<span class="stars" title="${n}">${[1, 2, 3].map((k) => star(k <= n)).join("")}</span>`;
const skillNo = (s) => s.split(".").pop();

// ---------- shared blocks ----------
async function qr(url, cls = "qr") {
  return `<div class="${cls}">${await QRCode.toString(url, { type: "svg", margin: 0, errorCorrectionLevel: "M" })}</div>`;
}
const banner = (kind, sub, meta = []) => `
<div class="banner"><div class="code">${S.code}</div><div><h1>${S.title}</h1><p class="kind">${kind}</p></div></div>
<p class="lead">${rich(sub)}</p>${meta.length ? `<p class="meta">${meta.map((m) => `<span>${rich(m)}</span>`).join("")}</p>` : ""}`;

async function before(b) {
  const route = await Promise.all(b.route.map(async ([q, c]) => {
    const p = S.prerequisites[c];
    return `<div class="route">${await qr(p.url, "qr-s")}<div><b>${q}-р асуулт</b><br>${c}<br>${p.grade}, ${p.title}<br><span class="url">${p.url.replace(/^https:\/\/www\./, "")}</span></div></div>`;
  }));
  return `<section class="before keep"><h2>Эхлэхийн өмнө</h2>
<p>Эдгээр таван асуултад өмнөх сэдвүүдийн мэдлэгээр хариулна. Хариуг доор нь урвуугаар бичсэн.</p>
<ol class="q5">${b.qs.map((q) => `<li>${rich(q)}</li>`).join("")}</ol>
<p><b>4 асуултаас цөөнд зөв хариулсан уу?</b> Алдсан асуултынхаа сэдвийг эхлээд давтаарай:</p>` +
    `<div class="routes">${route.join("")}</div>
<p class="upside">Хариу: ${b.ans.map((a, i) => `<b>${i + 1})</b> ${rich(a)}`).join(" &nbsp; ")}</p></section>`;
}
const partHead = (p, letter = p.part) =>
  `<div class="part"><h2>${p.challenge ? "Сорил" : `${letter} хэсэг. ${rich(p.title)}`}</h2>${p.stars ? stars(p.stars) : ""}</div>${p.intro ? `<p class="intro">${rich(p.intro)}</p>` : ""}`;
// the heading, its instruction and the first problem never come apart
const glue = (head, blocks) => `<div class="keep">${head}${blocks[0] || ""}</div>${blocks.slice(1).join("")}`;

function options(opts) {
  const len = Math.max(...opts.map((o) => o.replace(/\\(text|frac|quad|cdot)/g, "").replace(/[${}\\]/g, "").length));
  const cols = len <= 15 ? 4 : len <= 38 ? 2 : 1;
  return `<div class="opts c${cols}">${opts.map((o, i) => `<div><b>${LETTERS[i]})</b> <span>${rich(o)}</span></div>`).join("")}</div>`;
}
const subparts = (ps) => (ps ? `<div class="subs">${ps.map((p, i) => `<div><b>${SUB[i]})</b> ${rich(p)}</div>`).join("")}</div>` : "");
const figure = (f) => (f ? `<div class="figwrap">${draw(f)}</div>` : "");
const body = (it) => `<div class="stmt">${rich(it.text)}</div>${it.given ? `<div class="given">${rich(it.given)}</div>` : ""}`;

function problem(it, { space = true, points = false, level = false } = {}) {
  const pts = points ? `<span class="pts">${it.points} оноо</span>` : level ? `<span class="pts">${stars(it.level)}</span>` : "";
  return `<section class="prob keep"><span class="n">${it.n}</span><div class="pb">${pts}${body(it)}${figure(it.fig)}${subparts(it.parts)}${it.options ? options(it.options) : ""}
${space ? `<div class="space" style="height:${it.options ? 14 : it.space}mm"></div>${it.options ? "" : `<div class="ans">Хариу: <i></i></div>`}` : ""}</div></section>`;
}
// short problems sit two to a row; a lone one takes the full width
function problems(items, o) {
  const out = [];
  for (let i = 0; i < items.length; i++) {
    if (items[i].half && items[i + 1]?.half) {
      out.push(`<div class="two keep">${problem(items[i], o)}${problem(items[i + 1], o)}</div>`);
      i++;
    } else out.push(problem(items[i], o));
  }
  return out;
}
function solution(it, extra = "") {
  const wrong = it.wrongOptions
    ? `<p><b class="tag">Буруу хариултууд.</b></p><ul class="wrong">${it.wrongOptions.map((w, i) => (w ? `<li><b>${LETTERS[i]})</b> ${rich(w)}</li>` : "")).join("")}</ul>`
    : it.mistake ? `<p><b class="tag">Түгээмэл алдаа.</b> ${rich(it.mistake)}</p>` : "";
  return `<section class="sol"><div class="keep"><span class="n">${it.n}</span><div class="pb"><div class="restate">${body(it)}${figure(it.solFig || it.fig)}${subparts(it.parts)}${it.options ? options(it.options) : ""}</div></div></div>
<div class="pb"><ol class="steps${it.steps.some((s) => /^[а-г]\)/.test(s)) ? " plain" : ""}">${it.steps.map((s) => `<li>${rich(s)}</li>`).join("")}</ol>
${it.check ? `<p><b class="tag">Шалгалт.</b> ${rich(it.check)}</p>` : ""}${it.why ? `<p><b class="tag">Яагаад?</b> ${rich(it.why)}</p>` : ""}${wrong}${extra}
<p class="final"><b>Хариу:</b> ${rich(it.answer)}</p></div></section>`;
}

// ---------- documents ----------
const DOCS = {
  async TopicSheet() {
    const t = S.sheet;
    const idea = (d, i) => `<section class="idea keep"><h3>${i + 1}. ${rich(d.title)}</h3><div class="${d.fig ? "withfig" : ""}"><div>
${(d.body || []).map((p) => `<p>${rich(p)}</p>`).join("")}${d.list ? `<ol class="steps">${d.list.map((x) => `<li>${rich(x)}</li>`).join("")}</ol>` : ""}
${d.table ? table(d.table.head, d.table.rows) : ""}</div>${d.fig ? `<div class="figwrap">${draw(d.fig)}<p class="cap">${rich(d.fig.alt)}</p></div>` : ""}</div>
<p class="why"><b>Яагаад?</b> ${rich(d.why)}</p></section>`;
    const ex = (e, i) => `<section class="ex keep"><h4>Жишээ ${i + 1}. ${rich(e.title)} ${stars(e.level)}</h4><div class="stmt">${rich(e.text)}</div>
<ol class="steps">${e.steps.map((s) => `<li>${rich(s)}</li>`).join("")}</ol><p class="final"><b>Хариу:</b> ${rich(e.answer)}</p></section>`;
    return { kind: "Сэдвийн хуудас", url: S.urls.topic, html:
      banner("Сэдвийн хуудас", "Энэ хуудсаар сэдвийн гол санааг уншиж, жишээнүүдийг дагаж бодоорой. Дараа нь дасгалын багц руу орно.") +
      `<div class="learn"><b>Энэ сэдвээр та дараах зүйлсийг сурна:</b><ul>${t.learn.map((l) => `<li>${rich(l)}</li>`).join("")}</ul></div>` +
      (await before(S.beforeSheet)) + glue("<h2 class='sec'>Гол санаа</h2>", t.ideas.map(idea)) +
      glue("<h2 class='sec'>Бодсон жишээ</h2><p class='intro'>Жишээ бүрийн бодолтыг цаасаар халхлаад эхлээд өөрөө бодож үзээрэй. Тэгшитгэлүүд хялбараас хүнд рүү эрэмбэлэгдсэн.</p>", t.examples.map(ex)) +
      `<div class="keep mist"><h2 class="sec">Түгээмэл алдаа</h2>${table(["Алдаатай бичлэг", "Юу буруу вэ", "Зөв нь"], t.mistakes)}</div>
<div class="next keep"><b>Дараагийн алхам.</b> Жишээнүүдийг харахгүйгээр бодож чадаж байвал <b>дасгалын багц</b> (${S.code}, PracticeSet) руу орно. Аль нэг жишээ ойлгомжгүй бол түүний гол санааг дахин уншаарай.</div>` };
  },
  async PracticeSet() {
    return { kind: "Дасгалын багц", url: S.urls.bank, html:
      banner("Дасгалын багц", "Бодлогууд хялбараас хүнд рүү явна. Бодолтоо зай дээр нь бичиж, хариугаа шалгаад дараагийнх руу орно.",
        [`${S.practice.reduce((a, p) => a + p.items.length, 0)} бодлого`, "Тооны машин ашиглахгүй", "Бүрэн бодолт: PracticeSet_Solutions"]) +
      `<p class="legend">${stars(1)} нэг санаа &nbsp;&nbsp; ${stars(2)} хоёр, гурван алхам &nbsp;&nbsp; ${stars(3)} олон алхам</p>` +
      (await before(S.beforePractice)) + S.practice.map((p) => glue(partHead(p), problems(p.items))).join("") };
  },
  async PracticeSet_Solutions() {
    return { kind: "Дасгалын багцын бодолт", url: S.urls.bank, html:
      banner("Дасгалын багцын бодолт", "Бодлогоо өөрөө бодсоны дараа нээгээрэй. Хариу зөв ч бодолтоо энд байгаатай харьцуулаарай.") + keyTable(S.practice) +
      S.practice.map((p) => glue(partHead({ ...p, intro: null }), p.items.map((i) => solution(i)))).join("") };
  },
  async Quiz() {
    const q = S.quiz;
    return { kind: "Сэдвийн шалгалт", url: S.urls.topic, html:
      banner("Сэдвийн шалгалт", "Дэвтэр, жишээ харахгүйгээр нэг суултаар бодоорой. Дууссаны дараа хариуг Quiz_Solutions файлаас шалгана.",
        [`Хугацаа: ${q.minutes} минут`, `Нийт: ${q.points} оноо`, "Тооны машин ашиглахгүй"]) +
      `<p class="nameline">Нэр: <i></i> Огноо: <i class="s"></i> Оноо: <i class="s"></i></p>` +
      q.parts.map((p) => glue(partHead(p), problems(p.items, { points: true }))).join("") +
      `<section class="newpage"><h2 class="sec">Дүнгээ тайлбарлах</h2><p class="intro">Хариугаа шалгаад, алдсан асуултуудаа тэмдэглээрэй. Доорх хүснэгт юуг давтахыг заана.</p>` +
      table(["Алдсан асуулт", "Чадвар", "Сэдвийн хуудас", "Дасгалын багц", "Бодлогын сан"],
        Object.entries(q.review).map(([k, r]) => [r.q.join(", "), `${S.code}.${k} ${S.skills[`${S.code}.${k}`]}`, `Жишээ ${r.example}`, r.practice.slice(0, 5).join(", "), `${r.bank} хэсэг`])) +
      `<h3>Нийт оноо</h3>` + table(["Оноо", "Дараа нь юу хийх вэ"], [
        ["17–20", "Сэдвээ сайн эзэмшжээ. Бодлогын сангийн H хэсэг, сорилыг бодоод дараагийн сэдэв рүү орно."],
        ["12–16", "Үндсэн арга зөв байна. Дээрх хүснэгтээс алдсан чадвараа олж давтаад, нэг өдрийн дараа шалгалтыг дахин өгнө."],
        ["0–11", "Сэдвийн хуудсыг эхнээс нь уншиж, жишээ бүрийг өөрөө бодно. Дараа нь дасгалын багцын A хэсгээс эхэлнэ."]]) +
      `</section>` };
  },
  async Quiz_Solutions() {
    const all = S.quiz.parts.flatMap((p) => p.items);
    return { kind: "Сэдвийн шалгалтын хариу, бодолт", url: S.urls.topic, html:
      banner("Сэдвийн шалгалтын хариу, бодолт", "Шалгалтаа бүрэн өгсний дараа нээгээрэй.") +
      `<h2 class="sec">Хариуны түлхүүр</h2><p class="intro">9–12-р асуултад: зөв тэгшитгэл эсвэл эхний алхам 1, бодолт 1, хариу 1 оноо.</p><div class="key-t">` + table(["№", "Хариу", "Оноо", "Чадвар"], all.map((i) => [i.n, i.answer, String(i.points), i.skill])) + `</div>` +
      S.quiz.parts.map((p) => glue(partHead({ ...p, intro: null }), p.items.map((i) => solution(i)))).join("") };
  },
  async ProblemBank() {
    const b = bank();
    return { kind: "Бодлогын сан", url: S.urls.bank, html:
      banner("Бодлогын сан", "Нэг чадвар бүрийг тусад нь, хялбараас хүнд рүү давтана. Бодолтоо дэвтэр дээрээ бичээрэй. Эдгээр бодлого сайт дээр мөн бий.",
        [`${b.reduce((a, p) => a + p.items.length, 0)} бодлого`, "Тооны машин ашиглахгүй", "Бүрэн бодолт: ProblemBank_Solutions"]) +
      table(["Хэсэг", "Агуулга", "Бодлого"], b.map((p) => [p.part, p.title, String(p.items.length)])) +
      b.map((p) => glue(partHead(p), p.items.map((i) => problem(i, { space: false, level: true })))).join("") };
  },
  async ProblemBank_Solutions() {
    const b = bank();
    return { kind: "Бодлогын сангийн бодолт", url: S.urls.bank, html:
      banner("Бодлогын сангийн бодолт", "Бодлогоо өөрөө бодсоны дараа нээгээрэй.") + keyTable(b) +
      b.map((p) => glue(partHead({ ...p, intro: null }), p.items.map((i) => solution(i)))).join("") };
  },
};
const table = (head, rows) => `<table><thead><tr>${head.map((h) => `<th>${rich(h)}</th>`).join("")}</tr></thead><tbody>${rows.map((r) => `<tr>${r.map((c) => `<td>${rich(c)}</td>`).join("")}</tr>`).join("")}</tbody></table>`;
const keyTable = (parts) => `<h2 class="sec">Товч хариу</h2>${parts.map((p) => `<div class="key"><b class="kp">${p.challenge ? "Сорил" : p.part + " хэсэг"}</b>${p.items.map((i) => `<span><b>${i.n}</b> ${rich(i.short || i.key || i.answer)}</span>`).join("")}</div>`).join("")}`;

// the online bank, unchanged: same problems, options, steps and ids
let bankCache;
function bank() {
  if (bankCache) return bankCache;
  const [file, unit] = S.bankSource.split("#");
  const d = JSON.parse(fs.readFileSync(path.join(ROOT, file), "utf8"));
  bankCache = d.forms.filter((f) => f.unit === unit).map((f) => {
    const letter = f.part === "Challenge" ? "S" : f.part;
    return { part: letter, title: f.title, intro: f.instruction, challenge: letter === "S", items: f.variants.map((v, i) => {
      const last = v.steps[v.steps.length - 1].do, hasCheck = last.startsWith("Шалгая: ");
      const whys = v.steps.map((s) => s.why).filter(Boolean), self = v.answerFormat === "self";
      const w = v.whyWrong.findIndex(Boolean);
      return { n: `${letter}${i + 1}`, id: v.id, text: v.statement.replace(/(\(\d\)\\quad)\s*/g, "$1 &&& ").replace(/&&& ([^\\&]*(?:\\(?!\\)[^\\&]*)*)&=/g, "&& $1&="), level: v.difficulty <= 2 ? 1 : v.difficulty === 3 ? 2 : 3, fig: v.figure || v.geoFigure, options: self ? null : v.options,
        steps: (hasCheck ? v.steps.slice(0, -1) : v.steps).map((s) => s.do), check: hasCheck ? last.slice(8) : null, why: whys[0],
        mistake: `${self ? `«${v.options[w]}» гэвэл:` : `**${LETTERS[w]}** гэж сонгосон бол:`} ${v.whyWrong[w]}`,
        short: self ? "бодолтыг үзнэ үү" : LETTERS[v.correctIndex],
        answer: self ? v.modelAnswer : `**${LETTERS[v.correctIndex]}**) ${v.options[v.correctIndex]}` };
    }) };
  });
  return bankCache;
}

const CSS = `
@page{size:A4;margin:18mm 18mm 20mm}
*:not(.katex *){box-sizing:border-box}
body{margin:0;font:11.5pt/1.42 "Liberation Serif",Tinos,serif;color:#000;-webkit-print-color-adjust:exact}
p{margin:0 0 1.6mm}h1,h2,h3,h4,.kind,.code,.part,.n,.tag,.stars,.meta,.pts,th{font-family:"Liberation Sans",Arimo,sans-serif}
.katex{font-size:1.06em}.katex .text,.katex .cyrillic_fallback{font-family:"Liberation Serif",serif}.katex-display{margin:1.6mm 0;text-align:left}.katex-display>.katex{text-align:left}
.nb,.katex{white-space:nowrap}.katex .base{margin:.16em 0 .1em}.keep{break-inside:avoid}.newpage{break-before:page}
.banner{display:flex;gap:5mm;align-items:center;border-top:1.2mm solid #0a5cae;border-bottom:.3mm solid #000;padding:3mm 0;margin-bottom:3mm}
.banner .code{border:.4mm solid #000;padding:1.6mm 2.6mm;font-weight:700;font-size:12pt;white-space:nowrap}
h1{font-size:20pt;line-height:1.1;margin:0}.kind{margin:1mm 0 0;font-size:12pt}
.meta{font-size:11pt;display:flex;gap:6mm;flex-wrap:wrap}.meta span+span{border-left:.3mm solid #000;padding-left:6mm}
h2{font-size:14pt;margin:0;line-height:1.25}h2.sec{margin:5mm 0 2mm;border-bottom:.3mm solid #000;padding-bottom:.8mm;break-after:avoid}
h3{font-size:12.5pt;margin:3mm 0 1mm;break-after:avoid}h4{font-size:11.5pt;margin:0 0 1mm;break-after:avoid}
.part{display:flex;justify-content:space-between;align-items:center;gap:4mm;margin:6mm 0 1.5mm;padding:1.6mm 3mm;border:.4mm solid #000;border-left:2.4mm solid #0a5cae;break-after:avoid}
.intro{font-style:italic;break-after:avoid;margin-bottom:2.5mm}.stars{white-space:nowrap}.star{width:3.9mm;height:3.9mm;vertical-align:-.6mm;margin-left:.4mm}
.legend{font-size:11pt}
.learn ul{margin:1mm 0 2mm;padding-left:6mm}
.before{border:.5mm solid #000;padding:3mm 4mm;margin:3mm 0 2mm}.before h2{margin-bottom:1mm}
.q5{margin:0 0 2mm;padding-left:6mm;columns:2;column-gap:8mm}.q5 li{break-inside:avoid;padding:.5mm 0}
.routes{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm}.route{display:flex;gap:2.2mm;font-size:11pt;line-height:1.25}.route .url{display:none}.qr-s{width:16mm;flex:none}.qr-s svg{width:16mm;height:16mm;display:block}
.upside{transform:rotate(180deg);font-size:11pt;margin:3mm 0 0;border-bottom:.2mm dashed #000;padding-bottom:1mm;white-space:nowrap}
.prob,.sol{position:relative;padding-left:11mm;margin-bottom:3.6mm}.restate,.sol>.keep{break-after:avoid}.mist td:nth-child(2){width:46%}.key-t td:last-child{white-space:nowrap}.steps.plain{list-style:none;padding-left:0}.n{position:absolute;left:0;top:.1mm;font-weight:700;font-size:11.5pt}
.two{display:grid;grid-template-columns:1fr 1fr;gap:7mm}.two .prob{display:flex}.two .pb{display:flex;flex-direction:column;width:100%}.two .space{flex:1 0 auto}
.pts{float:right;font-size:11pt;margin-left:3mm}
.given{border-left:1mm solid #000;padding-left:2.5mm;margin:1.2mm 0}
.subs>div{margin-top:1mm}.opts{display:grid;align-items:baseline;gap:1mm 4mm;margin-top:1.6mm}.opts>div{display:flex;gap:1.6mm;align-items:baseline}.c4{grid-template-columns:repeat(4,1fr)}.c2{grid-template-columns:1fr 1fr}
.figwrap{margin:2mm 0;text-align:center}.fig{display:inline-block;height:auto;overflow:visible}.cap{text-align:center;margin:0}
.ans i,.nameline i{display:inline-block;border-bottom:.25mm solid #000;width:46mm;height:4mm}.nameline i{width:62mm;margin-right:3mm}.nameline .s{width:24mm}
.restate{border-left:.8mm solid #999;padding-left:3mm}
.steps{margin:1.4mm 0;padding-left:6mm}.steps li{padding:.35mm 0;break-inside:avoid}
.sol p{break-inside:avoid;margin-bottom:1mm}.sol{border-bottom:.2mm solid #999;padding-bottom:2.4mm;margin-bottom:3mm}.wrong{margin:0 0 1mm;padding-left:5mm;list-style:none}.wrong li{break-inside:avoid}
.tag{font-size:11pt}.final{font-size:12pt;break-before:avoid}
.idea{margin-bottom:3mm}.withfig{display:grid;grid-template-columns:1fr 68mm;gap:5mm;align-items:center}.withfig .fig{width:68mm!important}
.why{border-left:1mm solid #000;padding:.6mm 0 .6mm 3mm;break-inside:avoid;break-before:avoid}
.ex{border:.3mm solid #000;padding:2.6mm 4mm;margin-bottom:3mm}.next{border:.5mm solid #000;padding:3mm 4mm;margin-top:4mm}
table{border-collapse:collapse;width:100%;margin:2mm 0 3mm;break-inside:avoid}th,td{border:.25mm solid #000;padding:1.3mm 2.2mm;text-align:left;vertical-align:middle}th{font-size:11pt;background:#eee}td:first-child{white-space:nowrap}
.key{display:flex;flex-wrap:wrap;gap:1mm 6mm;padding:1.4mm 0;border-bottom:.2mm solid #999;break-inside:avoid}.kp{flex:0 0 100%}
`;

(async () => {
  const browser = await chromium.launch(fs.existsSync("/opt/pw-browsers/chromium") ? { executablePath: "/opt/pw-browsers/chromium" } : {});
  const page = await browser.newPage();
  const kcss = path.join(ROOT, "node_modules", "katex", "dist", "katex.min.css");
  const tmp = path.join(DIR, ".render.html");
  const failures = [];
  for (const [name, make] of Object.entries(DOCS)) {
    if (only.length && !only.includes(name)) continue;
    const doc = await make();
    fs.writeFileSync(tmp, `<!doctype html><html lang="mn"><head><meta charset="utf-8"><title>${S.code} ${S.title}: ${doc.kind}</title><link rel="stylesheet" href="${pathToFileURL(kcss)}"><style>${CSS}</style></head><body>${doc.html}</body></html>`);
    await page.goto(pathToFileURL(tmp).href);
    await page.evaluate(() => document.fonts.ready);
    // nothing may stick out sideways at the printed width (174 mm)
    await page.setViewportSize({ width: Math.round((174 / 25.4) * 96), height: 1000 });
    const wide = await page.evaluate(() => [...document.querySelectorAll("body *")].filter((e) => !e.closest("svg,.katex-mathml,.vlist-t") && e.getBoundingClientRect().right > innerWidth + 1).map((e) => e.className + ": " + e.textContent.slice(0, 60)).slice(0, 5));
    if (wide.length) failures.push([name, wide]);
    const q = (await QRCode.toDataURL(doc.url, { margin: 0, errorCorrectionLevel: "M", scale: 8 }));
    const bar = "font-family:'Liberation Sans';font-size:8.5pt;width:100%;margin:0 18mm;display:flex;justify-content:space-between;align-items:";
    const file = `MP_${S.code}_${name}_v${S.version}.pdf`;
    await page.pdf({
      path: path.join(DIR, file), preferCSSPageSize: true, printBackground: true, displayHeaderFooter: true,
      headerTemplate: `<div style="${bar}flex-end;border-bottom:.3mm solid #000;padding-bottom:1mm"><span>${S.track} · ${S.grade} · ${S.unit}</span><span><b>${S.code}</b> ${S.title} · ${doc.kind}</span></div>`,
      footerTemplate: `<div style="${bar}center"><span>mongolpotential.com</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span><img src="${q}" style="width:12mm;height:12mm"></div>`,
    });
    console.log(file);
  }
  fs.rmSync(tmp, { force: true });
  await browser.close();
  if (failures.length) { console.error("TOO WIDE", JSON.stringify(failures, null, 1)); process.exit(1); }
})();
