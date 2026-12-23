import { createElement } from "react";
import { renderToStaticMarkup } from "react-dom/server";
import { describe, expect, it } from "vitest";
import MathText from "@/components/esh/MathText";
import { getSatBankTopic } from "./bank-data";

const html = (text: string) => renderToStaticMarkup(createElement(MathText, { text }));

describe("tables in a problem", () => {
  it("draws a table, with the text around it", () => {
    const h = html("Costs:\n\n| Tickets | Cost |\n| --- | --- |\n| $4$ | $|x|$ |\n\nIs it proportional?");
    expect(h.match(/role="row"/g)).toHaveLength(2);
    expect(h.match(/role="cell"/g)).toHaveLength(2);
    expect(h).not.toContain("---");
    expect(h).toContain("Is it proportional?");
  });
  it("keeps an empty corner cell", () => {
    expect(html("|  | Passed |\n| --- | --- |\n| Studied | $1$ |").match(/role="columnheader"/g)).toHaveLength(2);
  });
  it("leaves no raw table in any SAT problem", () => {
    const tables = getSatBankTopic().forms.flatMap((f) => f.variants).filter((v) => v.statement.includes("| ---"));
    expect(tables.length).toBeGreaterThan(50);
    for (const v of tables) expect(html(v.statement), v.id).not.toContain("---");
  });
});
