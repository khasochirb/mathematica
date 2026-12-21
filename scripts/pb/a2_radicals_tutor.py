# -*- coding: utf-8 -*-
"""Algebra 2 · Radicals & Rational Exponents: the hand-written tutor bank.

REPLACES every form of unit `radicals-and-rational-exponents` in
data/problembank/algebra-2.json (and its row in data/bank-manifest.json) and
WRITES the Mongolian table i18n/bank-tables/algebra-2/<unit>.mn.json.

The problems live in scripts/pb/a2_radicals/ (parts A-I plus Challenge,
written to .claude/skills/problem-bank-authoring). Every one is bilingual,
every option a tagged misconception, every answer checked by sympy when it
is realised. Deterministic: no randomness.

`algebra2.py` still generates the OLD forms of this unit; rerunning
scripts/build_problembank.py brings them back, so it runs this builder after.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts", "pb"))
from a2_radicals import parts_ac, parts_dg, parts_hc  # noqa: E402
from a2_radicals.kit import realise  # noqa: E402

UNIT = "radicals-and-rational-exponents"
BANK = os.path.join(ROOT, "data", "problembank", "algebra-2.json")
MANIFEST = os.path.join(ROOT, "data", "bank-manifest.json")
TABLE = os.path.join(ROOT, "i18n", "bank-tables", "algebra-2", f"{UNIT}.mn.json")

UNIT_EN = {"blurb": "Rational exponents and the exponent laws, simplifying radicals, the conditions an equation's "
                    "solutions must meet, equations with one and two radicals, cube roots and substitution, "
                    "finding the mistake, radical models and functions, and a challenge set."}
UNIT_MN = {"title": "Язгуур ба рационал илтгэгч",
           "blurb": "Рационал илтгэгч ба зэргийн чанар, язгуур хялбарчлах, тэгшитгэлийн шийдийн нөхцөл, "
                    "нэг ба хоёр язгууртай тэгшитгэл, куб язгуур ба орлуулга, алдаа олох, язгуурт загвар ба функц, сорил."}

UNIT_MASTERY_EN = {
    "skill": "Move between radicals and rational exponents, simplify with the exponent laws, simplify and rationalise "
             "radicals, and solve radical and rational-exponent equations, writing the conditions first and rejecting "
             "every extraneous root.",
    "mistakes": [
        "Squaring both sides and keeping every root without checking it in the original equation.",
        "Forgetting that an even root is never negative, so √A = B needs B ≥ 0.",
        "Squaring a sum term by term: (a + b)² written as a² + b².",
        "Not squaring the number in front of a root: (3√A)² written as 3A.",
        "Treating a cube root like a square root: adding a condition it does not need, or rejecting a negative value.",
        "Losing the ± when undoing an even power such as x^(2/3) = 16.",
        "Keeping t = √x < 0 after a substitution, or forgetting to substitute back.",
        "Dividing by an expression that can be zero and losing a solution.",
    ],
    "canDo": "Solve √(3x + 4) − √(x + 5) = 1 by hand, state the condition for every step, reject the extraneous root, "
             "and explain why squaring can add a solution but never lose one.",
}
UNIT_MASTERY_MN = {
    "skill": "Язгуур ба рационал илтгэгчийг хооронд нь хөрвүүлж, зэргийн чанараар хялбарчилж, язгуурыг хялбарчлан "
             "хуваарийг язгуураас чөлөөлж, язгууртай ба рационал илтгэгчтэй тэгшитгэлийг нөхцлөө эхлээд бичиж, "
             "гадны шийд бүрийг хасаж бодно.",
    "mistakes": [
        "Хоёр талыг квадрат зэрэгт дэвшүүлээд гарсан шийд бүрийг анхны тэгшитгэлд шалгахгүй үлдээх.",
        "Тэгш зэргийн язгуур хэзээ ч сөрөг биш гэдгийг мартах: √A = B бол B ≥ 0.",
        "Нийлбэрийн квадратыг гишүүн бүрээр нь дэвшүүлэх: (a + b)²-г a² + b² гэж бичих.",
        "Язгуурын өмнөх тоог квадрат зэрэгт дэвшүүлэхгүй байх: (3√A)²-г 3A гэж бичих.",
        "Куб язгуурыг квадрат язгуур шиг үзэх: хэрэггүй нөхцөл нэмэх, эсвэл сөрөг утгыг хасах.",
        "x^(2/3) = 16 мэт тэгш зэргийг арилгахдаа ±-г алдах.",
        "Орлуулгын дараа t = √x < 0-г үлдээх, эсвэл буцааж орлуулахаа мартах.",
        "Тэгтэй тэнцэж болох илэрхийлэлд хувааж, шийд алдах.",
    ],
    "canDo": "√(3x + 4) − √(x + 5) = 1-ийг гараар бодож, алхам бүрийн нөхцлийг бичээд, гадны шийдийг хасаж, "
             "квадрат зэрэгт дэвшүүлэх нь шийд нэмж болох ч хэзээ ч алдахгүйг тайлбарлана.",
}


def build():
    parts = []
    for mod in (parts_ac, parts_dg, parts_hc):
        for p in mod.PARTS:
            en_vs, mn_vs = [], []
            for i, spec in enumerate(p["variants"]):
                en, mn = realise(f"{p['id']}-{i + 1:02d}", i, spec)
                en_vs.append(en)
                mn_vs.append(mn)
            parts.append(dict(p, variants=(en_vs, mn_vs)))
    return parts


def main():
    parts = build()
    bank = json.load(open(BANK, encoding="utf-8"))
    first = next(i for i, f in enumerate(bank["forms"]) if f["unit"] == UNIT)
    keep = [f for f in bank["forms"] if f["unit"] != UNIT]
    other_ids = {v["id"] for f in keep for v in f["variants"]} | {f["id"] for f in keep}
    new_en = []
    table = {"unit": dict(UNIT_MN, mastery=UNIT_MASTERY_MN), "forms": {}}
    for f in parts:
        assert f["id"] not in other_ids, f["id"]
        en_vs, mn_vs = f["variants"]
        for e in en_vs:
            assert e["id"] not in other_ids, e["id"]
        new_en.append({"id": f["id"], "title": f["title"][1], "level": f["level"], "unit": UNIT, "part": f["part"],
                       "instruction": f["instruction"][1], "skill": f["skill"][1], "method": [f["method"][1]],
                       "variants": en_vs})
        table["forms"][f["id"]] = {
            "title": f["title"][0], "skill": f["skill"][0], "method": [f["method"][0]], "instruction": f["instruction"][0],
            "variants": {e["id"]: m for e, m in zip(en_vs, mn_vs)}}
    bank["forms"] = keep[:first] + new_en + keep[first:]
    for u in bank["units"]:
        if u["id"] == UNIT:
            u["blurb"] = UNIT_EN["blurb"]
            u["mastery"] = UNIT_MASTERY_EN
            u["calculator"] = False
    with open(BANK, "w", encoding="utf-8") as fh:
        json.dump(bank, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    os.makedirs(os.path.dirname(TABLE), exist_ok=True)
    with open(TABLE, "w", encoding="utf-8") as fh:
        json.dump(table, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    man = json.load(open(MANIFEST, encoding="utf-8"))
    for t in man:
        if t["slug"] == bank["slug"]:
            t["problemCount"] = sum(len(f["variants"]) for f in bank["forms"])
            t["forms"] = [{"id": f["id"], "unit": f["unit"], "level": f["level"]} for f in bank["forms"]]
    with open(MANIFEST, "w", encoding="utf-8") as fh:
        json.dump(man, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    nv = sum(len(f["variants"][0]) for f in parts)
    print(f"{UNIT}: {len(parts)} parts, {nv} problems -> {os.path.relpath(BANK, ROOT)}, {os.path.relpath(TABLE, ROOT)}")


if __name__ == "__main__":
    main()
