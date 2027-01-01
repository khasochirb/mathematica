"use client";

import { useLang } from "@/lib/lang-context";
import { chrome } from "@/lib/i18n/chrome";

import { type GeoDiagramSpec, type GeoPointSpec, type GeoObjectSpec, type GeoRoundSpec } from "@/lib/genmath-interactive";

// The static geometry renderer — the drawing engine for the Geometry course.
// Takes a declarative spec (named points + segments/rays/lines/angle arcs) in
// abstract units (y up) and renders a clean SVG. Reused by:
//   - the "geo" figure mode (worked examples / try-its),
//   - GeoCanvas and the other geometry interactives, via the exported pieces.

export const GEO_ACCENT = "#e8913c";
export const GEO_BLUE = "#5b8def";

// ---------------------------------------------------------------------------
// Shared drawing pieces (exported for the interactive components)
// ---------------------------------------------------------------------------

// Arrowhead as a small polygon at (x, y) pointing along `deg` (SVG coords).
export function ArrowHead({ x, y, deg, color }: { x: number; y: number; deg: number; color: string }) {
  return (
    <polygon
      points="0,-3.6 8,0 0,3.6"
      transform={`translate(${x}, ${y}) rotate(${deg})`}
      fill={color}
    />
  );
}

// A labelled point dot.
export function PointDot({ x, y, label, dx = 0, dy = 0 }: { x: number; y: number; label?: string; dx?: number; dy?: number }) {
  return (
    <g>
      <circle cx={x} cy={y} r={3.4} fill="var(--fg)" />
      {label && (
        <text x={x + 7 + dx} y={y - 7 + dy} fontSize="13" fontStyle="italic" fontFamily="var(--font-book), serif" fill="var(--fg)">
          {label}
        </text>
      )}
    </g>
  );
}

// SVG path for an arc of radius r at center (cx, cy) from angle a1 to a2
// (degrees, screen coords — y already flipped). Always the short way round.
export function arcPath(cx: number, cy: number, r: number, a1: number, a2: number): string {
  let d = a2 - a1;
  while (d < -180) d += 360;
  while (d > 180) d -= 360;
  const end = a1 + d;
  const rad = (v: number) => (v * Math.PI) / 180;
  const x1 = cx + r * Math.cos(rad(a1));
  const y1 = cy + r * Math.sin(rad(a1));
  const x2 = cx + r * Math.cos(rad(end));
  const y2 = cy + r * Math.sin(rad(end));
  const large = Math.abs(d) > 180 ? 1 : 0;
  const sweep = d > 0 ? 1 : 0;
  return `M ${x1} ${y1} A ${r} ${r} 0 ${large} ${sweep} ${x2} ${y2}`;
}

// Filled pie wedge for the same arc — used to wash a highlighted angle's
// interior so there is no ambiguity about WHICH angle is meant.
export function sectorPath(cx: number, cy: number, r: number, a1: number, a2: number): string {
  let d = a2 - a1;
  while (d < -180) d += 360;
  while (d > 180) d -= 360;
  const end = a1 + d;
  const rad = (v: number) => (v * Math.PI) / 180;
  const x1 = cx + r * Math.cos(rad(a1));
  const y1 = cy + r * Math.sin(rad(a1));
  const x2 = cx + r * Math.cos(rad(end));
  const y2 = cy + r * Math.sin(rad(end));
  const sweep = d > 0 ? 1 : 0;
  return `M ${cx} ${cy} L ${x1} ${y1} A ${r} ${r} 0 0 ${sweep} ${x2} ${y2} Z`;
}

// Congruence tick marks across the midpoint of a segment.
export function Ticks({ x1, y1, x2, y2, count, color }: { x1: number; y1: number; x2: number; y2: number; count: number; color: string }) {
  const mx = (x1 + x2) / 2;
  const my = (y1 + y2) / 2;
  const ang = Math.atan2(y2 - y1, x2 - x1);
  const px = Math.cos(ang + Math.PI / 2);
  const py = Math.sin(ang + Math.PI / 2);
  const ux = Math.cos(ang);
  const uy = Math.sin(ang);
  const marks = [];
  for (let i = 0; i < count; i++) {
    const off = (i - (count - 1) / 2) * 5;
    marks.push(
      <line
        key={i}
        x1={mx + ux * off - px * 5}
        y1={my + uy * off - py * 5}
        x2={mx + ux * off + px * 5}
        y2={my + uy * off + py * 5}
        stroke={color}
        strokeWidth={1.6}
      />
    );
  }
  return <>{marks}</>;
}

