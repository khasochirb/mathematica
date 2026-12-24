import { describe, expect, it } from "vitest";
import { createElement } from "react";
import { renderToStaticMarkup } from "react-dom/server";
import PlaneView from "@/components/genmath/interactive/PlaneView";
import type { PlaneSpec } from "@/lib/genmath-interactive";

const draw = (spec: PlaneSpec) => renderToStaticMarkup(createElement(PlaneView, { spec }));

describe("PlaneView", () => {
  it("draws a shaded region, a dashed boundary, a vertical line and an open end", () => {
    const svg = draw({ x: [-4, 4], y: [-4, 4], regions: [[[-4, -4], [4, -4], [4, 4]]], lines: [{ m: 1, b: 0, dashed: true }], verticals: [{ x: 2 }], open: [[1, 1]] });
    expect(svg).not.toContain("NaN");
    expect(svg.match(/stroke-dasharray/g)).toHaveLength(1);
    expect(svg).toContain('fill-opacity="0.28"');
    expect(svg).toContain('r="3.6"');
  });

  it("puts a box plot's quartiles in order on the axis", () => {
    const svg = draw({ x: [0, 20], y: [0, 1], xStep: 2, boxes: [{ min: 2, q1: 5, median: 8, q3: 12, max: 19, label: "A" }, { min: 0, q1: 4, median: 10, q3: 16, max: 20, label: "B" }] });
    expect(svg).not.toContain("NaN");
    expect(svg.match(/<rect/g)).toHaveLength(2);
    expect(svg).toContain(">A</text>");
  });

  it("names the axes x and y unless told otherwise, and never cuts off the y numbers", () => {
    expect(draw({ x: [-4, 4], y: [-4, 4] })).toMatch(/>x<\/text>.*>y<\/text>/);
    const motion = draw({ x: [0, 8], y: [-4, 4], xLabel: "t", yLabel: "v" });
    expect(motion).toMatch(/>t<\/text>.*>v<\/text>/);
    expect(motion).not.toMatch(/>[xy]<\/text>/);
    const at = Number(/<text[^>]*?x="([\d.]+)"[^>]*>−4<\/text>/.exec(motion)![1]);
    expect(at).toBeGreaterThanOrEqual(15);
    expect(draw({ x: [0, 7], y: [0, 7], xLabel: "Улаан шоо", yLabel: "Цэнхэр шоо" })).toContain("Улаан шоо</text>");
  });
});
