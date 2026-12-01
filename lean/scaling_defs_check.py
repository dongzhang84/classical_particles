"""Check that the jet formulas in ChargedBH/Scaling.lean are the right ones:
with exactly the same index expressions, Reissner-Nordstrom (A = -q/r dt) satisfies
einEq = 0 (G_ab - 2(F_ac F_b^c - 1/4 g_ab F^2)) and maxw = 0, and Schwarzschild has ric = 0.
A wrong sign in the Ricci formula or in 4 pi T would make einEq nonzero.  Run: python3 scaling_defs_check.py"""
import sympy as sp
t, r, th, ph, M, q = sp.symbols('t r theta phi M q', positive=True)
X = [t, r, th, ph]; n = 4; R = range(n)
def check(f, Aval):
    g = sp.diag(-f, 1 / f, r**2, r**2 * sp.sin(th)**2)
    gi = g.inv()
    dg = [[[sp.diff(g[i, j], X[e]) for j in R] for i in R] for e in R]
    ddg = [[[[sp.diff(g[i, j], X[e], X[f2]) for j in R] for i in R] for f2 in R] for e in R]
    A = [Aval, 0, 0, 0]
    F = [[sp.diff(A[b], X[a]) - sp.diff(A[a], X[b]) for b in R] for a in R]
    dF = [[[sp.diff(F[a][b], X[e]) for b in R] for a in R] for e in R]
    S = sum
    dgi = lambda e, a, b: -S(gi[a, p] * dg[e][p][q_] * gi[q_, b] for p in R for q_ in R)
    Xf = lambda d, b, c: dg[b][d][c] + dg[c][d][b] - dg[d][b][c]
    dXf = lambda e, d, b, c: ddg[e][b][d][c] + ddg[e][c][d][b] - ddg[e][d][b][c]
    chr_ = {(a, b, c): sp.Rational(1, 2) * S(gi[a, d] * Xf(d, b, c) for d in R) for a in R for b in R for c in R}
    dchr = {(e, a, b, c): sp.Rational(1, 2) * S(dgi(e, a, d) * Xf(d, b, c) + gi[a, d] * dXf(e, d, b, c) for d in R)
            for e in R for a in R for b in R for c in R}
    ric = {(b, d): S(dchr[a, a, b, d] for a in R) - S(dchr[d, a, a, b] for a in R)
           + S(chr_[a, a, e] * chr_[e, b, d] for a in R for e in R) - S(chr_[a, d, e] * chr_[e, a, b] for a in R for e in R)
           for b in R for d in R}
    scal = S(gi[b, d] * ric[b, d] for b in R for d in R)
    ein = {(b, d): ric[b, d] - sp.Rational(1, 2) * g[b, d] * scal for b in R for d in R}
    Fup = {(a, b): S(gi[a, c] * gi[b, d] * F[c][d] for c in R for d in R) for a in R for b in R}
    dFup = {(e, a, b): S((dgi(e, a, c) * gi[b, d] + gi[a, c] * dgi(e, b, d)) * F[c][d] + gi[a, c] * gi[b, d] * dF[e][c][d]
                         for c in R for d in R) for e in R for a in R for b in R}
    F2 = S(F[a][b] * Fup[a, b] for a in R for b in R)
    T4 = {(a, b): S(F[a][c] * F[b][d] * gi[c, d] for c in R for d in R) - sp.Rational(1, 4) * g[a, b] * F2 for a in R for b in R}
    einEq = [sp.simplify(ein[a, b] - 2 * T4[a, b]) for a in R for b in R]
    maxw = [sp.simplify(S(dFup[b, a, b] for b in R) + S(chr_[a, b, c] * Fup[c, b] for b in R for c in R)
                        + S(chr_[b, b, c] * Fup[a, c] for b in R for c in R)) for a in R]
    return einEq, maxw, [sp.simplify(ric[b, d]) for b in R for d in R]
e1, m1, _ = check(1 - 2 * M / r + q**2 / r**2, -q / r)
_, _, r0 = check(1 - 2 * M / r, 0)
e2, _, _ = check(1 - 2 * M / r + q**2 / r**2, 0)       # negative control: drop the Coulomb field
print('RN: einEq = 0:', all(x == 0 for x in e1), ' maxw = 0:', all(x == 0 for x in m1))
print('Schwarzschild: ric = 0:', all(x == 0 for x in r0))
print('control (RN metric without its field): einEq nonzero:', any(x != 0 for x in e2))
