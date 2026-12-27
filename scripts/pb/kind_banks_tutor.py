# -*- coding: utf-8 -*-
"""Units written by kind (scripts/pb/bank_kit.py), one module each in
scripts/pb/g<course>/. REPLACES the unit's forms in data/problembank/<course>.json,
its rows in data/bank-manifest.json and its table in i18n/bank-tables/<course>/.

    python3 scripts/pb/kind_banks_tutor.py                    # every course, every module
    python3 scripts/pb/kind_banks_tutor.py 7 [module ...]     # one course
    python3 scripts/pb/kind_banks_tutor.py 7 probability --check   # check only, write nothing

Then `python3 scripts/i18n/mn_bank.py assemble <course>` for the Mongolian mirror
(not for sat, ib-sl and ib-hl, which are English only).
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
    # English only; in the order of the hub's twenty topics
    "sat": ["linear_one", "linear_two", "linear_functions", "systems_linear", "inequalities", "expressions", "nonlinear_equations",
            "systems_nonlinear", "nonlinear_functions", "ratios", "percentages", "one_var_data", "two_var_data", "probability",
            "inference", "claims", "area_volume", "lines_triangles", "right_triangles", "circles"],
    "ib-sl": ["algebra", "functions", "geometry", "statistics", "calculus"],
    "ib-hl": ["algebra", "functions", "geometry", "statistics", "calculus"],
    # subject courses, both languages
    "algebra-1": ["expressions", "equations", "inequalities", "functions", "linear_functions", "systems", "factoring", "quadratics"],
    "algebra-2": ["functions", "quadratics", "systems", "polynomials", "radicals", "logarithms", "rational", "sequences"],
    "geometry": ["foundations", "proof", "parallel", "congruence", "relationships", "polygons", "similarity", "trigonometry", "circles", "area", "solids", "transformations", "coordinate"],
    "trigonometry": ["right_triangles", "special_triangles", "unit_circle", "graphs", "identities", "laws"],
    "solid-geometry": ["planes", "prisms", "pyramids", "round_solids", "spheres", "sections"],
    "prob-stats": ["counting", "permutations", "combinations", "binomial_theorem", "probability_models", "conditional", "random_variables", "binomial_distribution", "describing_data", "position", "two_variable", "inference"],
    "precalculus": ["functions", "transformations", "polynomials", "rational", "exp_log", "unit_circle", "trig_graphs", "conics"],
    "calculus": ["limits", "derivative", "techniques", "derivative_uses", "integrals", "integral_uses"],
    "vectors-matrices": ["coordinates", "arithmetic", "dot", "space", "matrices", "inverses", "transforms", "three"],
    "integrated-1": ["quantities", "equations", "functions", "linear_functions", "systems", "exponential", "transformations", "coordinate", "data"],
    "integrated-2": ["radicals", "polynomials", "quadratics", "solving", "similarity", "trigonometry", "circles", "solids", "probability"],
    "integrated-3": ["polynomials", "rational", "logarithms", "trigonometry", "families", "sequences", "inference", "modelling"],
}

if __name__ == "__main__":
    # build_problembank.py runs this file with its own argv
    args = sys.argv[1:] if os.path.basename(sys.argv[0]) == "kind_banks_tutor.py" else []
    dry = "--check" in args
    args = [a for a in args if a != "--check"]
    for course in args[:1] or MODULES:
        for m in args[1:] or MODULES[course]:
            WHY.clear()  # each module names its own feedback; none may lean on the one built before it
            build_unit(course, importlib.import_module(f"g{course}.{m}".replace("-", "_")), dry=dry)