// The marks of parallel sides: `count` small chevrons at the middle, or a
// little past it when congruence ticks already sit there.
function ParallelMarks({ x1, y1, x2, y2, count, color, shift }: { x1: number; y1: number; x2: number; y2: number; count: number; color: string; shift: boolean }) {
  const deg = (Math.atan2(y2 - y1, x2 - x1) * 180) / Math.PI;
  const t = shift ? 0.66 : 0.5;
  return (
    <g transform={`translate(${x1 + (x2 - x1) * t}, ${y1 + (y2 - y1) * t}) rotate(${deg})`} fill="none" stroke={color} strokeWidth={1.6}>
      {Array.from({ length: count }, (_, i) => {
        const x = (i - (count - 1) / 2) * 5 + 2;
        return <path key={i} d={`M ${x - 5} -4.5 L ${x} 0 L ${x - 5} 4.5`} />;
      })}
    </g>
  );
}

// ---------------------------------------------------------------------------
// The static diagram
// ---------------------------------------------------------------------------

// Spec authors write "accent"/"blue" as semantic colors; anything else is a
// raw CSS color passed to the SVG stroke.
function resolveColor(c: string | undefined, fallback: string): string {
  if (!c) return fallback;
  if (c === "accent") return GEO_ACCENT;
  if (c === "blue") return GEO_BLUE;
  return c;
}

type Pt = { x: number; y: number };
const isRound = (o: GeoObjectSpec): o is GeoRoundSpec => o.kind === "circle" || o.kind === "arc" || o.kind === "polygon";

// The outline of a circle, arc or polygon in diagram units, in short steps.
// Everything that has to keep clear of the shape works from this.
export function roundOutline(o: GeoRoundSpec, get: (id: string) => Pt): Pt[] {
  if (o.kind === "polygon") {
    const ps = o.points.map(get);
    return [...ps, ps[0]];
  }
  const c = get(o.at);
  const [a, b] = o.kind === "circle" ? [0, 360] : [o.start, o.end];
  const n = Math.max(2, Math.ceil(Math.abs(b - a) / 7.5));
  const out: Pt[] = [];
  for (let i = 0; i <= n; i++) {
    const t = ((a + ((b - a) * i) / n) * Math.PI) / 180;
    out.push({ x: c.x + o.r * Math.cos(t), y: c.y + (o.ry ?? o.r) * Math.sin(t) });
  }
  if (o.kind === "arc" && o.sector) return [c, ...out, c];
  return out;
}

