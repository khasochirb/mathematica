// Black-and-white vector figures for the printed packs. Every figure is drawn
// from numbers, so the picture and the problem cannot disagree. Series differ
// by dash and marker, never by colour alone.
const esc = (s) => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;");
// "2(x - 1)" -> variables italic, a true minus sign
const mathText = (s) => esc(s).replace(/-/g, "−").replace(/(?<![\p{L}])([a-z])(?![\p{L}])/gu, '<tspan font-style="italic">$1</tspan>');
const T = (x, y, s, o = {}) =>
  `<text x="${x.toFixed(1)}" y="${y.toFixed(1)}" font-size="${o.size || 13}" text-anchor="${o.anchor || "middle"}"${o.bold ? ' font-weight="700"' : ""}${o.halo ? ' paint-order="stroke" stroke="#fff" stroke-width="4"' : ""}>${o.plain ? esc(s) : mathText(s)}</text>`;
const L = (a, b, c, d, w = 1, extra = "") => `<line x1="${a.toFixed(1)}" y1="${b.toFixed(1)}" x2="${c.toFixed(1)}" y2="${d.toFixed(1)}" stroke="#000" stroke-width="${w}" ${extra}/>`;
const svg = (w, h, body, mm) => `<svg class="fig" viewBox="0 0 ${w} ${h}" style="width:${mm || w * 0.27}mm" font-family="'Liberation Serif',Tinos,serif">${body}</svg>`;
const num = (n) => String(n).replace(/\B(?=(\d{3})+$)/g, " ");

function scale(f) {
  // a level beam, two pans; boxes marked x, round weights marked 1
  const W = 380, base = 96;
  let b = `<path d="M190 112 L176 150 L204 150 Z" fill="#fff" stroke="#000" stroke-width="1.4"/>` + L(40, 112, 340, 112, 2.6);
  for (const [cx, items] of [[100, f.left], [280, f.right]]) {
    b += L(cx - 72, base, cx + 72, base, 2) + L(cx, base, cx, 112, 1.6);
    const boxes = items.filter((i) => i === "x"), ones = items.filter((i) => i !== "x");
    let x = cx - 66;
    for (const _ of boxes) { b += `<rect x="${x}" y="${base - 32}" width="30" height="31" fill="#e6e6e6" stroke="#000" stroke-width="1.3"/>` + T(x + 15, base - 11, "x", { size: 17 }); x += 35; }
    const r = 9.5, per = boxes.length ? 3 : 6, x0 = boxes.length ? x + 11 : cx - (per - 1) * 10.5;
    ones.forEach((_, i) => {
      const px = x0 + (i % per) * 21, py = base - r - 1 - Math.floor(i / per) * 20.5;
      b += `<circle cx="${px}" cy="${py}" r="${r}" fill="#fff" stroke="#000" stroke-width="1.2"/>` + T(px, py + 4, "1", { size: 12 });
    });
  }
  return svg(W, 154, b, 104);
}

