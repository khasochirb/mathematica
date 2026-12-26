#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Mongolian problem bank: per-unit rewrite tables -> one generated mirror per subject.

    python3 scripts/i18n/mn_bank.py extract  <corpus> <unit>   # English of one unit, for the writer
    python3 scripts/i18n/mn_bank.py check    <corpus> <unit>   # gate one unit's table, write nothing
    python3 scripts/i18n/mn_bank.py assemble <corpus>          # every finished unit -> the mirror
    python3 scripts/i18n/mn_bank.py show     <corpus> <unit> [n] # English beside Mongolian, n per form
    python3 scripts/i18n/mn_bank.py register                   # regenerate lib/bank-data-mn.ts
    python3 scripts/i18n/mn_bank.py status                     # coverage per subject

WHY PER UNIT. A subject holds 500–3,700 variants; one writer cannot hold that,
and a unit (~100–500 variants) is what a writer can rewrite and re-read. The
mirror is still one file per subject so the loader stays a lookup.

TABLE: i18n/bank-tables/<corpus>/<unit>.mn.json (committed; the mirror is
generated from it and never hand-edited):

    {
      "unit":  {"title": "…", "blurb": "…"},
      "forms": {
        "<formId>": {
          "title": "…", "skill": "…",
          "variants": {
            "<variantId>": {"statement": "…", "options": ["…","…","…","…"],
                            "explanation": "…", "labels": {"<geo label>": "…"}}
          }
        }
      }
    }

and, once per subject, i18n/bank-tables/<corpus>/_topic.mn.json with
{"title": "…", "blurb": "…"}.

WHAT THE GATE HOLDS FIXED. Bank answers are graded against a stored key and
re-verified by check[], so a rewrite may change words but never numbers:

  * every form and variant of the unit is present (a unit ships whole or not at all);
  * a statement keeps exactly the English's maths ($…$ segments, as a multiset)
    and the English's digits outside maths;
  * an option that is maths only stays byte-identical; options keep their order,
    so correctIndex is untouched by construction;
  * an explanation keeps every maths segment the English has;
  * no Cyrillic inside maths except inside \\text{}; no leftover English prose.

