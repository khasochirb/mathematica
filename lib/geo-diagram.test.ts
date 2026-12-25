import { describe, expect, it } from "vitest";
import { createElement } from "react";
import { renderToStaticMarkup } from "react-dom/server";
import GeoDiagram, { roundOutline } from "@/components/genmath/interactive/GeoDiagram";
import type { GeoDiagramSpec } from "@/lib/genmath-interactive";

const at = () => ({ x: 0, y: 0 });
const draw = (spec: GeoDiagramSpec) => renderToStaticMarkup(createElement(GeoDiagram, { spec }));

describe("circles, arcs and polygons in GeoDiagram", () => {
  it("outlines a circle, a sector and a polygon", () => {
    const c = roundOutline({ kind: "circle", at: "O", r: 5 }, at);
    expect(c.every((p) => Math.abs(Math.hypot(p.x, p.y) - 5) < 1e-9)).toBe(true);
    const s = roundOutline({ kind: "arc", at: "O", r: 2, start: 0, end: 90, sector: true }, at);
    expect(s[0]).toEqual({ x: 0, y: 0 });
    expect(s[s.length - 2].y).toBeCloseTo(2);
  });

  it("draws real shapes, and the crop holds the whole circle", () => {
    const svg = draw({
      points: [{ id: "O", x: 0, y: 0 }, { id: "A", x: 4, y: 0 }],
      objects: [{ kind: "circle", at: "O", r: 4 }, { kind: "arc", at: "O", r: 4, start: 20, end: 290, sector: true, fill: true }],
    });
    expect(svg).not.toContain("NaN");
    const r = Number(/<circle[^>]*class="gm-fade"[^>]*/.exec(svg)![0].match(/ r="([\d.]+)"/)![1]);
    const [, , w, h] = /viewBox="([^"]+)"/.exec(svg)![1].split(" ").map(Number);
    expect(Math.min(w, h)).toBeGreaterThan(2 * r);
    expect(svg).toMatch(/A [\d.]+ [\d.]+ 0 1 0 /); // 270 degrees is the long way round
  });

  it("draws the marks geometry needs: free text, parallel sides, equal angles, ellipses", () => {
    const svg = draw({
      points: [{ id: "A", x: 0, y: 0 }, { id: "B", x: 5, y: 0 }, { id: "C", x: 2, y: 4 }, { id: "n", x: 2.4, y: 1.4 }],
      hidePoints: ["n"],
      objects: [
        { kind: "segment", from: "A", to: "B", arrows: 2, ticks: 1, label: "8" },
        { kind: "angle", at: "A", from: "B", to: "C", arcs: 3 },
        { kind: "text", at: "n", label: "S = 24" },
        { kind: "circle", at: "A", r: 2, ry: 1 },
        { kind: "arc", at: "A", r: 3, ry: 1, start: 180, end: 360, dashed: true },
      ],
    });
    expect(svg).not.toContain("NaN");
    expect(svg).toContain("S = 24");
    expect(svg.match(/L -?\d[\d.]* 0 L/g)).toHaveLength(2); // two chevrons
    expect(svg.match(/<path class="gm-arc-sweep"/g)).toHaveLength(3); // three arcs
    const [rx, ry] = /<ellipse[^>]*rx="([\d.]+)" ry="([\d.]+)"/.exec(svg)!.slice(1).map(Number);
    expect(rx / ry).toBeCloseTo(2);
  });
});
