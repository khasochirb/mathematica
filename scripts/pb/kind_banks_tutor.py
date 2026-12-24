# -*- coding: utf-8 -*-
"""Units written by kind (scripts/pb/bank_kit.py), one module each in
scripts/pb/g<course>/. REPLACES the unit's forms in data/problembank/<course>.json,
its rows in data/bank-manifest.json and its table in i18n/bank-tables/<course>/.

    python3 scripts/pb/kind_banks_tutor.py                    # every course, every module
    python3 scripts/pb/kind_banks_tutor.py 7 [module ...]     # one course
    python3 scripts/pb/kind_banks_tutor.py 7 probability --check   # check only, write nothing

Then `python3 scripts/i18n/mn_bank.py assemble <course>` for the Mongolian mirror.
"""
import importlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bank_kit import WHY, build_unit  # noqa: E402

MODULES = {
    "8": ["real_numbers", "exponents", "roots", "linear_functions", "systems", "scatter"],
    "7": ["proportional", "rational", "equations", "percent", "geometry", "probability", "sampling"],
    "6": ["ratios", "fractions_unit", "decimals", "percentages", "integers", "factors", "expressions", "coordinate", "geometry", "data"],
    "9": ["equations", "inequalities", "functions", "models", "systems", "piecewise", "distributions"],
    "10": ["polynomials", "quadratic_equations", "parabolas", "rational", "radicals", "exponential", "probability"],
    "11": ["functions", "polynomials", "logarithms", "sequences", "trigonometry", "complex_numbers", "statistics_data"],
    "12": ["trig_identities", "limits", "derivatives", "derivative_uses", "integrals", "vectors", "conics"],
}

if __name__ == "__main__":
    # build_problembank.py runs this file with its own argv
    args = sys.argv[1:] if os.path.basename(sys.argv[0]) == "kind_banks_tutor.py" else []
    dry = "--check" in args
    args = [a for a in args if a != "--check"]
    for course in args[:1] or MODULES:
        for m in args[1:] or MODULES[course]:
            WHY.clear()  # each module names its own feedback; none may lean on the one built before it
            build_unit(course, importlib.import_module(f"g{course}.{m}"), dry=dry)
