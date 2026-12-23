# -*- coding: utf-8 -*-
"""Grade 8 units written by kind (scripts/pb/bank_kit.py), one module each in
scripts/pb/g8/. REPLACES the unit's forms in data/problembank/8.json, its rows
in data/bank-manifest.json and its table in i18n/bank-tables/8/.

    python3 scripts/pb/g8_banks_tutor.py [module …]   # default: all

Then `python3 scripts/i18n/mn_bank.py assemble 8` for the Mongolian mirror.
"""
import importlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bank_kit import build_unit  # noqa: E402

MODULES = ["real_numbers", "exponents", "roots", "linear_functions", "systems", "scatter"]

if __name__ == "__main__":
    # build_problembank.py runs this file with its own argv
    pick = sys.argv[1:] if os.path.basename(sys.argv[0]) == "g8_banks_tutor.py" else []
    for m in pick or MODULES:
        build_unit("8", importlib.import_module(f"g8.{m}"))