export default function GeoDiagram({ spec }: { spec: GeoDiagramSpec }) {
  const { lang } = useLang();
  const { points, objects, hidePoints = [], height = 200 } = spec;
  // entrance choreography timing: each object draws in ~0.1s after the last;
  // point dots and labels pop once the strokes are on screen
  const delay = (i: number, extra = 0) => ({ animationDelay: `${(i * 0.1 + extra).toFixed(2)}s` } as React.CSSProperties);
  const dotDelay = objects.length * 0.1 + 0.15;
  const byId = new Map(points.map((p) => [p.id, p]));
  const get = (id: string): GeoPointSpec => byId.get(id) ?? { id, x: 0, y: 0 };

  // Bounding box in diagram units, padded.
  const rounds = objects.filter(isRound).map((o) => roundOutline(o, get));
  const xs = [...points, ...rounds.flat()].map((p) => p.x);
  const ys = [...points, ...rounds.flat()].map((p) => p.y);
  const minX = Math.min(...xs) - 1.2;
  const maxX = Math.max(...xs) + 1.2;
  const minY = Math.min(...ys) - 1.2;
  const maxY = Math.max(...ys) + 1.2;

  const W = 320;
  const scale = Math.min(W / (maxX - minX), height / (maxY - minY));
  const H = Math.min(height, (maxY - minY) * scale + 8);

  // diagram units (y up) -> svg px (y down)
  const px = (x: number) => (x - minX) * scale;
  const py = (y: number) => H - (y - minY) * scale;

  // Direction of ray at->through, in SVG degrees.
  const dirDeg = (at: GeoPointSpec, through: GeoPointSpec) =>
    (Math.atan2(py(through.y) - py(at.y), px(through.x) - px(at.x)) * 180) / Math.PI;

  // Figure centroid in screen px — side labels sit on the side of their
  // segment that faces AWAY from it, i.e. outside the figure.
  const cxAll = points.reduce((s, p) => s + px(p.x), 0) / Math.max(points.length, 1);
  const cyAll = points.reduce((s, p) => s + py(p.y), 0) / Math.max(points.length, 1);

  const sidePos = (x1: number, y1: number, x2: number, y2: number, label: string, marked = false) => {
    const len = Math.hypot(x2 - x1, y2 - y1);
    if (len < 1) return null;
    // Halfway along, unless a lettered point is there (a midpoint M).
    const spot = (t: number) => ({ x: x1 + (x2 - x1) * t, y: y1 + (y2 - y1) * t });
    const taken = (q: { x: number; y: number }) =>
      points.some((p) => p.label !== "" && !hidePoints.includes(p.id) && Math.hypot(px(p.x) - q.x, py(p.y) - q.y) < 16);
    const { x: mx, y: my } = [0.5, 0.27, 0.73].map(spot).find((q) => !taken(q)) ?? spot(0.5);
    let nx = -(y2 - y1) / len;
    let ny = (x2 - x1) / len;
    if (nx * (mx - cxAll) + ny * (my - cyAll) < 0) {
      nx = -nx;
      ny = -ny;
    }
    // Clear of the line by the label's own size in that direction.
    const off = (marked ? 9 : 6) + Math.abs(nx) * (label.length * 3.2 + 1) + Math.abs(ny) * 7;
    return { x: mx + nx * off, y: my + ny * off + 4 };
  };
  const sideLabel = (x1: number, y1: number, x2: number, y2: number, label: string, color: string, i: number, marked = false) => {
    const at = sidePos(x1, y1, x2, y2, label, marked);
    if (!at) return null;
    return (
      <text
        className="gm-fade"
        style={delay(i, 0.3)}
        x={at.x}
        y={at.y}
        fontSize="12.5"
        textAnchor="middle"
        fontFamily="var(--font-book), serif"
        fill={color}
      >
        {label}
      </text>
    );
  };

  // The drawn ends of every straight object: rays and lines run 26px past
  // their points to the arrowhead.
  const strokes = objects.flatMap((o) => {
    if (o.kind === "angle" || o.kind === "text") return [];
    if (isRound(o)) {
      const ps = roundOutline(o, get);
      return ps.slice(1).map((q, i) => ({ x1: px(ps[i].x), y1: py(ps[i].y), x2: px(q.x), y2: py(q.y) }));
    }
    const a = get(o.from);
    const b = get(o.to);
    const [x1, y1, x2, y2] = [px(a.x), py(a.y), px(b.x), py(b.y)];
    const len = Math.hypot(x2 - x1, y2 - y1) || 1;
    const ux = ((x2 - x1) / len) * 26;
    const uy = ((y2 - y1) / len) * 26;
    const back = o.kind === "line" ? 1 : 0;
    const fwd = o.kind === "segment" ? 0 : 1;
    return [{ x1: x1 - ux * back, y1: y1 - uy * back, x2: x2 + ux * fwd, y2: y2 + uy * fwd }];
  });

  // A point's letter goes in the widest gap between the lines meeting there,
  // so it never sits on one. (Authored labelDx/labelDy are ignored: they threw
  // letters far from their points, and this places every one of them better.)
  const labelHalf = (text: string) => text.length * 3.4 + 1;
  const pointLabel = (p: GeoPointSpec): { x: number; y: number } => {
    const x = px(p.x);
    const y = py(p.y);
    const dirs: number[] = [];
    for (const s of strokes) {
      const L = Math.hypot(s.x2 - s.x1, s.y2 - s.y1);
      if (L < 1) continue;
      const t = ((x - s.x1) * (s.x2 - s.x1) + (y - s.y1) * (s.y2 - s.y1)) / L;
      const off = Math.abs((x - s.x1) * (s.y2 - s.y1) - (y - s.y1) * (s.x2 - s.x1)) / L;
      if (off > 2 || t < -2 || t > L + 2) continue;
      const deg = (Math.atan2(s.y2 - s.y1, s.x2 - s.x1) * 180) / Math.PI;
      if (t < L - 3) dirs.push((deg + 360) % 360);
      if (t > 3) dirs.push((deg + 180 + 360) % 360);
    }
    let best = 315; // nothing meets here: up and to the right
    if (dirs.length) {
      dirs.sort((a, b) => a - b);
      let gap = -1;
      dirs.forEach((d, i) => {
        const g = (i + 1 < dirs.length ? dirs[i + 1] : dirs[0] + 360) - d;
        const mid = (d + g / 2) % 360;
        // On a tie (a point on a straight line) prefer the side above it.
        const score = g + (Math.sin((mid * Math.PI) / 180) < 0 ? 1 : 0);
        if (score > gap) {
          gap = score;
          best = mid;
        }
      });
    }
    const extra = Math.max(0, labelHalf(p.label ?? p.id) - 5);
    const place = (deg: number) => ({
      x: x + Math.cos((deg * Math.PI) / 180) * (13 + extra),
      y: y + Math.sin((deg * Math.PI) / 180) * 14,
    });
    // Lines that merely pass nearby (an axis, a second edge) count too.
    const room = (deg: number) => {
      const q = place(deg);
      return Math.min(
        ...strokes.map((s) => {
          const [dx, dy] = [s.x2 - s.x1, s.y2 - s.y1];
          const t = Math.max(0, Math.min(1, ((q.x - s.x1) * dx + (q.y - s.y1) * dy) / (dx * dx + dy * dy || 1)));
          return Math.hypot(q.x - s.x1 - dx * t, q.y - s.y1 - dy * t);
        }),
        99,
      );
    };
    if (room(best) < 8) {
      for (let g = 0; g < 360; g += 15) if (room(g) > room(best) + 1) best = g;
    }
    const at = place(best);
    return { x: at.x, y: at.y + 4 };
  };

  // Angle marks sharing a vertex: one that contains another gets a bigger arc,
  // so both arcs and both labels can be read.
  const span = (o: GeoObjectSpec & { kind: "angle" }) => {
    const at = get(o.at);
    const a1 = dirDeg(at, get(o.from));
    let d = dirDeg(at, get(o.to)) - a1;
    while (d < -180) d += 360;
    while (d > 180) d -= 360;
    return { a1, d };
  };
  // An unlabelled 90° mark is a right angle unless the spec says right: false.
  const isRight = (o: GeoObjectSpec & { kind: "angle" }) => o.right ?? (!o.label && Math.abs(Math.abs(span(o).d) - 90) < 0.5);
  const arcs = objects.filter((o): o is GeoObjectSpec & { kind: "angle" } => o.kind === "angle" && !isRight(o));
  const inside = (o: GeoObjectSpec & { kind: "angle" }) => {
    const me = span(o);
    return arcs.filter((q) => {
      if (q === o || q.at !== o.at) return false;
      const it = span(q);
      if (Math.abs(it.d) >= Math.abs(me.d)) return false;
      let rel = it.a1 + it.d / 2 - (me.a1 + me.d / 2);
      while (rel < -180) rel += 360;
      while (rel > 180) rel -= 360;
      return Math.abs(rel) < Math.abs(me.d) / 2;
    });
  };
  // A narrow angle's label moves out to where the opening is wide enough.
  const arcGeom = (o: GeoObjectSpec & { kind: "angle" }) => {
    const { a1, d } = span(o);
    const r = Math.min((o.radius ?? 0.8) * scale, 22) + inside(o).length * 18;
    // With a smaller angle inside, its middle is often a drawn ray: label the
    // part of the arc the smaller angle leaves free.
    const inner = inside(o)[0];
    let at = 0.5;
    if (inner) {
      const it = span(inner);
      let rel = (it.a1 + it.d / 2 - a1) / d;
      while (rel < 0) rel += 360 / Math.abs(d);
      while (rel > 360 / Math.abs(d)) rel -= 360 / Math.abs(d);
      at = rel < 0.5 ? 0.75 : 0.25;
    }
    const mid = ((a1 + d * at) * Math.PI) / 180;
    const half = Math.abs(d / 2) * (Math.PI / 180);
    const vx = px(get(o.at).x);
    const vy = py(get(o.at).y);
    if (half < 0.16) {
      // Too narrow to hold a label at all: set it just outside the arc, on the
      // side facing away from the rest of the figure.
      const sides = [a1 - Math.sign(d) * 24, a1 + d + Math.sign(d) * 24].map((g) => {
        const q = (g * Math.PI) / 180;
        return { x: vx + Math.cos(q) * (r + 12), y: vy + Math.sin(q) * (r + 12) };
      });
      const far = (q: { x: number; y: number }) => Math.hypot(q.x - cxAll, q.y - cyAll);
      const best = far(sides[0]) > far(sides[1]) ? sides[0] : sides[1];
      return { r, x: best.x, y: best.y + 4 };
    }
    const dist = Math.max(r + 11 + ((o.arcs ?? 1) - 1) * 3.5, half < 0.8 ? Math.min(17 / Math.sin(inner ? half / 2 : half), 72) : 0);
    return { r, x: vx + Math.cos(mid) * dist, y: vy + Math.sin(mid) * dist + 4 };
  };

  // Crop to what is drawn: nothing cut off, no empty band around the figure.
  const box = { x1: Infinity, y1: Infinity, x2: -Infinity, y2: -Infinity };
  const cover = (x: number, y: number, hw: number, hh: number) => {
    box.x1 = Math.min(box.x1, x - hw);
    box.x2 = Math.max(box.x2, x + hw);
    box.y1 = Math.min(box.y1, y - hh);
    box.y2 = Math.max(box.y2, y + hh);
  };
  for (const p of points) {
    cover(px(p.x), py(p.y), 5, 5);
    if (hidePoints.includes(p.id) || p.label === "") continue;
    const l = pointLabel(p);
    cover(l.x, l.y - 4, labelHalf(p.label ?? p.id) + 1, 9);
  }
  for (const s of strokes) {
    cover(s.x1, s.y1, 9, 9);
    cover(s.x2, s.y2, 9, 9);
  }
  for (const o of objects) {
    if (isRound(o) || !o.label) continue;
    if (o.kind === "angle") {
      const g = arcGeom(o);
      cover(g.x, g.y - 4, o.label.length * 3.6 + 2, 8);
      continue;
    }
    if (o.kind === "text") {
      cover(px(get(o.at).x), py(get(o.at).y), o.label.length * 3.6 + 2, 8);
      continue;
    }
    const a = get(o.from);
    const b = get(o.to);
    const at = sidePos(px(a.x), py(a.y), px(b.x), py(b.y), o.label, o.kind === "segment" && !!(o.ticks || o.arrows));
    if (at) cover(at.x, at.y - 4, o.label.length * 3.8 + 2, 9);
  }
  const vw = box.x2 - box.x1;
  const vh = box.y2 - box.y1;

  const renderObject = (o: GeoObjectSpec, i: number) => {
    if (o.kind === "text") {
      return (
        <text key={i} className="gm-fade" style={delay(i, 0.3)} x={px(get(o.at).x)} y={py(get(o.at).y) + 4} fontSize="12.5" textAnchor="middle" fontFamily="var(--font-book), serif" fill={resolveColor(o.color, "var(--fg)")}>
          {o.label}
        </text>
      );
    }
    if (o.kind === "angle") {
      const at = get(o.at);
      const a1 = dirDeg(at, get(o.from));
      const a2 = dirDeg(at, get(o.to));
      const color = resolveColor(o.color, GEO_ACCENT);
      const r = (o.radius ?? 0.8) * scale;
      if (isRight(o)) {
        // small square corner
        const rad = (v: number) => (v * Math.PI) / 180;
        const s = Math.min(r, 14);
        const u1 = { x: Math.cos(rad(a1)), y: Math.sin(rad(a1)) };
        const u2 = { x: Math.cos(rad(a2)), y: Math.sin(rad(a2)) };
        const c = { x: px(at.x), y: py(at.y) };
        const p1 = { x: c.x + u1.x * s, y: c.y + u1.y * s };
        const p2 = { x: c.x + (u1.x + u2.x) * s, y: c.y + (u1.y + u2.y) * s };
        const p3 = { x: c.x + u2.x * s, y: c.y + u2.y * s };
        return <path key={i} className="gm-arc-sweep" pathLength={1} style={delay(i)} d={`M ${p1.x} ${p1.y} L ${p2.x} ${p2.y} L ${p3.x} ${p3.y}`} fill="none" stroke={color} strokeWidth={1.6} />;
      }
      const g = arcGeom(o);
      return (
        <g key={i}>
          {Array.from({ length: o.arcs ?? 1 }, (_, k) => (
            <path key={k} className="gm-arc-sweep" pathLength={1} style={delay(i)} d={arcPath(px(at.x), py(at.y), g.r + k * 3.5, a1, a2)} fill="none" stroke={color} strokeWidth={o.arcs ? 1.5 : 1.8} />
          ))}
          {o.label && (
            <text
              className="gm-fade"
              style={delay(i, 0.3)}
              x={g.x}
              y={g.y}
              fontSize="12"
              textAnchor="middle"
              fill={color}
            >
              {o.label}
            </text>
          )}
        </g>
      );
    }

    if (isRound(o)) {
      const c = resolveColor(o.color, "var(--fg-1)");
      const line = {
        fill: o.fill === "paper" ? "var(--bg)" : o.fill ? c : "none",
        fillOpacity: o.fill === true ? 0.16 : undefined,
        stroke: c,
        strokeWidth: 2,
        strokeDasharray: o.dashed ? "5 4" : undefined,
        className: "gm-fade",
        style: delay(i),
      };
      if (o.kind === "polygon") return <polygon key={i} {...line} points={o.points.map((id) => `${px(get(id).x)},${py(get(id).y)}`).join(" ")} />;
      const m = get(o.at);
      if (o.kind === "circle" && o.ry) return <ellipse key={i} {...line} cx={px(m.x)} cy={py(m.y)} rx={o.r * scale} ry={o.ry * scale} />;
      if (o.kind === "circle") return <circle key={i} {...line} cx={px(m.x)} cy={py(m.y)} r={o.r * scale} />;
      const end = (deg: number) => `${px(m.x + o.r * Math.cos((deg * Math.PI) / 180))} ${py(m.y + (o.ry ?? o.r) * Math.sin((deg * Math.PI) / 180))}`;
      const R = o.r * scale;
      const d = `${end(o.start)} A ${R} ${(o.ry ?? o.r) * scale} 0 ${o.end - o.start > 180 ? 1 : 0} 0 ${end(o.end)}`;
      return <path key={i} {...line} d={o.sector ? `M ${px(m.x)} ${py(m.y)} L ${d} Z` : `M ${d}`} />;
    }

    const from = get(o.from);
    const to = get(o.to);
    const color = resolveColor(o.color, "var(--fg-1)");
    const x1 = px(from.x), y1 = py(from.y), x2 = px(to.x), y2 = py(to.y);
    const dash = o.dashed ? "5 4" : undefined;
    const labelColor = o.color ? color : "var(--fg)";

    if (o.kind === "segment") {
      return (
        <g key={i}>
          {o.bare ? null : dash
            ? <line className="gm-fade" style={delay(i)} x1={x1} y1={y1} x2={x2} y2={y2} stroke={color} strokeWidth={2} strokeDasharray={dash} />
            : <line className="gm-arc-sweep" pathLength={1} style={delay(i)} x1={x1} y1={y1} x2={x2} y2={y2} stroke={color} strokeWidth={2} />}
          {o.ticks ? <g className="gm-fade" style={delay(i, 0.3)}><Ticks x1={x1} y1={y1} x2={x2} y2={y2} count={o.ticks} color={color} /></g> : null}
          {o.arrows ? <g className="gm-fade" style={delay(i, 0.3)}><ParallelMarks x1={x1} y1={y1} x2={x2} y2={y2} count={o.arrows} color={color} shift={!!o.ticks} /></g> : null}
          {o.label ? sideLabel(x1, y1, x2, y2, o.label, labelColor, i, !!(o.ticks || o.arrows)) : null}
        </g>
      );
    }
    if (o.kind === "ray") {
      const deg = dirDeg(from, to);
      // arrowhead sits just inside the viewBox edge — draw at `to` extended a bit
      const ax = x2 + Math.cos((deg * Math.PI) / 180) * 26;
      const ay = y2 + Math.sin((deg * Math.PI) / 180) * 26;
      return (
        <g key={i}>
          {dash
            ? <line className="gm-fade" style={delay(i)} x1={x1} y1={y1} x2={ax} y2={ay} stroke={color} strokeWidth={2} strokeDasharray={dash} />
            : <line className="gm-arc-sweep" pathLength={1} style={delay(i)} x1={x1} y1={y1} x2={ax} y2={ay} stroke={color} strokeWidth={2} />}
          <g className="gm-fade" style={delay(i, 0.25)}><ArrowHead x={ax} y={ay} deg={deg} color={color} /></g>
          {o.label ? sideLabel(x1, y1, x2, y2, o.label, labelColor, i) : null}
        </g>
      );
    }
    // line: extend both directions with arrowheads
    const degF = dirDeg(from, to);
    const ax2 = x2 + Math.cos((degF * Math.PI) / 180) * 26;
    const ay2 = y2 + Math.sin((degF * Math.PI) / 180) * 26;
    const ax1 = x1 - Math.cos((degF * Math.PI) / 180) * 26;
    const ay1 = y1 - Math.sin((degF * Math.PI) / 180) * 26;
    return (
      <g key={i}>
        {dash
          ? <line className="gm-fade" style={delay(i)} x1={ax1} y1={ay1} x2={ax2} y2={ay2} stroke={color} strokeWidth={2} strokeDasharray={dash} />
          : <line className="gm-arc-sweep" pathLength={1} style={delay(i)} x1={ax1} y1={ay1} x2={ax2} y2={ay2} stroke={color} strokeWidth={2} />}
        <g className="gm-fade" style={delay(i, 0.25)}><ArrowHead x={ax2} y={ay2} deg={degF} color={color} /></g>
        <g className="gm-fade" style={delay(i, 0.25)}><ArrowHead x={ax1} y={ay1} deg={degF + 180} color={color} /></g>
        {o.label ? sideLabel(x1, y1, x2, y2, o.label, labelColor, i) : null}
      </g>
    );
  };

  return (
    <svg viewBox={`${box.x1} ${box.y1} ${vw} ${vh}`} width="100%" style={{ maxWidth: Math.round(vw * 1.06) }} role="img" aria-label={chrome("Geometry diagram", lang)}>
      {objects.map(renderObject)}
      {points
        .filter((p) => !hidePoints.includes(p.id) && p.label !== "")
        .map((p) => {
          const l = pointLabel(p);
          return (
            <g key={p.id} className="gm-fade" style={{ animationDelay: `${dotDelay.toFixed(2)}s` }}>
              <PointDot x={px(p.x)} y={py(p.y)} />
              <text x={l.x} y={l.y} textAnchor="middle" fontSize="13" fontStyle="italic" fontFamily="var(--font-book), serif" fill="var(--fg)">
                {p.label ?? p.id}
              </text>
            </g>
          );
        })}
    </svg>
  );
}
