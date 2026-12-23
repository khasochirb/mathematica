"use client";

import katex from "katex";
import "katex/dist/katex.min.css";

interface MathTextProps {
  text: string;
  className?: string;
}

// A literal dollar sign is written as `\$` in source. We swap it for a private-
// use sentinel BEFORE the math split so it can never be mistaken for a `$...$`
// delimiter, then restore it (as a plain `$` in text, or `\$` inside KaTeX).
// Strings without `\$` are untouched, so existing math content is unaffected.
const DOLLAR_SENTINEL = "";

// A block of `| a | b |` lines with a `| --- | --- |` rule under the first.
const TABLE = /((?:^|\n)[ \t]*\|[^\n]*\n[ \t]*\|[ \t]*:?-{3,}[^\n]*(?:\n[ \t]*\|[^\n]*)*)/;

/** Cells of one row. A bar inside `$…$` is maths, not a border. */
const cells = (row: string) =>
  row
    .trim()
    .replace(/^\||\|$/g, "")
    .replace(/\$[^$]*\$/g, (m) => m.replace(/\|/g, "\uE001"))
    .split("|")
    .map((c) => c.replace(/\uE001/g, "|").trim());

/** Spans, not <table>: statements are often printed inside a <p>. */
function TextTable({ source }: { source: string }) {
  const [head, , ...body] = source.trim().split("\n");
  return (
    <span role="table" className="text-table">
      {[head, ...body].map((row, r) => (
        <span role="row" key={r}>
          {cells(row).map((c, i) => (
            <span role={r === 0 ? "columnheader" : "cell"} key={i}>
              <MathText text={c} />
            </span>
          ))}
        </span>
      ))}
    </span>
  );
}

export default function MathText({ text, className = "" }: MathTextProps) {
  if (TABLE.test(text)) {
    return (
      <span className={className}>
        {text.split(TABLE).map((part, i) =>
          i % 2 ? <TextTable key={i} source={part} /> : part.trim() ? <MathText key={i} text={part.trim()} /> : null,
        )}
      </span>
    );
  }
  const escaped = text.replace(/\\\$/g, DOLLAR_SENTINEL);

  // Split on display math ($$...$$), inline math ($...$), and bold (**...**).
  // Display-math alternative comes first so the longer pattern wins leftmost-first
  // alternation on `$$...$$` strings (otherwise the inline `$...$` alternative would
  // steal the leading `$` and leave a stray trailing `$$` after the match).
  const parts = escaped.split(/(\$\$[^$]+\$\$|\$[^$]+\$|\*\*[^*]+\*\*)/g);
  // Plain text renders raw, so LaTeX-style escapes that are harmless inside
  // math ("20\%") would show their backslash. Unescape them in text segments;
  // math segments keep the escape for KaTeX.
  // A unit such as km/h does not break after its slash (U+2060 joins without a gap).
  const restoreText = (s: string) =>
    s.split(DOLLAR_SENTINEL).join("$").replace(/\\([%#&])/g, "$1").replace(/(км|km|м|m|л)\/(?=[а-яa-z])/gi, "$1/\u2060");
  // An opening bar before a minus: |-3| reads as a sign, not a subtraction.
  const restoreMath = (s: string) => s.split(DOLLAR_SENTINEL).join("\\$").replace(/(^|[=(<>+\-|\s,]|\\cdot)\|-(?=[\da-z\\])/g, "$1|{-}");

  // What follows a formula with no space (a full stop, a case ending) stays on
  // its line. A long formula keeps its own line breaks, so it is left alone.
  const glyphs = (part: string) => part.replace(/\\[a-zA-Z]+/g, "x").replace(/[{}^_\s$]/g, "").length;
  const tails = parts.map((part, i) => {
    const next = parts[i + 1] ?? "";
    if (!/^\$[^$]/.test(part) || /^(\$|\*\*)/.test(next)) return "";
    return glyphs(part) <= 20 ? next.match(/^\S{1,8}(?=\s|$)/)?.[0] ?? "" : "";
  });
  // An opening quote or bracket stays with the short formula after it.
  const heads = parts.map((part, i) =>
    i > 0 && /^\$[^$]/.test(part) && glyphs(part) <= 20 && !/^(\$|\*\*)/.test(parts[i - 1]) ? parts[i - 1].match(/(?:^|\s)([«(“])$/)?.[1] ?? "" : "",
  );

  return (
    <span className={className}>
      {parts.map((part, i) => {
        if (part.startsWith("$$") && part.endsWith("$$")) {
          const latex = restoreMath(part.slice(2, -2));
          try {
            const html = katex.renderToString(latex, {
              throwOnError: false,
              displayMode: true,
            });
            return (
              <span key={i} dangerouslySetInnerHTML={{ __html: html }} />
            );
          } catch {
            return <code key={i} className="text-red-400">{latex}</code>;
          }
        }
        if (part.startsWith("$") && part.endsWith("$")) {
          const latex = restoreMath(part.slice(1, -1));
          try {
            const html = katex.renderToString(latex, {
              throwOnError: false,
              displayMode: false,
            });
            const math = <span key={i} dangerouslySetInnerHTML={{ __html: html }} />;
            // A short formula never breaks inside: "y =" at the end of a line and
            // "6x + 40" on the next is hard to read.
            return tails[i] || glyphs(part) <= 20 ? <span key={i} style={{ whiteSpace: "nowrap" }}>{heads[i]}{math}{restoreText(tails[i])}</span> : math;
          } catch {
            return <code key={i} className="text-red-400">{latex}{tails[i]}</code>;
          }
        }
        if (part.startsWith("**") && part.endsWith("**")) {
          return <strong key={i}>{restoreText(part.slice(2, -2))}</strong>;
        }
        return <span key={i}>{restoreText(part.slice(i > 0 ? tails[i - 1].length : 0, part.length - (heads[i + 1] ?? "").length))}</span>;
      })}
    </span>
  );
}
