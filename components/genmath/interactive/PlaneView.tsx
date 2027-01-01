"use client";

import type { PlaneSpec } from "@/lib/genmath-interactive";

// A static coordinate grid: straight lines, plotted points, joined-up paths.
// Three looks from one spec: a square grid through the origin (graphs of lines),
// a data plot whose axes sit at the left and bottom (scatter
// plots), and plain squared paper (`bare`).

const ACCENT = "#e8913c";
const BLUE = "#5b8def"; // a second graph
const PAD = { l: 34, r: 16, t: 16, b: 26 };

const ticks = (min: number, max: number, step: number) => {
  const out: number[] = [];
  for (let v = Math.ceil(min / step) * step; v <= max + 1e-9; v += step) out.push(Math.round(v * 1000) / 1000);
  return out;
};

/** Box plots on one number axis, a row each, the group's name on the left. */
function BoxRows({ spec, boxes }: { spec: PlaneSpec; boxes: NonNullable<PlaneSpec["boxes"]> }) {
  const [x0, x1] = spec.x;
  const W = 250;
  const ROW = 34;
  const left = 12 + Math.max(0, ...boxes.map((b) => (b.label ?? "").length)) * 7;
  const px = (x: number) => left + ((x - x0) / (x1 - x0)) * W;
  const axis = 6 + ROW * boxes.length;
  const xt = ticks(x0, x1, spec.xStep ?? 1);
  const every = xt.length > 12 ? 2 : 1;
  const num = { fontSize: 11.5, fill: "var(--fg-2)", fontFamily: "var(--font-book), serif" } as const;
  const ink = { stroke: "var(--fg)", strokeWidth: 1.5 } as const;
  return (
    <svg viewBox={`0 0 ${left + W + 16} ${axis + (spec.xLabel ? 36 : 20)}`} role="img" preserveAspectRatio="xMinYMid" style={{ width: "100%", maxWidth: 300 }}>
      {xt.map((x) => <line key={`x${x}`} x1={px(x)} x2={px(x)} y1={4} y2={axis} stroke="#9aa3af" strokeOpacity={0.45} strokeWidth={0.6} />)}
      <line x1={px(x0)} x2={px(x1)} y1={axis} y2={axis} stroke="var(--fg)" strokeWidth={1.2} />
      {xt.map((x, i) => (i % every === 0 ? <text key={`xl${x}`} {...num} x={px(x)} y={axis + 13} textAnchor="middle">{String(x).replace("-", "−")}</text> : null))}
      {spec.xLabel && <text {...num} fontSize={12} x={px((x0 + x1) / 2)} y={axis + 29} textAnchor="middle" fill="var(--fg)">{spec.xLabel}</text>}
      {boxes.map((b, i) => {
        const y = 6 + ROW * i + ROW / 2 - 2;
        return (
          <g key={i}>
            {b.label && <text fontSize={12.5} fontFamily="var(--font-book), serif" fill="var(--fg)" x={2} y={y + 4}>{b.label}</text>}
            <line {...ink} x1={px(b.min)} x2={px(b.q1)} y1={y} y2={y} />
            <line {...ink} x1={px(b.q3)} x2={px(b.max)} y1={y} y2={y} />
            {[b.min, b.max].map((v, k) => <line key={k} {...ink} x1={px(v)} x2={px(v)} y1={y - 5} y2={y + 5} />)}
            <rect {...ink} x={px(b.q1)} width={px(b.q3) - px(b.q1)} y={y - 10} height={20} fill={ACCENT} fillOpacity={0.22} />
            <line {...ink} strokeWidth={2.2} x1={px(b.median)} x2={px(b.median)} y1={y - 10} y2={y + 10} />
          </g>
        );
      })}
    </svg>
  );
}

export default function PlaneView({ spec }: { spec: PlaneSpec }) {
  return spec.boxes ? <BoxRows spec={spec} boxes={spec.boxes} /> : <Grid spec={spec} />;
}