function poly(pts, labels, hl = [], mm) {
  // points in math units; labels sit outside each edge, clear of the line
  const xs = pts.map((p) => p[0]), ys = pts.map((p) => p[1]);
  const s = 210 / Math.max(Math.max(...xs) - Math.min(...xs), 1.35 * (Math.max(...ys) - Math.min(...ys)));
  const P = pts.map(([x, y]) => [(x - Math.min(...xs)) * s + 70, (Math.max(...ys) - y) * s + 26]);
  const c = [P.reduce((a, p) => a + p[0], 0) / P.length, P.reduce((a, p) => a + p[1], 0) / P.length];
  let b = `<polygon points="${P.map((p) => p.map((v) => v.toFixed(1)).join(",")).join(" ")}" fill="#f4f4f4" stroke="#000" stroke-width="1.5" stroke-linejoin="round"/>`;
  P.forEach((p, i) => {
    const q = P[(i + 1) % P.length];
    if (hl.includes(i)) b += L(p[0], p[1], q[0], q[1], 4.2, 'stroke-linecap="round"');
    if (!labels[i]) return;
    const m = [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2];
    let n = [q[1] - p[1], p[0] - q[0]];
    const len = Math.hypot(...n);
    n = n.map((v) => v / len);
    if ((m[0] - c[0]) * n[0] + (m[1] - c[1]) * n[1] < 0) n = n.map((v) => -v);
    const steep = Math.abs(n[0]) > 0.35;
    b += T(m[0] + n[0] * 9, m[1] + n[1] * 14 + 5, labels[i], { size: 15, anchor: steep ? (n[0] > 0 ? "start" : "end") : "middle" });
  });
  const w = Math.max(...P.map((p) => p[0])) + 70, h = Math.max(...P.map((p) => p[1])) + 28;
  return svg(w, h, b, mm || w * 0.27);
}
const rect = (f) => {
  const t = (f.rot * Math.PI) / 180, R = ([x, y]) => [x * Math.cos(t) - y * Math.sin(t), x * Math.sin(t) + y * Math.cos(t)];
  return poly([[0, 0], [f.rw, 0], [f.rw, f.rh], [0, f.rh]].map(R), [f.w, f.h, null, null], f.hl === "w" ? [0] : []);
};
const tri = (f) => {
  const h = Math.sqrt(f.s ** 2 - (f.b / 2) ** 2), y = f.flip ? -h : h;
  return poly([[0, 0], [f.b, 0], [f.b / 2, y]], [f.base, f.right, f.left], f.hl === "sides" ? [1, 2] : []);
};

