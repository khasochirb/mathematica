"""How a problem bank is written to disk: one problem per line.

Fully indented JSON made the banks almost twice as large as their content, and
the whole folder travels with every server function that reads it
(lib/bank-file.ts). One line per problem keeps the files small and a diff
readable. `python3 scripts/bank_json.py` rewrites every bank in this form.
"""
import glob
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_one = lambda x: json.dumps(x, ensure_ascii=False, separators=(",", ":"))


def dumps(topic):
    def form(f):
        body = ",".join(f'"{k}":' + ("[\n" + ",\n".join(_one(v) for v in x) + "\n]" if k == "variants" else _one(x)) for k, x in f.items())
        return "{" + body + "}"
    return "{\n" + ",\n".join(f'"{k}":' + ("[\n" + ",\n".join(map(form, x)) + "\n]" if k == "forms" else _one(x)) for k, x in topic.items()) + "\n}\n"


def write(topic, path):
    text = dumps(topic)
    assert json.loads(text) == topic, f"{path}: the bank would change when written"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    for p in sorted(glob.glob(os.path.join(ROOT, "data", "problembank*", "*.json"))):
        before = os.path.getsize(p)
        write(json.load(open(p, encoding="utf-8")), p)
        print(f"{os.path.relpath(p, ROOT)}: {before >> 10} -> {os.path.getsize(p) >> 10} KB")
