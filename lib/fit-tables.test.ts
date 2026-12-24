import { describe, expect, it } from "vitest";
import { fitZoom } from "./fit-tables";

describe("fitZoom", () => {
  it("leaves a table that fits alone", () => {
    expect(fitZoom(300, 304)).toBe(1);
    expect(fitZoom(304, 304)).toBe(1);
  });
  it("shrinks a wide one to at most its column", () => {
    for (const w of [305, 340, 421, 700]) expect(w * fitZoom(w, 304)).toBeLessThanOrEqual(304);
  });
  it("does nothing while the column has no width yet", () => {
    expect(fitZoom(300, 0)).toBe(1);
  });
});