function axes({ xs, ymax, ystep, ymin = 0, xlab, ylab, bar }) {
  const W = 420, H = 238, l = 56, r = 96, t = 26, b = 40, pw = W - l - r, ph = H - t - b;
  const X = (i) => (bar ? l + ((i + 0.5) * pw) / xs.length : l + (i * pw) / (xs.length - 1));
  const Y = (v) => t + ph - ((v - ymin) / (ymax - ymin)) * ph;
  let g = "";
  for (let v = ymin; v <= ymax + 1e-9; v += ystep) g += L(l, Y(v), l + pw, Y(v), 0.5, 'stroke-opacity=".45"') + T(l - 6, Y(v) + 4, num(v), { size: 13.5, anchor: "end", plain: 1 });
  if (!bar) xs.forEach((_, i) => (g += L(X(i), t, X(i), t + ph, 0.5, 'stroke-opacity=".45"')));
  g += L(l, t - 6, l, t + ph, 1.5) + L(l, t + ph, l + pw + 8, t + ph, 1.5);
  if (ylab) g += T(l - 6, 12, ylab, { size: 14, anchor: "start", plain: 1 });
  return { W, H, X, Y, g, l, pw, t, ph, xlab };
}
function line(f) {
  const a = axes(f);
  let b = a.g;
  f.xs.forEach((x, i) => (b += T(a.X(i), a.t + a.ph + 15, x, { size: 13.5, plain: 1 })));
  if (f.xlab) b += T(a.l + a.pw / 2, a.H - 6, f.xlab, { size: 14, plain: 1 });
  const last = f.series.map((s) => a.Y(s.ys[s.ys.length - 1]));
  f.series.forEach((s, k) => {
    b += `<polyline points="${s.ys.map((y, i) => `${a.X(i).toFixed(1)},${a.Y(y).toFixed(1)}`).join(" ")}" fill="none" stroke="#000" stroke-width="1.8" ${k ? 'stroke-dasharray="6 4"' : ""}/>`;
    s.ys.forEach((y, i) => (b += k ? `<rect x="${a.X(i) - 3.2}" y="${a.Y(y) - 3.2}" width="6.4" height="6.4" fill="#fff" stroke="#000" stroke-width="1.3"/>` : `<circle cx="${a.X(i)}" cy="${a.Y(y)}" r="3.4"/>`));
    if (s.name) {
      let y = last[k] + 4;
      if (f.series.length === 2 && Math.abs(last[0] - last[1]) < 16) y += last[k] <= last[1 - k] ? -6 : 8;
      b += T(a.l + a.pw + 11, y, s.name, { size: 14, anchor: "start", plain: 1, bold: 1 });
    }
  });
  return svg(a.W, a.H, b, 118);
}
function bars(c) {
  const step = c.step || 1, ymax = Math.ceil((Math.max(...c.categories.map((k) => k.value)) + step / 2) / step) * step;
  const a = axes({ xs: c.categories, ymax, ystep: step, ylab: c.unit, bar: 1 });
  let b = a.g;
  c.categories.forEach((k, i) => {
    const w = (a.pw / c.categories.length) * 0.5;
    b += `<rect x="${a.X(i) - w / 2}" y="${a.Y(k.value)}" width="${w}" height="${a.Y(0) - a.Y(k.value)}" fill="#d0d0d0" stroke="#000" stroke-width="1.2"/>` + T(a.X(i), a.Y(k.value) - 5, k.value, { size: 14, bold: 1, halo: 1 });
    b += T(a.X(i), a.t + a.ph + 16, k.label.split(" ")[0], { size: 13.5, plain: 1 });
  });
  // «1-р долоо хоног, 2-р долоо хоног…»: the shared words go under the axis once
  b += T(a.l + a.pw / 2, a.H - 6, c.categories[0].label.split(" ").slice(1).join(" "), { size: 14, plain: 1 });
  return svg(a.W, a.H, b, 118);
}
function numberLine(f) {
  const W = 480, X = (v) => 24 + ((v - f.min) / (f.max - f.min)) * (W - 48);
  let b = L(8, 40, W - 8, 40, 1.4) + `<path d="M${W - 6} 40 l-9 -4 v8 z"/><path d="M6 40 l9 -4 v8 z"/>`;
  for (let v = f.min; v <= f.max; v++) b += L(X(v), 35, X(v), 45, 1.1) + T(X(v), 60, v, { size: 12 });
  for (const p of f.points) b += `<circle cx="${X(p.value)}" cy="40" r="5"/>` + T(X(p.value), 25, p.label, { size: 15, bold: 1, plain: 1 });
  return svg(W, 66, b, 118);
}
function fraction(f) {
  const W = 420, w = 380 / f.den;
  let b = "";
  for (let i = 0; i < f.den; i++) b += `<rect x="${20 + i * w}" y="28" width="${w}" height="34" fill="${i < f.num ? "#c4c4c4" : "#fff"}" stroke="#000" stroke-width="1.3"/>`;
  const e = 20 + f.num * w;
  b += `<path d="M20 24 v-6 H${e} v6" fill="none" stroke="#000" stroke-width="1.1"/>` + T((20 + e) / 2, 12, f.label, { size: 14, plain: 1 });
  return svg(W, 66, b, 96);
}

function draw(f) {
  if (!f) return "";
  switch (f.mode) {
    case "scale": return scale(f);
    case "rect": return rect(f);
    case "tri": return tri(f);
    case "line": return line(f);
    // shapes used by the online problem bank
    case "integerLine": return numberLine(f.integerLine);
    case "fractionBar": return fraction(f.fraction);
    case "barChart": return bars(f.barChart);
    case "lineGraph": {
      const g = f.lineGraph, series = [{ name: g.seriesLabel, ys: g.points.map((p) => p.value) }, ...(g.series || []).map((s) => ({ name: s.label, ys: s.values }))];
      const top = Math.max(...series.flatMap((s) => s.ys));
      return line({ xs: g.points.map((p) => p.label), series, ystep: g.step, ymax: Math.ceil(top / g.step) * g.step, xlab: g.xLabel, ylab: g.unit });
    }
    case "geo": {
      const P = Object.fromEntries(f.geo.points.map((p) => [p.id, [p.x, p.y]]));
      return poly(f.geo.objects.map((o) => P[o.from]), f.geo.objects.map((o) => o.label));
    }
  }
  throw new Error("no drawing for figure mode " + f.mode);
}
module.exports = { draw };
