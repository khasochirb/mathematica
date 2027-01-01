"use client";

import { useLang } from "@/lib/lang-context";

// A number line (default 0..1, major ticks at every tenth) with decimal points
// plotted above it. Makes "0.45 sits left of 0.5" literal, and is the natural
// tool for ordering and (later) rounding. Presentational only.
export default function DecimalNumberLineView({
  min = 0,
  max = 1,
  points,
  width = 320,
}: {
  min?: number;
  max?: number;
  points: { value: number; label?: string; color?: string }[];
  width?: number;
}) {
  const { lang } = useLang();
  const mn = lang === "mn";
  const pad = 18;
  const h = 86;
  const y = 56; // baseline
  const span = max - min || 1;
  const x = (v: number) => pad + ((v - min) / span) * (width - 2 * pad);

  // Major ticks: tenths on the unit-scale default, widening on integer-scale
  // ranges (the Grade 4 jump-strategy lines) so at most ~12 ticks get labels.
  const stepChoices = [0.1, 0.2, 0.5, 1, 2, 5, 10, 20, 50, 100, 200, 500, 1000];
  const tickStep = stepChoices.find((s) => span / s <= 12) ?? 1000;
  const ticks: number[] = [];
  for (let v = min; v <= max + tickStep * 1e-6; v += tickStep) ticks.push(Math.round(v * 100) / 100);

  return (
    <svg
      width={width}
      height={h}
      viewBox={`0 0 ${width} ${h}`}
      role="img"
      aria-label={
        mn
          ? `Тоон шулуун (${min} … ${max}), тэмдэглэсэн цэгүүд: ${points.map((p) => p.value).join(", ")}`
          : `Number line from ${min} to ${max} with ${points.map((p) => p.value).join(", ")} marked`
      }
    >
      {/* axis */}
      <line x1={pad} y1={y} x2={width - pad} y2={y} stroke="var(--fg-3)" strokeWidth="1.5" />
      {/* ticks + labels */}
      {ticks.map((t, i) => (
        <g key={i}>
          <line x1={x(t)} y1={y - 5} x2={x(t)} y2={y + 5} stroke="var(--fg-3)" strokeWidth="1" />
          <text x={x(t)} y={y + 20} textAnchor="middle" fontSize="10" fill="var(--fg-3)" fontFamily="var(--font-book), serif">
            {t % 1 === 0 ? t.toFixed(0) : t.toFixed(1)}
          </text>
        </g>
      ))}
      {/* plotted points — labels stagger to two heights when markers crowd */}
      {(() => {
        const order = points
          .map((p, i) => ({ p, i, px: x(p.value) }))
          .sort((a, b) => a.px - b.px);
        const rowOf: Record<number, number> = {};
        let prevPx = -Infinity;
        let prevRow = 1;
        for (const { i, px } of order) {
          const row = px - prevPx < 28 ? (prevRow === 0 ? 1 : 0) : 0;
          rowOf[i] = row;
          prevPx = px;
          prevRow = row;
        }
        return points.map((p, i) => {
          const c = p.color ?? "var(--accent)";
          const lift = rowOf[i] === 1 ? 13 : 0; // raise crowded labels
          return (
            <g key={`p${i}`}>
              <line x1={x(p.value)} y1={y - 14 - lift} x2={x(p.value)} y2={y} stroke={c} strokeWidth="2" />
              <circle cx={x(p.value)} cy={y} r="4.5" fill={c} stroke="var(--bg)" strokeWidth="1.5" />
              <text x={x(p.value)} y={y - 19 - lift} textAnchor="middle" fontSize="11.5" fill={c} fontFamily="var(--font-book), serif">
                {p.label ?? p.value}
              </text>
            </g>
          );
        });
      })()}
    </svg>
  );
}
