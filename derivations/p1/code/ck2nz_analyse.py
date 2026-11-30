"""Recover V4 data conditions from ck2nz.py's saved raw equations.

The eps^1 r^2 coefficients are prescribed far-zone data.  This script can
reanalyse a cache created before ck2nz.py classified those columns correctly,
without rerunning the tensor calculation.
"""
import pickle
from pathlib import Path

import sympy as sp

from ckpt15_l1 import unknown_set, vec, solve_ordered

saved = pickle.loads((Path(__file__).resolve().parent / 'ck2nz_ii.pkl').read_bytes())
V = {k: unknown_set(f'k{k}') for k in (1, 2, 3)}
a2, e2, B2 = vec('A2'), vec('F2'), vec('C2')
for name in ('h00', 'a0', 'aM'):
    V[2][name] = [0, 0, 0]
data = a2 + e2 + B2 + [x for v in V[1].values() for x in v]
unknowns = [x for k in (3, 2) for v in V[k].values() for x in v
            if isinstance(x, sp.Symbol)]
_, conditions, _ = solve_ordered(saved['eqs'], unknowns, data)
print(f'{len(conditions)} scalar data conditions')
for condition in conditions:
    print(condition)
