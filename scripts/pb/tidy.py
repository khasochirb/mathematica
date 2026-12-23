"""Typesetting tidy for generated bank maths (content audit, 23 Dec 2026).

Generators interpolate signed numbers into templates, which leaves artefacts
a teacher would never write: `x - -4`, `2 \\cdot -3`, `1x^2`, `x^2 - 0x - 9`,
`--1`. This pass rewrites them inside $...$ only, deterministically and
idempotently, so it can run on the English after every build AND on the
Mongolian tables at assembly (they share maths byte for byte; see
scripts/i18n/mn_bank.py).

Two styles, by field:
  * statements and options are SIMPLIFIED: `x - -4` -> `x + 4`, as a textbook
    prints the expression;
  * explanations BRACKET substituted negatives: `2 - -4` -> `2 - (-4)`,
    `2 \\cdot -3` -> `2 \\cdot (-3)`, so the substitution stays visible.

`-a^2` written where `(-a)^2` is meant is a real mathematical error, but the
same string can be deliberate teaching (`-3^2 = -9`), so it is fixed only in
the forms listed in NEG_POWER_FORMS, each checked by hand.

Never touches check[] (sympy strings, not shown to students).
"""
import re

MATH = re.compile(r"\$\$[^$]+\$\$|\$[^$]+\$")

NUM = r"\d+(?:\.\d+)?"
FRAC = r"\\d?frac\{[^{}]*\}\{[^{}]*\}"
# A bare signed number or fraction, optionally with an exponent, not followed
# by a letter or command (that would make it a term like -3k).
OPERAND = rf"(?:{FRAC}|{NUM}(?:\^\{{[^{{}}]*\}}|\^\d)?)(?![\w.\\(])"
# A term with a variable: -3k, -1h, -8x, -2\vec{v}
TERM = rf"{NUM}(?=[a-zA-Z\\(])"

# Forms whose explanations write -a^2 meaning (-a)^2 (audited 23 Dec 2026).
NEG_POWER_FORMS = {
    "G12-LC5", "IBHL-G1", "g11-modulus", "G12-VC2", "g10-formula", "g10-discriminant",
    "g11-complex-roots", "im2-complex-roots", "im2-vertex-by-completing",
    "im2-quadratic-formula", "g11-geometric-term", "chain-rule-power",
}

def _is_unary(s, i):
    """Is the '-' at s[i] a unary minus (start, or after an operator/opening)?"""
    j = i - 1
    while j >= 0 and s[j] == " ":
        j -= 1
    if j < 0 or s[j] in "$=+-({[,;":
        return True
    return any(s[: j + 1].endswith(cmd) for cmd in ("\\cdot", "\\times", "\\pm"))


def _neg_power(m):
    out, i = [], 0
    pat = re.compile(rf"-({NUM})(\^(?:\{{[^{{}}]*\}}|\d))")
    for mm in pat.finditer(m):
        exp = mm.group(2)
        if "\\circ" in exp or exp[1:2] in "+-" or exp[1:3] in ("{+", "{-"):
            continue
        if not _is_unary(m, mm.start()):
            continue
        out.append(m[i:mm.start()])
        out.append(f"(-{mm.group(1)}){exp}")
        i = mm.end()
    out.append(m[i:])
    return "".join(out)


def _tidy_math(m, bracket, neg_power):
    s = m
    if neg_power:
        s = _neg_power(s)
    # --1 at the start of a group means -(-1)
    s = re.sub(rf"(^\$+|[{{(=]\s*)--\s*({NUM})", r"\1-(-\2)", s)
    # products with a negative factor: \cdot -3 -> \cdot (-3)
    s = re.sub(rf"(\\cdot|\\times)\s*-\s*({OPERAND})", r"\1 (-\2)", s)
    # a sign followed by a negative number / fraction
    if bracket:
        s = re.sub(rf"([+\-])\s*-\s*({OPERAND})", r"\1 (-\2)", s)
    else:
        s = re.sub(rf"\+\s*-\s*({OPERAND})", r"- \1", s)
        s = re.sub(rf"(?<![\^{{(=,;])-\s*-\s*({OPERAND})", r"+ \1", s)
    # a sign followed by a negative term with a variable: + -3k -> - 3k
    s = re.sub(rf"\+\s*-\s*({TERM})", r"- \1", s)
    s = re.sub(rf"(?<![\^{{(=,;])-\s*-\s*({TERM})", r"+ \1", s)
    # + -x / - -x with a bare variable
    s = re.sub(r"\+\s*-\s*([a-z])(?![a-zA-Z])", r"- \1", s)
    s = re.sub(r"(?<![\^{(=,;])-\s*-\s*([a-z])(?![a-zA-Z])", r"+ \1", s)
    # degrees: a Unicode ° in maths prints detached ("25 °"); ^\circ sits right
    s = re.sub(r"(?<=[\w})])\s*°", r"^\\circ", s)
    # zero terms: + 0x, - 0x^2
    s = re.sub(r"\s*[+\-]\s*0[a-z](?:\^\{?\d+\}?)?(?![\w.])", "", s)
    # coefficient one: 1x -> x, -1x -> -x, 1\vec{v} -> \vec{v} (not inside
    # numbers, subscripts or commands). In explanations a step that STARTS
    # with it ("$1x = 5$, so $x = 5$") is the division by one being shown.
    if not (bracket and re.match(r"\$+1[a-z]", s)):
        s = re.sub(r"(?<![\d.}\w\\_^])1(?=[a-z](?![a-zA-Z])|\\vec)", "", s)
    # x^{1} -> x, in questions and options only: explanations use the
    # exponent 1 on purpose ("i^{5} = i^{1} = i").
    if not bracket:
        s = re.sub(r"(?<=[a-z])\^\{1\}(?![\d])", "", s)
        s = re.sub(r"(?<=[a-z])\^1(?![\d])", "", s)
    return s


def tidy(text, field, form_id=""):
    """field: 'statement' | 'option' | 'explanation' | 'step' | 'hint'."""
    if not text or "$" not in text:
        return text
    bracket = field not in ("statement", "option")
    neg_power = field != "option" and field != "statement" and form_id in NEG_POWER_FORMS
    return MATH.sub(lambda m: _tidy_math(m.group(0), bracket, neg_power), text)


def tidy_variant(v, form_id):
    """Tidy one variant in place. Returns True if anything changed."""
    changed = False
    for fld, kind in (("statement", "statement"), ("explanation", "explanation")):
        if isinstance(v.get(fld), str):
            new = tidy(v[fld], kind, form_id)
            changed |= new != v[fld]
            v[fld] = new
    if isinstance(v.get("options"), list):
        new = [tidy(o, "option", form_id) if isinstance(o, str) else o for o in v["options"]]
        changed |= new != v["options"]
        v["options"] = new
    for fld in ("hints", "steps", "whyWrong"):
        if isinstance(v.get(fld), list):
            new = []
            for x in v[fld]:
                if isinstance(x, str):
                    x = tidy(x, "step", form_id)
                elif isinstance(x, dict):
                    x = {k: tidy(y, "step", form_id) if isinstance(y, str) and k in ("do", "why") else y
                         for k, y in x.items()}
                new.append(x)
            changed |= new != v[fld]
            v[fld] = new
    return changed
