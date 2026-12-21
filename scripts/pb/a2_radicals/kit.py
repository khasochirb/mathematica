# -*- coding: utf-8 -*-
"""Small authoring kit for hand-written, bilingual bank units.

A variant is written once, Mongolian and English side by side, and this kit
turns it into the two variant records the bank and the Mongolian table hold.

    V(type, difficulty,
      st=(mn, en),                       # the problem
      opts=[O(text, tag=None, why=None)  # exactly 4; the ONE with tag None is correct
            ...],
      expl=(mn, en),                     # short working, naming the trap
      hint=(mn, en),
      check=[sympy, ...],                # every one must sympify to True
      skills=[...], prereq=[...], open_=bool)

An option's text is a maths string shared by both languages ("$x = 4$") or a
(mn, en) pair. `open_` marks a problem whose options are just candidate
answers: on paper it prints as a write-in problem (no A-D), which is how the
tutoring booklets are set; on the site it stays multiple choice, so each wrong
option can be diagnosed.
"""
import re

import sympy as sp

MATH = re.compile(r"\$[^$]+\$")


CYR = re.compile("[А-Яа-яӨөҮүЁё]")
_JOIN = {" эсвэл ": " or ", " ба ": " and "}


def O(text, tag=None, why=None):
    # "$x = 3$ ба $x = -4$": maths joined by a Mongolian connective gets its
    # English twin automatically; anything else in Cyrillic must be a pair.
    if isinstance(text, str) and CYR.search(text):
        en = text
        for a, b in _JOIN.items():
            en = en.replace(a, b)
        text = (text, en)
    return {"text": text, "tag": tag, "why": why}


def V(type, difficulty, st, opts, expl, hint, check, skills, prereq=(), exam=("SAT",), open_=None):
    assert len(opts) == 4, st[1]
    assert sum(o["tag"] is None for o in opts) == 1, st[1]
    for o in opts:
        assert (o["tag"] is None) == (o["why"] is None), (st[1], o)
    if open_ is None:
        open_ = type not in ("compare", "explain", "find-the-mistake")
    return {"type": type, "difficulty": difficulty, "st": st, "opts": opts, "expl": expl, "hint": hint,
            "check": list(check), "skills": list(skills), "prereq": list(prereq), "exam": list(exam), "open": open_}


def _txt(t, k):
    return t if isinstance(t, str) else t[k]


def realise(vid, i, spec):
    """Two records (en, mn) with the correct option rotated to slot i % 4."""
    opts = list(spec["opts"])
    c = next(j for j, o in enumerate(opts) if o["tag"] is None)
    correct = opts.pop(c)
    pos = i % 4
    opts.insert(pos, correct)
    for s in spec["check"]:
        ok = sp.sympify(s)
        assert ok is True or ok == sp.true, (vid, s, ok)
    recs = []
    for k in (1, 0):  # en first, then mn
        r = {
            "id": vid,
            "statement": spec["st"][k],
            "options": [_txt(o["text"], k) for o in opts],
            "correctIndex": pos,
            "explanation": spec["expl"][k],
            "hints": [spec["hint"][k]],
            "whyWrong": [None if o["why"] is None else o["why"][k] for o in opts],
        }
        if k == 1:
            r.update({
                "check": spec["check"],
                "misconceptions": [o["tag"] for o in opts],
                "type": spec["type"],
                "difficulty": spec["difficulty"],
                "skills": spec["skills"],
                "prerequisites": spec["prereq"] or ["a2.exponent-laws"],
                "examTags": spec["exam"] or ["Algebra 2"],
            })
            if spec["open"]:
                r["printOpen"] = True
        recs.append(r)
    en, mn = recs
    assert len(set(en["options"])) == 4, (vid, en["options"])
    assert len(set(mn["options"])) == 4, (vid, mn["options"])
    # The Mongolian keeps the English's maths: same statement maths, every
    # explanation segment, maths-only options byte-identical.
    nt = lambda t: sorted(re.sub(r"\\text\{[^{}]*\}", "TEXT", x) for x in MATH.findall(t))
    assert nt(en["statement"]) == nt(mn["statement"]), (vid, en["statement"], mn["statement"])
    assert set(MATH.findall(en["explanation"])) <= set(MATH.findall(mn["explanation"])), (
        vid, set(MATH.findall(en["explanation"])) - set(MATH.findall(mn["explanation"])))
    for a, b in zip(en["options"], mn["options"]):
        if MATH.fullmatch(a):
            assert a == b, (vid, a, b)
        assert nt(a) == nt(b), (vid, "option maths differ", a, b)
    for s in [*mn.values()]:
        for t in (s if isinstance(s, list) else [s]):
            if isinstance(t, str):
                assert "—" not in t, (vid, t)
                assert t.replace("\\$", "").count("$") % 2 == 0, (vid, t)
                for m in MATH.findall(t):
                    inner = re.sub(r"\\text\{[^{}]*\}", "", m)
                    assert not re.search("[А-Яа-яӨөҮүЁё]", inner), (vid, m)
    for t in [en["statement"], en["explanation"], *en["options"], *en["hints"], *[w for w in en["whyWrong"] if w]]:
        assert t.replace("\\$", "").count("$") % 2 == 0, (vid, t)
        assert not CYR.search(t), (vid, "Cyrillic in English", t)
    return en, mn


def NO_SOL():
    return ("Шийдгүй", "No solution")
