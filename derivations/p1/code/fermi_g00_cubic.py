"""Third-order coefficient of g00 in accelerated, non-rotating Fermi coordinates.
g00 = -(1+a.x)^2 - R_{0i0j} x^i x^j - T_{ijk} x^i x^j x^k + O(x^4)
g0i = -(2/3) R_{0jik} x^j x^k + G_{i,jkl} x^j x^k x^l,  gij = delta - (1/3) R_{ikjl} x^k x^l + H_{ij,klm} x^k x^l x^m
Coefficients are functions of t.  Compute R_{0i0j}(x) to O(x), take nabla_k at x=0, symmetrize over (ijk)."""
import sympy as sp, itertools
t = sp.Symbol('t'); X = sp.symbols('x1:4'); co = (t,) + X; R3 = range(3)
fn = lambda n: sp.Function(n)(t)
a = [fn(f'a{i+1}') for i in R3]
E00 = lambda i, j: fn(f'E{min(i,j)+1}{max(i,j)+1}')                 # R_{0i0j}
# magnetic part R_{0jik}: antisymmetric in (i,k), cyclic: parametrize by B_{lm}: R_{0jik} = eps_{ikl} Bm_{jl}, traceless Bm
Bm = [[fn(f'Bm{j+1}{l+1}') for l in R3] for j in R3]
Wf = lambda j, i, k: sum(sp.LeviCivita(i, k, l) * Bm[j][l] for l in R3)
# spatial Riemann via 3x3 symmetric "Ricci-like" tensor P (3D curvature is fixed by a symmetric tensor)
Pm = [[fn(f'P{min(i,j)+1}{max(i,j)+1}') for j in R3] for i in R3]
def Rs(i, k, j, l):   # R_{ikjl} = eps_{ikm} eps_{jln} P_{mn}
    return sum(sp.LeviCivita(i, k, m) * sp.LeviCivita(j, l, n) * Pm[m][n] for m in R3 for n in R3)
mon3 = list(itertools.combinations_with_replacement(R3, 3))
T = {c: fn('T' + ''.join(str(x+1) for x in c)) for c in mon3}
cub = lambda name: sum(fn(name + ''.join(str(x+1) for x in c)) * X[c[0]] * X[c[1]] * X[c[2]] for c in mon3)
ax = sum(a[i] * X[i] for i in R3)
g = sp.zeros(4, 4)
g[0, 0] = -(1 + ax)**2 - sum(E00(i, j) * X[i] * X[j] for i in R3 for j in R3) - sum(T[c] * X[c[0]] * X[c[1]] * X[c[2]] for c in mon3)
for i in R3:
    g[0, i+1] = g[i+1, 0] = -sp.Rational(2, 3) * sum(Wf(j, i, k) * X[j] * X[k] for j in R3 for k in R3) + cub(f'G{i+1}_')
    for j in range(i, 3):
        g[i+1, j+1] = g[j+1, i+1] = (1 if i == j else 0) - sp.Rational(1, 3) * sum(Rs(i, k, j, l) * X[k] * X[l] for k in R3 for l in R3) + cub(f'H{i+1}{j+1}_')
lam = sp.Symbol('lam')
def trunc(e, n):   # keep terms of total degree <= n in x
    e = sp.expand(e.subs({x: lam * x for x in X}))
    return sp.expand(sum(e.coeff(lam, k) for k in range(n + 1)))
eta = sp.diag(-1, 1, 1, 1); D = g - eta
gi = (eta - eta * D * eta + eta * D * eta * D * eta).applyfunc(lambda e: trunc(e, 2))
dg = [[[sp.diff(g[m, n], co[r]) for r in range(4)] for n in range(4)] for m in range(4)]
Gam = [[[trunc(sum(gi[m, s] * (dg[s][b][c] + dg[s][c][b] - dg[b][c][s]) for s in range(4)) / 2, 2) for c in range(4)] for b in range(4)] for m in range(4)]
def Rup(r, s, m, n):   # R^r_{smn} = d_m Gam^r_{ns} - d_n Gam^r_{ms} + Gam^r_{ml} Gam^l_{ns} - Gam^r_{nl} Gam^l_{ms}
    e = sp.diff(Gam[r][n][s], co[m]) - sp.diff(Gam[r][m][s], co[n]) \
        + sum(Gam[r][m][l] * Gam[l][n][s] - Gam[r][n][l] * Gam[l][m][s] for l in range(4))
    return trunc(e, 1)
def Rdown(p, s, m, n):
    return trunc(sum(g[p, r] * Rup(r, s, m, n) for r in range(4)), 1)
at0 = lambda e: e.subs({x: 0 for x in X})
# consistency: R_{0i0j}(0) = E00, R_{0jik}(0) = W, R_{ikjl}(0) = Rs
ok = all(sp.simplify(at0(Rdown(0, i+1, 0, j+1)) - E00(i, j)) == 0 for i in R3 for j in R3)
print('R_{0i0j}(0) = E:', ok, flush=True)
# nabla_k R_{0i0j} at 0 (Christoffels at 0: Gam^0_{0k} = Gam^k_{00} = a_k, rest 0)
Rf = {}
def Rcomp(p, s, m, n):
    key = (p, s, m, n)
    if key not in Rf: Rf[key] = Rdown(p, s, m, n)
    return Rf[key]
G0 = [[[at0(Gam[m][b][c]) for c in range(4)] for b in range(4)] for m in range(4)]
print('Christoffels at 0:', [(m, b, c, G0[m][b][c]) for m in range(4) for b in range(4) for c in range(b, 4) if G0[m][b][c] != 0], flush=True)
def nablaR(k, p, s, m, n):   # nabla_k R_{psmn} at 0
    idx = (p, s, m, n)
    e = at0(sp.diff(Rcomp(*idx), co[k]))
    for slot in range(4):
        for l in range(4):
            new = list(idx); new[slot] = l
            if G0[l][k][idx[slot]] != 0:
                e -= G0[l][k][idx[slot]] * at0(Rcomp(*new))
    return sp.expand(e)
DR = {}
for c in mon3:
    i, j, k = c
    perms = set(itertools.permutations(c))
    s_ = sum(nablaR(kk + 1, 0, ii + 1, 0, jj + 1) for (ii, jj, kk) in perms) / len(perms)
    DR[c] = sp.expand(s_)
Dsym = {c: sp.Symbol('D' + ''.join(str(x+1) for x in c)) for c in mon3}   # nabla_(k R_{0i0j)} symmetrized
sol = sp.solve([DR[c] - Dsym[c] for c in mon3], [T[c] for c in mon3], dict=True)[0]
for c in mon3:
    print(c, sp.factor(sol[T[c]]))
print('=> T_ijk = (1/3) nabla_(k R_0i0j) + (4/3) a_(k R_0i0j)   (monomial coefficients above)')
