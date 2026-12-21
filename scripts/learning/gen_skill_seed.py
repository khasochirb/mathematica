"""Emit the SQL that seeds one `skills` row per problem-bank unit.

Every bank attempt is logged against the unit's skill id, `bank.<subject>.<unit>`
(the finer per-variant ids, e.g. `a2.exponent-laws`, go to
attempts.skills_secondary, which has no foreign key). Run:
    python3 scripts/learning/gen_skill_seed.py > /tmp/seed.sql
Idempotent SQL: ON CONFLICT (id) DO NOTHING.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def hub(slug):
    if slug == "sat":
        return "sat"
    if slug.startswith("ib-"):
        return "ib"
    return "general"


def q(s):
    return "'" + s.replace("'", "''") + "'"


rows = []
for t in json.load(open(os.path.join(ROOT, "data", "bank-manifest.json"), encoding="utf-8")):
    slug = t["slug"]
    bank = json.load(open(os.path.join(ROOT, "data", "problembank", f"{slug}.json"), encoding="utf-8"))
    for i, u in enumerate(bank["units"]):
        rows.append(f"  ({q('bank.' + slug + '.' + u['id'])}, {q(hub(slug))}, {q(slug)}, {q(u['title'])}, null, null, null, {i})")
print("INSERT INTO public.skills (id, hub, strand, name_en, name_mn, exam_weight, typical_difficulty, display_order) VALUES")
print(",\n".join(rows))
print("ON CONFLICT (id) DO NOTHING;")
