#!/usr/bin/env python3
"""Problem-bank integrity gate.

For every subject in data/problembank/*.json asserts:
  - subject has slug/title/titleMn/blurb, a non-empty units[] (course spine),
    and >= 1 form;
  - every form has id/title/skill, level in {1,2,3}, a `unit` that exists in
    units[], and >= 4 variants (the miss->similar mechanic needs siblings);
  - every unit in units[] has >= 1 form and >= 24 variants (a unit page must
    be a real collection, not a stub);
  - every variant has a unique id, statement, exactly 4 DISTINCT options,
    a valid correctIndex, a non-empty explanation, and a NON-EMPTY check[];
  - every check string sympifies to True.

No bank problem ships without a passing sympy hard-assert.
Run: npm run verify:bank
"""
import glob
import json
import os
import re
import sys

from sympy import sympify

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = sorted(glob.glob(os.path.join(ROOT, "data", "problembank", "*.json")))

failures = []
topics = forms = variants = checks_run = concepts = 0
seen_ids = set()

# --- Render safety (mirrors components/esh/MathText.tsx) -------------------
# The same three defect classes verify-genmath.py gates for, which the bank
# was never checked against:
#   1. A **bold** run containing a complete $...$ pair. MathText's splitter is
#      leftmost-first, so the run matches AS BOLD and the math renders as
#      literal dollar signs. (A lone $ in bold is currency and is fine.)
#   2. A glyph KaTeX cannot draw inside math (₮, ✗) — it emits a blank box and
#      a console warning, not an error node, so nothing else would catch it.
#   3. An odd number of unescaped $, i.e. a delimiter left open.
# `check` strings are skipped: they are sympy source and are never rendered.
MATHTEXT_TOKEN = re.compile(r"(\$\$[^$]+\$\$|\$[^$]+\$|\*\*[^*]+\*\*)")
MATH_PAIR = re.compile(r"\$\$[^$]+\$\$|\$[^$]+\$")
DOLLAR_SENTINEL = "\x00"
UNRENDERABLE_IN_MATH = "₮✗"
render_strings = 0


def check_render_safety(label, node):
    global render_strings
    if isinstance(node, str):
        render_strings += 1
        protected = node.replace("\\$", DOLLAR_SENTINEL)
        if protected.count("$") % 2 != 0:
            failures.append(f"{label}: odd number of $ delimiters: {node[:70]!r}")
        for tok in MATHTEXT_TOKEN.findall(protected):
            shown = tok.replace(DOLLAR_SENTINEL, "\\$")[:70]
            if tok.startswith("**") and MATH_PAIR.search(tok[2:-2]):
                failures.append(f"{label}: bold run swallows inline math: {shown!r}")
            elif tok.startswith("$") and any(c in tok for c in UNRENDERABLE_IN_MATH):
                failures.append(f"{label}: character KaTeX cannot draw inside math: {shown!r}")
        # 4. A LaTeX escape sitting OUTSIDE math. `money()` emits a thin space
        # (`3\,000`), and if the caller forgets to wrap it in $...$ the reader
        # sees a literal backslash-comma. This shipped twice — once in the
        # Grade 5 bank, once in Grade 6 — so it is now mechanical.
        outside = MATHTEXT_TOKEN.sub(" ", protected).replace("\\$", " ")
        if "\\" in outside:
            frag = outside[max(0, outside.index("\\") - 25):outside.index("\\") + 25]
            failures.append(
                f"{label}: LaTeX outside math (wrap it in $...$): {frag.strip()!r}")
    elif isinstance(node, dict):
        for key, value in node.items():
            if key == "check":
                continue
            check_render_safety(label, value)
    elif isinstance(node, list):
        for value in node:
            check_render_safety(label, value)