The mirror copies ids, correctIndex, check[] and level from the English, so
`scripts/verify-problembank.py`-style checks still hold for it.
"""
import collections
import copy
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "pb"))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import bank_json  # noqa: E402
from tidy import tidy_variant  # noqa: E402
SRC = os.path.join(ROOT, "data", "problembank")
OUT = os.path.join(ROOT, "data", "problembank-mn")
TABLES = os.path.join(ROOT, "i18n", "bank-tables")

MATH = re.compile(r"\$\$[^$]+\$\$|\$[^$]+\$")
TEXT_ARG = re.compile(r"\\(?:text|textbf|mathrm|operatorname)\{([^{}]*)\}")
CYR = re.compile(r"[А-Яа-яЁёӨөҮү]")
# Latin words a Mongolian sentence may legitimately carry: units, symbols,
# proper names. Anything else of 3+ letters outside maths is leftover English.
LATIN_OK = {
    "cm", "mm", "km", "kg", "ml", "km/h", "m/s", "mph", "SI", "GPS", "NASA", "DNA", "PIN",
    "sin", "cos", "tan", "tg", "ctg", "log", "ln", "lim", "max", "min", "mod", "gcd", "lcm",
    "BMI", "USB", "GB", "MB", "TV", "ID", "QR", "PDF", "SAT", "IQ", "CO",
}


def strip_math(s):
    return MATH.sub(" ", s.replace("\\$", ""))


TEXT_WORDS = re.compile(r"\\text\{[^{}]*\}")


def words_free(m):
    """A maths segment with its \\text{…} words blanked: the words are prose
    (\\text{ or }, \\text{height}) and get rewritten; everything else is maths
    and must not change."""
    m = TEXT_WORDS.sub(r"\\text{…}", m)
    # English ordinal suffixes inside maths ($12th$) are words too: the
    # Mongolian writes «$12$ дахь», so compare the number alone.
    return re.sub(r"(\d)(?:st|nd|rd|th)\b", r"\1", m)


def maths(s):
    return [words_free(m) for m in MATH.findall(s.replace("\\$", "\x00"))]


def slope_letter(o):
    """The English variant with a lone m in its maths written k; everything else unchanged."""
    if isinstance(o, dict):
        return {a: slope_letter(b) if a in ("statement", "explanation", "options", "steps", "hints", "whyWrong", "do", "why") else b for a, b in o.items()}
    if isinstance(o, list):
        return [slope_letter(b) for b in o]
    if not isinstance(o, str):
        return o
    def one(x):
        return "".join(s if s.startswith("\\text") else re.sub(r"(?<![a-zA-Z\\])m(?![a-wA-Z])", "k", s)
                       for s in re.split(r"(\\text\{[^{}]*\})", x[0]))
    return re.sub(r"\$[^$]*\$", one, o)


def digits(s):
    # digits outside maths, with thousands separators (",", " ", thin space) removed
    t = strip_math(s)
    t = re.sub(r"(?<=\d)[ ,\u202f\u00a0](?=\d{3}\b)", "", t)
    return sorted(re.findall(r"\d+(?:[.,]\d+)?", t))


def norm_num(x):
    return x.replace(",", ".")


def cyr_in_math(s):
    for m in MATH.findall(s.replace("\\$", "")):
        body = m
        while True:
            nb = TEXT_ARG.sub("", body)
            if nb == body:
                break
            body = nb
        if CYR.search(body):
            return True
    return False


def english_left(s):
    words = re.findall(r"[A-Za-z][A-Za-z'’-]{2,}", strip_math(s))
    roman = re.compile(r"^(?:I{1,3}|IV|VI{0,3}|IX|XI{0,3})$")  # quadrants «III мөч», centuries
    return [w for w in words if w not in LATIN_OK and w.lower() not in LATIN_OK and not roman.match(w)]


def load_src(corpus):
    return json.load(open(os.path.join(SRC, f"{corpus}.json"), encoding="utf-8"))


def unit_forms(topic, unit):
    return [f for f in topic["forms"] if f["unit"] == unit]


def table_path(corpus, unit):
    return os.path.join(TABLES, corpus, f"{unit}.mn.json")


def cmd_extract(corpus, unit):
    t = load_src(corpus)
    u = next((x for x in t["units"] if x["id"] == unit), None)
    if not u:
        raise SystemExit(f"no unit {unit} in {corpus}")
    forms = unit_forms(t, unit)
    out = {"unit": u, "forms": [{k: v for k, v in f.items()} for f in forms]}
    for f in out["forms"]:
        for v in f["variants"]:
            v.pop("check", None)
    os.makedirs(os.path.join(ROOT, "i18n-work"), exist_ok=True)
    dest = os.path.join(ROOT, "i18n-work", f"bank__{corpus}__{unit}.en.json")
    json.dump(out, open(dest, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    nv = sum(len(f["variants"]) for f in forms)
    print(f"{len(forms)} forms, {nv} variants -> {dest}")
    print(f"table goes to {table_path(corpus, unit)}")


def geo_labels(v):
    labels = []
    g = v.get("geoFigure") or {}
    for key in ("points", "objects", "labels"):
        for o in g.get(key, []) or []:
            if isinstance(o, dict) and isinstance(o.get("label"), str):
                labels.append(o["label"])
            if isinstance(o, dict) and isinstance(o.get("text"), str):
                labels.append(o["text"])
    return labels


def tidy_table(tab):
    """Give the Mongolian the same typesetting tidy the English gets at build
    (scripts/pb/tidy.py). It only rewrites maths, and the maths is shared, so
    the English and Mongolian stay byte-equal inside $…$."""
    for fid, mf in (tab.get("forms") or {}).items():
        for v in (mf.get("variants") or {}).values():
            tidy_variant(v, fid)


def check_unit(corpus, unit, t=None, quiet=False):
    t = t or load_src(corpus)
    p = table_path(corpus, unit)
    if not os.path.exists(p):
        return None, [f"no table {os.path.relpath(p, ROOT)}"], []
    tab = json.load(open(p, encoding="utf-8"))
    tidy_table(tab)
    errs, warns = [], []
    tu = tab.get("unit", {})
    for k in ("title",):
        if not tu.get(k):
            errs.append(f"unit.{k} missing")
    src_unit = next((x for x in t["units"] if x["id"] == unit), {})
    if src_unit.get("mastery"):
        mm = tu.get("mastery") or {}
        if not mm.get("skill") or not mm.get("canDo") or len(mm.get("mistakes") or []) != len(src_unit["mastery"]["mistakes"]):
            errs.append("unit.mastery must have skill, canDo and as many mistakes as the English")
    tf = tab.get("forms", {})
    for f in unit_forms(t, unit):
        mf = tf.get(f["id"])
        if not mf:
            errs.append(f"form {f['id']} missing")
            continue
        if f.get("instruction") and not mf.get("instruction"):
            errs.append(f"{f['id']}.instruction missing")
        if f.get("method") and len(mf.get("method") or []) != len(f["method"]):
            errs.append(f"{f['id']}.method needs {len(f['method'])} lines like the English")
        for k in ("title", "skill"):
            if not mf.get(k):
                errs.append(f"{f['id']}.{k} missing")
            elif english_left(mf[k]):
                warns.append(f"{f['id']}.{k} still English? {english_left(mf[k])[:4]}")
        mv = mf.get("variants", {})
        for v in f["variants"]:
            vid = v["id"]
            m = mv.get(vid)
            where = f"{f['id']}/{vid}"
            if not m:
                errs.append(f"{where} missing")
                continue
            if m.get("slopeK"):  # the slope is m in English, k in Mongolian (scripts/pb/bank_kit.py, slope_k)
                v = slope_letter(v)
            st, ex, op = m.get("statement", ""), m.get("explanation", ""), m.get("options", [])
            if not st or not ex:
                errs.append(f"{where}: statement/explanation empty")
                continue
            if len(op) != len(v["options"]):
                errs.append(f"{where}: {len(op)} options, English has {len(v['options'])}")
                continue
            if collections.Counter(maths(st)) != collections.Counter(maths(v["statement"])):
                errs.append(f"{where}: statement maths differ\n      en {maths(v['statement'])}\n      mn {maths(st)}")
            if [norm_num(x) for x in digits(st)] != [norm_num(x) for x in digits(v["statement"])]:
                errs.append(f"{where}: statement numbers differ en {digits(v['statement'])} mn {digits(st)}")
            missing = [x for x in set(maths(v["explanation"])) if x not in set(maths(ex))]
            if missing:
                errs.append(f"{where}: explanation drops maths {missing[:3]}")
            for i, (eo, mo) in enumerate(zip(v["options"], op)):
                if not strip_math(eo).strip() and words_free(eo) != words_free(mo):
                    errs.append(f"{where}: option {i} is maths only and must stay identical ({eo!r} -> {mo!r})")
                elif strip_math(eo).strip():
                    if collections.Counter(maths(eo)) != collections.Counter(maths(mo)):
                        errs.append(f"{where}: option {i} maths differ ({eo!r} -> {mo!r})")
                    if [norm_num(x) for x in digits(eo)] != [norm_num(x) for x in digits(mo)]:
                        errs.append(f"{where}: option {i} numbers differ ({eo!r} -> {mo!r})")
            for s in [st, ex, *op]:
                if cyr_in_math(s):
                    errs.append(f"{where}: Cyrillic inside maths: {s[:70]!r}")
                if "*" in s.replace("**", ""):
                    warns.append(f"{where}: single asterisk")
                if "—" in s:
                    warns.append(f"{where}: em-dash (rephrase; no em-dash asides in Mongolian)")
                if re.search(r"\d(?:st|nd|rd|th)\b", " ".join(MATH.findall(s))):
                    warns.append(f"{where}: English ordinal inside maths (write «$12$ дахь»)")
                for tw in TEXT_WORDS.findall(" ".join(MATH.findall(s))):
                    if re.search(r"[A-Za-z]{2,}", tw[6:-1]) and tw not in ("\\text{IQR}",):
                        warns.append(f"{where}: English inside maths {tw}")
                left = english_left(s)
                if left:
                    warns.append(f"{where}: English left {left[:4]}")
            # Tutoring fields (hints, step-by-step solution, a diagnosis per wrong
            # option). Optional in the English; when the English has them, the
            # Mongolian must too, with the same counts, so the runner never
            # shows a hint in one language and nothing in the other.
            for k in ("hints", "steps", "whyWrong"):
                ev, mvv = v.get(k), m.get(k)
                if ev is None:
                    continue
                if not isinstance(mvv, list) or len(mvv) != len(ev):
                    errs.append(f"{where}: {k} needs {len(ev)} entries like the English")
                    continue
                if k == "whyWrong":
                    for i, (a1, b1) in enumerate(zip(ev, mvv)):
                        if (a1 is None) != (b1 is None):
                            errs.append(f"{where}: whyWrong[{i}] must be null exactly where the English is")
                texts = []
                for x in mvv:
                    if isinstance(x, dict):
                        texts += [x.get("do", ""), x.get("why", "") or ""]
                    elif isinstance(x, str):
                        texts.append(x)
                for s2 in texts:
                    if cyr_in_math(s2):
                        errs.append(f"{where}: {k}: Cyrillic inside maths: {s2[:70]!r}")
                    if "—" in s2:
                        warns.append(f"{where}: {k}: em-dash")
                    left = english_left(s2)
                    if left:
                        warns.append(f"{where}: {k}: English left {left[:4]}")
            if v.get("modelAnswer") and not m.get("modelAnswer"):
                errs.append(f"{where}: modelAnswer missing")
            if v.get("figure") and m.get("figure") and m["figure"].get("mode") != v["figure"].get("mode"):
                errs.append(f"{where}: figure mode differs from the English")
            if v.get("steps"):
                emath = set(x for st_ in v["steps"] for x in maths(st_.get("do", "")))
                mmath = set(x for st_ in m.get("steps", []) if isinstance(st_, dict) for x in maths(st_.get("do", "")))
                lost = [x for x in emath if x not in mmath]
                if lost:
                    errs.append(f"{where}: steps drop maths {lost[:3]}")
            labels = m.get("labels", {})
            for lab in geo_labels(v):
                if re.search(r"[A-Za-z]{3,}", lab) and lab not in labels:
                    warns.append(f"{where}: figure label {lab!r} not rewritten")
    if not quiet:
        for w in warns[:30]:
            print("  warn:", w)
        if len(warns) > 30:
            print(f"  … {len(warns) - 30} more warnings")
        for e in errs[:40]:
            print("  ERROR:", e)
        if len(errs) > 40:
            print(f"  … {len(errs) - 40} more errors")
    return tab, errs, warns


def apply_labels(g, labels):
    g = copy.deepcopy(g)
    for key in ("points", "objects", "labels"):
        for o in g.get(key, []) or []:
            if isinstance(o, dict):
                for k in ("label", "text"):
                    if isinstance(o.get(k), str) and o[k] in labels:
                        o[k] = labels[o[k]]
    return g


def cmd_assemble(corpus):
    t = load_src(corpus)
    mn = {k: copy.deepcopy(v) for k, v in t.items() if k != "forms"}
    topic_tab = os.path.join(TABLES, corpus, "_topic.mn.json")
    if os.path.exists(topic_tab):
        tt = json.load(open(topic_tab, encoding="utf-8"))
        mn["title"] = tt.get("title", mn.get("titleMn") or mn["title"])
        mn["blurb"] = tt.get("blurb", mn["blurb"])
    elif mn.get("titleMn"):
        mn["title"] = mn["titleMn"]
    mn["forms"] = []
    done, failed = [], []
    for u in mn["units"]:
        tab, errs, _ = check_unit(corpus, u["id"], t, quiet=True)
        if tab is None:
            continue
        if errs:
            failed.append((u["id"], len(errs)))
            continue
        u["title"] = tab["unit"]["title"]
        if tab["unit"].get("blurb"):
            u["blurb"] = tab["unit"]["blurb"]
        if u.get("mastery") and tab["unit"].get("mastery"):
            u["mastery"] = tab["unit"]["mastery"]
        for f in unit_forms(t, u["id"]):
            mf = tab["forms"][f["id"]]
            nf = copy.deepcopy(f)
            nf["title"], nf["skill"] = mf["title"], mf["skill"]
            if f.get("method"):
                nf["method"] = mf["method"]
            if f.get("instruction"):
                nf["instruction"] = mf["instruction"]
            for v in nf["variants"]:
                m = mf["variants"][v["id"]]
                v["statement"], v["explanation"], v["options"] = m["statement"], m["explanation"], m["options"]
                for k in ("hints", "steps", "whyWrong"):
                    if v.get(k) is not None:
                        v[k] = m[k]
                # A figure with words in it (axis names, legends) is given whole
                # in Mongolian; the gate checks it keeps the English's mode.
                if v.get("modelAnswer"):
                    v["modelAnswer"] = m["modelAnswer"]
                if v.get("figure") and m.get("figure"):
                    v["figure"] = m["figure"]
                if v.get("geoFigure") and m.get("labels"):
                    v["geoFigure"] = apply_labels(v["geoFigure"], m["labels"])
            mn["forms"].append(nf)
        done.append(u["id"])
    if failed:
        print("NOT INCLUDED (gate errors):", ", ".join(f"{u} ({n})" for u, n in failed))
    if not done:
        print(f"{corpus}: no finished unit, mirror not written")
        return 1 if failed else 0
    os.makedirs(OUT, exist_ok=True)
    dest = os.path.join(OUT, f"{corpus}.json")
    bank_json.write(mn, dest)
    nv = sum(len(f["variants"]) for f in mn["forms"])
    print(f"WROTE {os.path.relpath(dest, ROOT)}: {len(done)}/{len(mn['units'])} units, {nv} variants")
    cmd_register()
    return 1 if failed else 0


REGISTRY = os.path.join(ROOT, "lib", "bank-data-mn.ts")


def cmd_register():
    """Rewrite lib/bank-data-mn.ts: the list of mirrors on disk.

    Generated, like the lesson registry (mn_register.py): a mirror that exists
    is reachable, one that does not is never read.
    """
    names = sorted(f[:-5] for f in os.listdir(OUT) if f.endswith(".json")) if os.path.isdir(OUT) else []
    lines = [
        "// GENERATED by scripts/i18n/mn_bank.py — do not edit by hand.",
        "// The Mongolian problem-bank mirrors on disk (data/problembank-mn/<slug>.json).",
        "",
        "export const BANK_MN_SLUGS: string[] = [",
    ]
    lines += [f'  "{c}",' for c in names]
    lines += ["];", ""]
    new = "\n".join(lines)
    old = open(REGISTRY, encoding="utf-8").read() if os.path.exists(REGISTRY) else ""
    if new != old:
        open(REGISTRY, "w", encoding="utf-8").write(new)
        print(f"registered {len(names)} mirror(s) in lib/bank-data-mn.ts")


def cmd_show(corpus, unit, n=3):
    """English beside Mongolian for the first n variants of every form (brief step 6)."""
    t = load_src(corpus)
    tab = json.load(open(table_path(corpus, unit), encoding="utf-8"))
    for f in unit_forms(t, unit):
        mf = tab["forms"].get(f["id"], {})
        print(f"\n=== {f['id']}  {f['title']}  ->  {mf.get('title')}\n    skill: {f['skill']}  ->  {mf.get('skill')}")
        for v in f["variants"][:n]:
            m = mf.get("variants", {}).get(v["id"], {})
            print(f"  [{v['id']}]")
            print(f"    EN {v['statement']}\n    MN {m.get('statement')}")
            if any(strip_math(o).strip() for o in v["options"]):
                print(f"    EN opts {v['options']}\n    MN opts {m.get('options')}")
            print(f"    EN expl {v['explanation']}\n    MN expl {m.get('explanation')}")


def cmd_status():
    for fn in sorted(os.listdir(SRC)):
        corpus = fn[:-5]
        t = load_src(corpus)
        have = [u["id"] for u in t["units"] if os.path.exists(table_path(corpus, u["id"]))]
        if have:
            print(f"{corpus:18} {len(have)}/{len(t['units'])} unit tables")


def main():
    a = sys.argv[1:]
    if a[:1] == ["extract"] and len(a) == 3:
        return cmd_extract(a[1], a[2]) or 0
    if a[:1] == ["check"] and len(a) == 3:
        _, errs, warns = check_unit(a[1], a[2])
        print(("FAIL" if errs else "OK"), f"{a[1]}/{a[2]}: {len(errs)} errors, {len(warns)} warnings")
        return 1 if errs else 0
    if a[:1] == ["assemble"] and len(a) == 2:
        return cmd_assemble(a[1])
    if a[:1] == ["show"] and len(a) in (3, 4):
        return cmd_show(a[1], a[2], int(a[3]) if len(a) == 4 else 3) or 0
    if a[:1] == ["register"]:
        return cmd_register() or 0
    if a[:1] == ["status"]:
        return cmd_status() or 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