function Grid({ spec }: { spec: PlaneSpec }) {
  const [x0, x1] = spec.x;
  const [y0, y1] = spec.y;
  const data = !!spec.data;
  const xs = spec.xStep ?? 1;
  const ys = spec.yStep ?? 1;
  const W = data ? 250 : 210;
  const H = data ? 160 : (W * (y1 - y0)) / (x1 - x0);
  // Named lines carry their name just outside the grid, so the frame widens to fit it.
  const named = Math.max(0, ...(spec.lines ?? []).map((l) => (l.label ?? "").length));
  const name = (spec.xLabel ?? "").length; // a name of two or three letters stands past the arrow
  const r = Math.max(16, named ? 8 + named * 8 : 0, !data && (name === 2 || name === 3) ? 10 + name * 9 : 0);
  // An axis name of a letter or two stands at the arrow; a longer one gets its own line.
  const long = (l?: string) => (l ?? "").length > 3;
  // The y numbers stand left of the y axis; when the grid starts there they need the room.
  const digits = Math.max(...ticks(y0, y1, spec.yStep ?? 1).map((y) => String(y).length));
  // The x numbers hang under the x axis, and need the room when the grid starts there.
  const side = spec.bare ? 0 : digits * 6.5 + 6 + (x0 / (x1 - x0)) * W;
  const pad = data ? { ...PAD, r, b: spec.xLabel ? 38 : PAD.b, t: spec.yLabel ? 24 : PAD.t } : { l: Math.max(12, side), r, t: long(spec.yLabel) ? 28 : 16, b: Math.max(long(spec.xLabel) ? 28 : named ? 16 : 12, spec.bare ? 0 : 16 - (Math.max(0, -y0) / (y1 - y0)) * H) };
  const px = (x: number) => pad.l + ((x - x0) / (x1 - x0)) * W;
  const py = (y: number) => pad.t + H - ((y - y0) / (y1 - y0)) * H;
  const ax = data ? x0 : 0; // where the y axis stands
  const ay = data ? y0 : 0;
  const every = (vals: number[]) => (vals.length > 12 ? 2 : 1);
  const xt = ticks(x0, x1, xs);
  const yt = ticks(y0, y1, ys);
  const xe = every(xt);
  const ye = every(yt);

  // A line clipped to the grid.
  const clip = (m: number, b: number) => {
    const at = [[x0, m * x0 + b], [x1, m * x1 + b]];
    if (m !== 0) at.push([(y0 - b) / m, y0], [(y1 - b) / m, y1]);
    const inside = at.filter(([x, y]) => x >= x0 - 1e-9 && x <= x1 + 1e-9 && y >= y0 - 1e-9 && y <= y1 + 1e-9);
    inside.sort((a, c) => a[0] - c[0]);
    return inside.length >= 2 ? [inside[0], inside[inside.length - 1]] : null;
  };
  const num = { fontSize: 11.5, fill: "var(--fg-2)", fontFamily: "var(--font-book), serif" } as const;

  // Where each line's name goes: past the edge its right-hand end leaves by.
  // Clear of the axis letters, and names on the right edge never touch.
  const names = (spec.lines ?? []).flatMap((l) => {
    const c = l.label ? clip(l.m, l.b) : null;
    if (!c) return [];
    const [ex, ey] = c[1];
    const X = px(ex);
    const Y = py(ey);
    if (ex > x1 - 1e-6) {
      const near = !data && Math.abs(Y - py(0)) < 16;
      return [{ text: l.label!, side: "r", x: px(x1) + 5, y: near ? py(0) + (ey > 0 ? -18 : 15) : Y + 4 }];
    }
    if (data && l.m < 0) return [{ text: l.label!, side: "in", x: X + 5, y: Y - 9 }];
    const near = !data && Math.abs(X - px(0)) < 16;
    return [{ text: l.label!, side: l.m > 0 ? "t" : "b", x: (near ? px(0) + (ex > 0 ? 20 : -10) : X) - 3, y: l.m > 0 ? pad.t - 3 : pad.t + H + 12 }];
  });
  // The numbers on the axes. On a square grid they are drawn last, on a light
  // edge, so a line that runs through one never hides it.
  const halo = data ? {} : ({ stroke: "var(--bg, #fff)", strokeWidth: 2.4, strokeOpacity: 0.7, strokeLinejoin: "round", paintOrder: "stroke" } as const);
  const numbers = (
    <>
      {xt.map((x, i) => ((data ? i % xe === 0 : x !== 0 && x % (xs * xe) === 0) ? <text key={`xl${x}`} {...num} {...halo} x={px(x)} y={py(ay) + 12.5} textAnchor="middle">{String(x).replace("-", "−")}</text> : null))}
      {yt.map((y, i) => ((data ? i % ye === 0 : y !== 0 && y % (ys * ye) === 0) ? <text key={`yl${y}`} {...num} {...halo} x={px(ax) - 4} y={py(y) + 3.2} textAnchor="end">{String(y).replace("-", "−")}</text> : null))}
    </>
  );

  // A point's letter goes to the first corner that is clear of lines, axes and other points.
  const strokes = [
    ...(spec.paths ?? []).flatMap((p) => p.slice(1).map((q, i) => [px(p[i][0]), py(p[i][1]), px(q[0]), py(q[1])])),
    ...(spec.lines ?? []).flatMap((l) => {
      const c = clip(l.m, l.b);
      return c ? [[px(c[0][0]), py(c[0][1]), px(c[1][0]), py(c[1][1])]] : [];
    }),
    ...(spec.verticals ?? []).map((v) => [px(v.x), py(y0), px(v.x), py(y1)]),
  ];
  const gap = (x: number, y: number, [ax1, ay1, bx1, by1]: number[]) => {
    const dx = bx1 - ax1;
    const dy = by1 - ay1;
    const t = Math.max(0, Math.min(1, ((x - ax1) * dx + (y - ay1) * dy) / (dx * dx + dy * dy || 1)));
    return Math.hypot(x - ax1 - t * dx, y - ay1 - t * dy);
  };
  const corner = (x: number, y: number, name: string) => {
    const w = name.length * 8;
    const cost = ([sx, sy]: number[]) => {
      const cx = x + sx * (6 + w / 2);
      const cy = y + (sy < 0 ? -11 : 12);
      let c = strokes.filter((s) => gap(cx, cy, s) < 6.5).length * 3;
      c += (spec.points ?? []).filter((q) => Math.hypot(px(q[0]) - cx, py(q[1]) - cy) < 9).length * 3;
      if (!spec.bare && !data) {
        if (cy > py(0) - 5 && cy < py(0) + 19) c += 2;
        if (cx > px(0) - 20 && cx < px(0) + 5) c += 2;
      }
      return cx < 4 || cx > pad.l + W + pad.r - 4 ? c + 9 : c;
    };
    const all = [[1, -1], [-1, -1], [1, 1], [-1, 1]];
    const costs = all.map(cost);
    const [sx, sy] = all[costs.indexOf(Math.min(...costs))];
    return { x: x + sx * 6, y: y + (sy < 0 ? -6 : 16), textAnchor: sx > 0 ? ("start" as const) : ("end" as const) };
  };
  const right = names.filter((n) => n.side === "r").sort((a, b) => a.y - b.y);
  right.forEach((n, i) => {
    if (i > 0) n.y = Math.max(n.y, right[i - 1].y + 13);
  });

  return (
    <svg viewBox={`0 0 ${W + pad.l + pad.r} ${H + pad.t + pad.b}`} role="img" preserveAspectRatio="xMinYMid" style={{ width: "100%", maxWidth: data ? 300 : 230 }}>
      {xt.map((x) => <line key={`x${x}`} x1={px(x)} x2={px(x)} y1={py(y0)} y2={py(y1)} stroke="#9aa3af" strokeOpacity={0.45} strokeWidth={0.6} />)}
      {yt.map((y) => <line key={`y${y}`} x1={px(x0)} x2={px(x1)} y1={py(y)} y2={py(y)} stroke="#9aa3af" strokeOpacity={0.45} strokeWidth={0.6} />)}
      {(spec.regions ?? []).map((p, i) => (
        <polygon key={`r${i}`} points={p.map(([x, y]) => `${px(x)},${py(y)}`).join(" ")} fill={ACCENT} fillOpacity={0.28} />
      ))}
      {!spec.bare && (
        <>
          <line x1={px(x0)} x2={px(x1) + 7} y1={py(ay)} y2={py(ay)} stroke="var(--fg)" strokeWidth={1.2} />
          <line x1={px(ax)} x2={px(ax)} y1={py(y0)} y2={py(y1) - 7} stroke="var(--fg)" strokeWidth={1.2} />
          <polygon points="0,-3 7,0 0,3" transform={`translate(${px(x1) + 5},${py(ay)})`} fill="var(--fg)" />
          <polygon points="0,-3 7,0 0,3" transform={`translate(${px(ax)},${py(y1) - 5}) rotate(-90)`} fill="var(--fg)" />
          {data && numbers}
          {data ? (
            <>
              {spec.xLabel && <text {...num} fontSize={12} x={px((x0 + x1) / 2)} y={py(y0) + 27} textAnchor="middle" fill="var(--fg)">{spec.xLabel}</text>}
              {spec.yLabel && <text {...num} fontSize={12} x={2} y={11} fill="var(--fg)">{spec.yLabel}</text>}
            </>
          ) : (
            <>
              {long(spec.xLabel)
                ? <text {...num} fontSize={12} x={px(x1)} y={py(y0) + 24} textAnchor="end" fill="var(--fg)">{spec.xLabel}</text>
                : <text {...num} fontSize={14} fontStyle="italic" x={px(x1) + 8} y={py(0) - 6} fill="var(--fg)">{spec.xLabel ?? "x"}</text>}
              {long(spec.yLabel)
                ? <text {...num} fontSize={12} x={px(x0)} y={12} fill="var(--fg)">{spec.yLabel}</text>
                : <text {...num} fontSize={14} fontStyle="italic" x={px(0) + 6} y={py(y1) - 5} fill="var(--fg)">{spec.yLabel ?? "y"}</text>}
            </>
          )}
        </>
      )}
      {(spec.paths ?? []).map((p, i) => (
        <polyline key={`p${i}`} points={p.map(([x, y]) => `${px(x)},${py(y)}`).join(" ")} fill="none" stroke={spec.blue?.includes(i) ? BLUE : ACCENT} strokeWidth={2} strokeLinejoin="round" />
      ))}
      {(spec.lines ?? []).map((l, i) => {
        const c = clip(l.m, l.b);
        if (!c) return null;
        const [ex, ey] = c[1];
        return (
          <line key={`l${i}`} x1={px(c[0][0])} y1={py(c[0][1])} x2={px(ex)} y2={py(ey)} stroke={ACCENT} strokeWidth={2} strokeDasharray={l.dashed ? "5 4" : undefined} />
        );
      })}
      {names.map((n, i) => (
        <text key={`n${i}`} fontSize={14} fontStyle="italic" fontFamily="var(--font-book), serif" fill="var(--fg)" x={n.x} y={n.y}>{n.text}</text>
      ))}
      {(spec.verticals ?? []).map((v, i) => (
        <g key={`v${i}`}>
          <line x1={px(v.x)} x2={px(v.x)} y1={py(y0)} y2={py(y1)} stroke={ACCENT} strokeWidth={2} strokeDasharray={v.dashed ? "5 4" : undefined} />
          {v.label && <text fontSize={14} fontStyle="italic" fontFamily="var(--font-book), serif" fill="var(--fg)" x={px(v.x) + 4} y={pad.t + 11}>{v.label}</text>}
        </g>
      ))}
      {(spec.open ?? []).map(([x, y], i) => (
        <circle key={`o${i}`} cx={px(x)} cy={py(y)} r={3.6} fill="var(--bg, #fff)" stroke={ACCENT} strokeWidth={1.8} />
      ))}
      {!data && !spec.bare && numbers}
      {(spec.points ?? []).map((p, i) => (
        <g key={`d${i}`}>
          <circle cx={px(p[0])} cy={py(p[1])} r={data ? 2.8 : 3.4} fill="var(--fg)" />
          {p[2] && <text fontSize={14} fontStyle="italic" fontFamily="var(--font-book), serif" fill="var(--fg)" {...corner(px(p[0]), py(p[1]), p[2])}>{p[2]}</text>}
        </g>
      ))}
    </svg>
  );
}