for path in FILES:
    with open(path) as fh:
        t = json.load(fh)
    topics += 1
    slug = t.get("slug", os.path.basename(path))
    check_render_safety(os.path.basename(path), t)
    for field in ("slug", "title", "titleMn", "blurb"):
        if not t.get(field):
            failures.append(f"{slug}: missing topic field '{field}'")
    units = t.get("units") or []
    if not units:
        failures.append(f"{slug}: missing units[] — subjects must mirror the course spine")
    unit_ids = [u.get("id") for u in units]
    for u in units:
        if not u.get("id") or not u.get("title"):
            failures.append(f"{slug}: unit missing id/title: {u!r}")
    unit_variant_count = {uid: 0 for uid in unit_ids}
    unit_form_count = {uid: 0 for uid in unit_ids}
    # A form's questions, so two forms cannot ship the same drill twice.
    form_statements = {}
    if not t.get("forms"):
        failures.append(f"{slug}: no forms")
        continue
    for f in t["forms"]:
        forms += 1
        fid = f"{slug}/{f.get('id', '<no-id>')}"
        for field in ("id", "title", "skill"):
            if not f.get(field):
                failures.append(f"{fid}: missing form field '{field}'")
        if f.get("level") not in (1, 2, 3):
            failures.append(f"{fid}: level must be 1..3, got {f.get('level')!r}")
        if f.get("unit") not in unit_ids:
            failures.append(f"{fid}: unit {f.get('unit')!r} not in subject units[]")
        else:
            unit_form_count[f["unit"]] += 1
            unit_variant_count[f["unit"]] += len(f.get("variants", []))
        vs = f.get("variants", [])
        form_statements[f.get("id")] = frozenset(
            v.get("statement", "") for v in vs)
        if len(vs) < 4:
            failures.append(f"{fid}: needs >= 4 variants for miss->similar, has {len(vs)}")
        for v in vs:
            variants += 1
            vid = f"{fid}/{v.get('id', '<no-id>')}"
            if not v.get("id"):
                failures.append(f"{vid}: missing id")
            elif v["id"] in seen_ids:
                failures.append(f"{vid}: duplicate variant id")
            else:
                seen_ids.add(v["id"])
            if sum(c.isalnum() for c in v.get("statement") or "") < 3:
                failures.append(f"{vid}: missing statement")
            opts = v.get("options")
            if not isinstance(opts, list) or len(opts) != 4:
                failures.append(f"{vid}: needs exactly 4 options")
            elif len(set(opts)) != 4:
                failures.append(f"{vid}: options not distinct: {opts}")
            ci = v.get("correctIndex")
            if not isinstance(ci, int) or not (0 <= ci <= 3):
                failures.append(f"{vid}: bad correctIndex {ci!r}")
            if not v.get("explanation"):
                failures.append(f"{vid}: missing explanation")
            # Tutoring fields (optional). When present they must be usable: the
            # runner trusts whyWrong to line up with the options and to be
            # empty exactly at the answer.
            if "hints" in v and (not isinstance(v["hints"], list) or not v["hints"] or not all(isinstance(h, str) and h.strip() for h in v["hints"])):
                failures.append(f"{vid}: hints must be a non-empty list of strings")
            if "steps" in v:
                st = v["steps"]
                if not isinstance(st, list) or len(st) < 2 or not all(isinstance(x, dict) and str(x.get("do", "")).strip() for x in st):
                    failures.append(f"{vid}: steps must be 2+ objects with a 'do'")
            if "whyWrong" in v:
                ww = v["whyWrong"]
                if not isinstance(ww, list) or not isinstance(opts, list) or len(ww) != len(opts):
                    failures.append(f"{vid}: whyWrong must align with the options")
                elif isinstance(ci, int):
                    for i, w in enumerate(ww):
                        if (i == ci) != (w is None):
                            failures.append(f"{vid}: whyWrong[{i}] must be null only at correctIndex")
            fig = v.get("figure") or {}
            if fig.get("mode") == "geo":  # a wrong shape here crashes the page that shows it
                g = fig.get("geo") or {}
                ids = {p.get("id") for p in g.get("points", [])}
                objs = g.get("objects")
                def drawable(o):  # exactly the shapes GeoDiagram.tsx draws
                    k = o.get("kind")
                    if k in ("circle", "arc"):
                        size = isinstance(o.get("r"), (int, float)) and o["r"] > 0
                        return o.get("at") in ids and size and (k == "circle" or (isinstance(o.get("start"), (int, float)) and isinstance(o.get("end"), (int, float)) and 0 < o["end"] - o["start"] < 360))
                    if k == "polygon":
                        return len(o.get("points") or []) >= 3 and set(o["points"]) <= ids
                    if k == "text":
                        return o.get("at") in ids and bool(str(o.get("label") or "").strip())
                    need = ("at", "from", "to") if k == "angle" else ("from", "to")
                    return k in ("segment", "ray", "line", "angle") and all(o.get(e) in ids for e in need)
                dots = ids - set(g.get("hidePoints") or [])  # a board of dots needs no lines
                if not isinstance(objs, list) or not (objs or len(dots) > 1) or not all(drawable(o) for o in objs):
                    failures.append(f"{vid}: geo figure needs objects with a kind, between named points")
            chks = v.get("check")
            # A question about an idea ("does this prove a cause?") has nothing
            # to compute. It must say so, only a kind that asks for words may,
            # and the total is printed, so the flag cannot hide sums.
            if v.get("concept") is True:
                concepts += 1
                if chks or v.get("type") not in ("recall", "explain", "open", "find-the-mistake"):
                    failures.append(f"{vid}: concept is only for a worded question with no check[]")
                continue
            if not isinstance(chks, list) or len(chks) == 0:
                failures.append(f"{vid}: empty check[] — every answer must be sympy-verified")
                continue
            for expr in chks:
                checks_run += 1
                try:
                    result = sympify(expr)
                except Exception as e:  # noqa: BLE001
                    failures.append(f"{vid}: check did not sympify: {expr!r} ({e})")
                    continue
                try:
                    ok = bool(result) is True
                except TypeError:
                    ok = False
                if not ok:
                    failures.append(f"{vid}: check is NOT True: {expr!r} -> {result!r}")
    # Two forms whose question sets are identical are one form wearing two
    # names: the unit LOOKS covered, the student gets the same drill twice,
    # and a per-unit form count cannot tell the difference. This happened
    # while filling out Grade 12 — six new forms pointed at generators the
    # existing forms already used, and nothing else would have caught it.
    seen_sets = {}
    for fid_, stmts in form_statements.items():
        if not stmts:
            continue
        if stmts in seen_sets:
            failures.append(
                f"{slug}/{fid_}: identical questions to {seen_sets[stmts]} — "
                f"a second form must drill something new")
        else:
            seen_sets[stmts] = fid_

    for uid in unit_ids:
        if unit_form_count.get(uid, 0) == 0:
            failures.append(f"{slug}/{uid}: unit has NO forms — every unit needs a collection")
        elif unit_variant_count.get(uid, 0) < 24:
            failures.append(f"{slug}/{uid}: unit has only {unit_variant_count[uid]} problems (< 24)")

print(f"verify:bank — subjects: {topics}, forms: {forms}, variants: {variants}, "
      f"sympy checks run: {checks_run}, "
      f"worded questions with nothing to compute: {concepts}, render-safety strings: {render_strings}")
if failures:
    for f in failures:
        print(f"  ✗ {f}")
    print(f"  {len(failures)} FAILURE(S)")
    sys.exit(1)
print("  ✓ all checks passed")
