"""Exact comparison of the two independent stage-2 result files.

Run from the repository root with ``.venv/bin/python derivations/p1/code/blind_compare.py``.
This reads the committed JSON files; it does not regenerate either result.
"""

import json
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
blind = json.loads((HERE / "blind_results.json").read_text())
ours = json.loads((HERE / "blind_ours.json").read_text())

names = {name: sp.Symbol(name) for name in (
    "M", "q", "E1", "E2", "E3", "E_x", "E_y", "E_z",
    "Bx", "By", "Bz", "B_x", "B_y", "B_z", "cx", "cy", "cz",
)}
rename = {
    **{f"E{i}": f"E_{axis}" for i, axis in enumerate("xyz", 1)},
    **{f"B{axis}": f"B_{axis.lower()}" for axis in "xyz"},
}


def expr(value, rename_blind=False):
    result = sp.sympify(value.replace("^", "**"), locals=names)
    if rename_blind:
        result = result.xreplace({names[k]: names[v] for k, v in rename.items()})
    return result


def equal(left, right, rename_blind=False):
    return sp.cancel(expr(left, rename_blind) - expr(right)) == 0


# The blind output writes Kdot where our exporter writes dotK.
blind_matrix = {key.replace("Kdot", "dotK"): val for key, val in blind["B1"].items()}
ours_matrix = ours["B1"]
assert len(blind_matrix) == len(ours_matrix) == 135
assert set(blind_matrix) == set(ours_matrix)
matrix_diffs = [key for key in blind_matrix if not equal(blind_matrix[key], ours_matrix[key])]
assert not matrix_diffs, matrix_diffs
print("B1: 135/135 matrix elements equal")

# Compare each fixed B2 coefficient in each Cartesian component.
b2 = ours["B2"]


def vector(key):
    return sp.Matrix(sp.sympify(b2[key], locals=names))


M, q = names["M"], names["q"]
E = sp.Matrix([names[f"E_{axis}"] for axis in "xyz"])
B = sp.Matrix([names[f"B_{axis}"] for axis in "xyz"])
fixed = {
    "acceleration": vector("a") - q / M * E,
    "H^A": vector("h00") - 5 * q * E,
    "H^D+H^F": vector("hD") + vector("hF") - q * E,
    "H'": vector("a0") + (M + q**2 / (2 * M)) * E,
    "W": vector("hM") - 2 * q * B,
    "U": vector("aM") - M * B,
}
assert all(all(sp.cancel(component) == 0 for component in value) for value in fixed.values())
assert blind["B2"]["a"] == "q*E/M"
assert blind["B2"]["W"] == "2*q" and blind["B2"]["U"] == "M"
print("B2: six fixed coefficient groups equal; free combinations checked in report")

# Four time-odd rows are zero in the blind JSON and absent from our export.
# Their absence was separately checked by rerunning level4_Q.py (see report).
source_diffs = []
for row in "ABCDEFXYZ":
    key = f"Q^{row}_x"
    if not equal(blind["B3"][key], ours["B3"].get(key, "0"), rename_blind=True):
        source_diffs.append(key)
assert not source_diffs, source_diffs
assert equal(blind["B3"]["w1Q_x"], ours["B3"]["w1Q_x"], rename_blind=True)
print("B3: 9/9 source rows and w1Q equal")

# Re-evaluate the blind generator inputs against both matrices.
for generator in blind["B4"].values():
    inputs = {key.replace("Kdot", "dotK"): sp.Matrix(sp.sympify(value, locals=names))
              for key, value in generator["inputs"].items()}
    for matrix in (blind_matrix, ours_matrix):
        for row in "ABCDEFXYZ":
            residual = sum(
                (expr(matrix[f"R^{row},{column}"]) * value for column, value in inputs.items()),
                sp.zeros(3, 1),
            )
            assert all(sp.cancel(component) == 0 for component in residual)
print("B4: seven generator inputs have zero residual with both matrices")
