"use client";

import type { PlaneSpec } from "@/lib/genmath-interactive";

// A static coordinate grid: straight lines, plotted points, joined-up paths.
// Three looks from one spec: a square grid through the origin (graphs of lines),
// a data plot whose axes sit at the left and bottom (scatter
// plots), and plain squared paper (`bare`).

const ACCENT = "#e8913c";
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
  const num = { fontSize: 11.5, fill: "var(--fg-2)", fontFamily: "serif" } as const;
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
            {b.label && <text fontSize={12.5} fontFamily="serif" fill="var(--fg)" x={2} y={y + 4}>{b.label}</text>}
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
  const pad = data ? { ...PAD, b: spec.xLabel ? 38 : PAD.b, t: spec.yLabel ? 24 : PAD.t } : { l: 12, r: 16, t: 16, b: 12 };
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
  const num = { fontSize: 11.5, fill: "var(--fg-2)", fontFamily: "serif" } as const;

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
          {xt.map((x, i) => ((data ? i % xe === 0 : x !== 0 && x % (xs * xe) === 0) ? <text key={`xl${x}`} {...num} x={px(x)} y={py(ay) + 12.5} textAnchor="middle">{String(x).replace("-", "−")}</text> : null))}
          {yt.map((y, i) => ((data ? i % ye === 0 : y !== 0 && y % (ys * ye) === 0) ? <text key={`yl${y}`} {...num} x={px(ax) - 4} y={py(y) + 3.2} textAnchor="end">{String(y).replace("-", "−")}</text> : null))}
          {data ? (
            <>
              {spec.xLabel && <text {...num} fontSize={12} x={px((x0 + x1) / 2)} y={py(y0) + 27} textAnchor="middle" fill="var(--fg)">{spec.xLabel}</text>}
              {spec.yLabel && <text {...num} fontSize={12} x={2} y={11} fill="var(--fg)">{spec.yLabel}</text>}
            </>
          ) : (
            <>
              <text {...num} fontSize={14} fontStyle="italic" x={px(x1) + 8} y={py(0) - 6} fill="var(--fg)">x</text>
              <text {...num} fontSize={14} fontStyle="italic" x={px(0) + 6} y={py(y1) - 5} fill="var(--fg)">y</text>
            </>
          )}
        </>
      )}
      {(spec.paths ?? []).map((p, i) => (
        <polyline key={`p${i}`} points={p.map(([x, y]) => `${px(x)},${py(y)}`).join(" ")} fill="none" stroke={ACCENT} strokeWidth={2} strokeLinejoin="round" />
      ))}
      {(spec.lines ?? []).map((l, i) => {
        const c = clip(l.m, l.b);
        if (!c) return null;
        // The name goes inside the grid, just off the line's right-hand end.
        const [ex, ey] = c[1];
        const end = { x: Math.min(px(ex), pad.l + W - 4), y: Math.max(pad.t + 10, Math.min(py(ey), pad.t + H - 4)) };
        return (
          <g key={`l${i}`}>
            <line x1={px(c[0][0])} y1={py(c[0][1])} x2={px(ex)} y2={py(ey)} stroke={ACCENT} strokeWidth={2} strokeDasharray={l.dashed ? "5 4" : undefined} />
            {l.label && (
              <text fontSize={14} fontStyle="italic" fontFamily="serif" fill="var(--fg)" textAnchor="end" x={end.x - (Math.abs(l.m) > 1 ? 7 : 2)} y={end.y + (l.m > 0 ? (Math.abs(l.m) > 1 ? 8 : -7) : -7)}>
                {l.label}
              </text>
            )}
          </g>
        );
      })}
      {(spec.verticals ?? []).map((v, i) => (
        <g key={`v${i}`}>
          <line x1={px(v.x)} x2={px(v.x)} y1={py(y0)} y2={py(y1)} stroke={ACCENT} strokeWidth={2} strokeDasharray={v.dashed ? "5 4" : undefined} />
          {v.label && <text fontSize={14} fontStyle="italic" fontFamily="serif" fill="var(--fg)" x={px(v.x) + 4} y={pad.t + 11}>{v.label}</text>}
        </g>
      ))}
      {(spec.open ?? []).map(([x, y], i) => (
        <circle key={`o${i}`} cx={px(x)} cy={py(y)} r={3.6} fill="var(--bg, #fff)" stroke={ACCENT} strokeWidth={1.8} />
      ))}
      {(spec.points ?? []).map((p, i) => (
        <g key={`d${i}`}>
          <circle cx={px(p[0])} cy={py(p[1])} r={data ? 2.8 : 3.4} fill="var(--fg)" />
          {p[2] && <text fontSize={14} fontStyle="italic" fontFamily="serif" fill="var(--fg)" x={px(p[0]) + 6} y={py(p[1]) - 6}>{p[2]}</text>}
        </g>
      ))}
    </svg>
  );
}
