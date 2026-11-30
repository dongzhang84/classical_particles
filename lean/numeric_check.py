"""Numerical check of the statements L1–L10 at random rational points, independent of Lean.
Reads the same blind_results.json as lean_gen.py.  Run: python3 numeric_check.py"""
import json, random, re, pathlib
from fractions import Fraction as Fr

d = json.load(open(pathlib.Path(__file__).parent / '../derivations/p1/code/blind_results.json'))
ROWS = 'ABCDEFXYZ'
DATA = ['D^A', 'D^C', 'D^E', 'D^F', 'E^0', 'E^C']
UNK = ['H^A', 'H^D', 'H^E', 'H^F', 'Kdot^B', 'Kdot^C', "H'", "Kdot'^B", "Kdot'^C"]
ev = lambda e, M, q: eval(re.sub(r'(\d+)', r'Fr(\1)', e), {'Fr': Fr, 'M': M, 'q': q, 'cx': Fr(1)})
rnd = lambda: Fr(random.randint(-30, 30), random.randint(1, 9))
w = {1: [0, Fr(-2, 3), 0, Fr(2, 3), 1, 0, 0, 0, 0], 2: [-1, Fr(-2, 3), 0, 1, 0, 1, 0, 0, 0],
     3: [0, 1, 3, 0, 0, 0, 0, 0, 0], 4: [0, 0, 0, 0, 0, 0, 0, 1, 3]}
ok = True
for trial in range(20):
    M, q = rnd(), rnd()
    while M == 0 or q == 0:
        M, q = rnd(), rnd()
    AD = [[ev(d['B1'][f'R^{r},{c}'], M, q) for c in DATA] for r in ROWS]
    U = [[ev(d['B1'][f'R^{r},{c}'], M, q) for c in UNK] for r in ROWS]
    lm = lambda v, B: [sum(v[i] * B[i][j] for i in range(9)) for j in range(len(B[0]))]
    ok &= all(x == 0 for k in w for x in lm(w[k], U))                                  # L1
    v = [rnd() for _ in range(9)]                                                        # L2b on a random null vector
    lam = [rnd() for _ in range(4)]
    nv = [sum(lam[k - 1] * w[k][i] for k in w) for i in range(9)]
    ok &= nv == [sum(c * w[k][i] for k, c in zip(w, [nv[4], -nv[0], nv[2] / 3, nv[8] / 3])) for i in range(9)]
    ok &= lm(w[1], AD) == [2 * M, -4 * M, 0, 0, 4 * q, -4 * q]                          # L3
    ok &= all(x == 0 for k in (2, 3, 4) for x in lm(w[k], AD))                           # L4
    for g in d['B4'].values():                                                           # L5 (blind inputs)
        vec = [ev(g['inputs'][c].strip('[]').split(',')[0], M, q) for c in DATA + UNK]
        ok &= all(sum(row[j] * vec[j] for j in range(6)) + sum(U[i][j] * vec[6 + j] for j in range(9)) == 0
                  for i, row in enumerate(AD))
    a = rnd(); E = M * a / q                                             # L6
    ok &= (-4 * M * a + 4 * q * E == 0) == (M * a == q * E)
    E = [rnd() for _ in range(3)]; a = [q * e / M for e in E]; c00 = rnd()              # L7
    c = [[rnd() for _ in range(3)] for _ in range(3)]
    for i in range(3):
        lhs = 2 * M * (2 * c00 * a[i] - sum(c[i][j] * a[j] for j in range(3))) \
            + 4 * q * (Fr(1, 2) * sum(c[i][j] * E[j] for j in range(3)) - Fr(1, 2) * c00 * E[i])
        ok &= lhs == 2 * q * c00 * E[i]
    # L10: random data satisfying the master relation -> eom1 holds
    hR00 = rnd(); dh00, fR, z, zd = ([rnd() for _ in range(3)] for _ in range(4))
    Rt, Fs, dF = ([[rnd() for _ in range(3)] for _ in range(3)] for _ in range(3))
    S = sum(a[j] * z[j] for j in range(3))
    for i in range(3):
        dthi0 = rnd()
        # solve master for zdd_i
        rest = 2 * M * (dh00[i] - 2 * a[i] * S - 2 * sum(Rt[i][j] * z[j] for j in range(3))) - 4 * M * dthi0 \
            + 4 * q * (fR[i] + sum(z[k] * dF[i][k] for k in range(3)) + sum(Fs[i][j] * zd[j] for j in range(3))) \
            - 2 * q * (hR00 - 2 * S) * E[i]
        zdd = rest / (4 * M)
        rhs = -M * sum(Rt[i][j] * z[j] for j in range(3)) + q * (sum(z[k] * dF[i][k] for k in range(3))
              + sum(Fs[i][j] * zd[j] for j in range(3))) + q * fR[i] - Fr(1, 2) * q * hR00 * E[i] \
              - M * dthi0 + Fr(1, 2) * M * dh00[i]
        ok &= M * zdd == rhs
    # L8: GW printed values, generator xi0 of Table 5 (coefficients of c)
    ADgw = [row[:] for row in AD]
    ADgw[0][1] = 0; ADgw[5][0] = 0; ADgw[5][1] = Fr(-3, 2) * M; ADgw[5][2] = Fr(3, 2) * M; ADgw[5][3] = Fr(-9, 2) * M
    gd = [2, 1, 0, 0, 0, 0]; gu = [0, 0, 0, 0, -2 * M, 0, q, 0, q]
    res = [sum(ADgw[i][j] * gd[j] for j in range(6)) + sum(U[i][j] * gu[j] for j in range(9)) for i in range(9)]
    ok &= res[0] == M and res[5] == M / 2
ok &= (Fr(-3) != Fr(1, 2)) and (Fr(10, 3) != Fr(-1, 6)) and (Fr(-6) != 1) and (Fr(-1) != 0)   # L9
print('numeric check of L1-L10:', 'PASS' if ok else 'FAIL')
