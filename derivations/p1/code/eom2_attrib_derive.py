# Usage: FLAG=nog0|nosq|nohinv python eom2_attrib_derive.py  (drops the coordinate-time term, the normalization factor, or the perturbation in the inverse metric)
"""λ² part of the test-body Lorentz equation (coordinate time) in accelerated Fermi coordinates.
Instant t = 0 (any instant).  Background coefficients a, E, B, R_{0i0j}, R_{0jik} are linear in t (first time derivatives
enter); perturbations h, f (first order) and j, k (second order) carry value + first derivatives.
x^i(t) = λ Z1^i(t) + λ² Z2^i(t).  Result: coefficient of λ² in  ẍ^i - (force)^i, at t = 0."""
import sympy as sp, itertools, pickle, os
FLAG=os.environ['FLAG']
lam, t = sp.symbols('lambda t')
X = sp.symbols('x1:4'); co = (t,) + X
M, q = sp.symbols('M q')
def tl(name):   # time-linear background coefficient
    return sp.Symbol(name) + sp.Symbol(name + 'd') * t
a = [tl(f'a{i+1}') for i in range(3)]
E = [tl(f'E{i+1}') for i in range(3)]
B = [tl(f'B{i+1}') for i in range(3)]
R00 = sp.Matrix(3, 3, lambda i, j: tl(f'R0{min(i,j)+1}0{max(i,j)+1}'))
W = [[[tl(f'W{j+1}{i+1}{k+1}') for k in range(3)] for i in range(3)] for j in range(3)]   # R_{0jik}
Rs = lambda i, k, j, l: sp.Symbol(f'S{i+1}{k+1}{j+1}{l+1}')                                       # R_{ikjl}
C3 = {c: sp.Symbol('C' + ''.join(str(x+1) for x in c)) for c in itertools.combinations_with_replacement(range(3), 3)}
ax = sum(a[i] * X[i] for i in range(3))
g = sp.zeros(4, 4)
g[0, 0] = -(1 + ax)**2 - sum(R00[i, j] * X[i] * X[j] for i in range(3) for j in range(3)) \
    - sum(C3[c] * X[c[0]] * X[c[1]] * X[c[2]] for c in C3)
for i in range(3):
    g[0, i+1] = g[i+1, 0] = -sp.Rational(2, 3) * sum(W[j][i][k] * X[j] * X[k] for j in range(3) for k in range(3))
    for j in range(3):
        g[i+1, j+1] = (1 if i == j else 0) - sp.Rational(1, 3) * sum(Rs(i, k, j, l) * X[k] * X[l] for k in range(3) for l in range(3))
dFi0 = sp.Matrix(3, 3, lambda i, k: sp.Symbol(f'dE{i+1}_{k+1}'))                  # ∂_k F_{i0}
ddFi0 = {}
for i in range(3):
    for k, l in itertools.combinations_with_replacement(range(3), 2):
        ddFi0[(i, k, l)] = ddFi0[(i, l, k)] = sp.Symbol(f'ddE{i+1}_{k+1}{l+1}')
dFij = lambda i, j, k: (sp.Symbol(f'dF{min(i,j)+1}{max(i,j)+1}_{k+1}') * (1 if i < j else -1)) if i != j else 0
Fb = sp.zeros(4, 4)
for i in range(3):
    Fb[i+1, 0] = E[i] + sum(dFi0[i, k] * X[k] for k in range(3)) + sp.Rational(1, 2) * sum(ddFi0[(i, k, l)] * X[k] * X[l] for k in range(3) for l in range(3))
    Fb[0, i+1] = -Fb[i+1, 0]
    for j in range(3):
        Fb[i+1, j+1] = sum(sp.LeviCivita(i, j, k) * B[k] for k in range(3)) + sum(dFij(i, j, k) * X[k] for k in range(3))
def pert(name, sym, second=False):
    P = sp.zeros(4, 4)
    for m in range(4):
        for n in range(4):
            if (sym and n < m) or ((not sym) and n <= m): continue
            base = f'{name}{m}{n}'
            v = sp.Symbol(base) + sum(sp.Symbol(f'{base}_{r}') * co[r] for r in range(4))
            if second:   # second derivatives: space-space and space-time (time-time not needed at this order)
                for r in range(4):
                    for s_ in range(max(r, 1), 4):
                        v += sp.Symbol(f'{base}_{r}{s_}') * co[r] * co[s_] * (sp.Rational(1, 2) if r == s_ else 1)
            P[m, n] = v; P[n, m] = v if sym else -v
    return P
h = pert('h', True, second=True); jj = pert('j', True); f = pert('f', False); kk = pert('k', False)
Z1 = [sp.Function(f'Za{i+1}')(t) for i in range(3)]
Z2 = [sp.Function(f'Zb{i+1}')(t) for i in range(3)]
traj = {X[i]: lam * Z1[i] + lam**2 * Z2[i] for i in range(3)}
def tr(e, n=2):
    e = sp.expand(e)
    return sum(e.coeff(lam, k) * lam**k for k in range(n + 1))
G = (g + lam * h + lam**2 * jj)
Ft = (Fb + lam * f + lam**2 * kk)
eta = sp.diag(-1, 1, 1, 1)
# derivatives first (in t, x), then substitute trajectory and truncate
dG = [[[sp.diff(G[m, n], co[r]) for r in range(4)] for n in range(4)] for m in range(4)]
sub = lambda e: tr(e.subs(traj))
print('substituting...', flush=True)
Gs = G.applyfunc(sub)
dGs = [[[sub(dG[m][n][r]) for r in range(4)] for n in range(4)] for m in range(4)]
Fs = Ft.applyfunc(sub)
D = (Gs - (lam*h).applyfunc(sub)).applyfunc(sp.expand) - eta if FLAG=='nohinv' else Gs - eta
Ginv = (eta - eta * D * eta + eta * D * eta * D * eta).applyfunc(tr)
xd = [sp.Integer(1)] + [sp.diff(traj[X[i]], t) for i in range(3)]
xdd = [0] + [sp.diff(traj[X[i]], t, 2) for i in range(3)]
def chris(m, a_, b_):
    return sum(Ginv[m, s] * (dGs[s][a_][b_] + dGs[s][b_][a_] - dGs[a_][b_][s]) for s in range(4)) / 2
print('christoffels...', flush=True)
norm = tr(-sum(Gs[al, be] * xd[al] * xd[be] for al in range(4) for be in range(4)))
dn = tr(norm - 1)
sq = tr(1 + dn / 2 - dn**2 / 8)
if FLAG=='nosq': sq = sp.Integer(1)
res = []
for i in range(3):
    I = i + 1
    acc = -sum(tr(chris(I, al, be) * xd[al] * xd[be]) for al in range(4) for be in range(4)) \
          + (0 if FLAG=='nog0' else sum(tr(chris(0, al, be) * xd[al] * xd[be] * xd[I]) for al in range(4) for be in range(4)))
    Fup = lambda m, n: sum(Ginv[m, s] * Fs[s, n] for s in range(4))
    lor = (q / M) * sq * (sum(Fup(I, n) * xd[n] for n in range(4)) - sum(Fup(0, n) * xd[n] for n in range(4)) * xd[I])
    expr = tr(xdd[I] - acc - lor)
    s2 = sp.expand(expr.coeff(lam, 2).subs(t, 0))
    s1 = sp.expand(expr.coeff(lam, 1).subs(t, 0)); s0 = sp.expand(expr.coeff(lam, 0).subs(t, 0))
    res.append((s0, s1, s2))
    print('component', i, 'terms λ0,λ1,λ2:', len(sp.Add.make_args(s0)), len(sp.Add.make_args(s1)), len(sp.Add.make_args(s2)), flush=True)
pickle.dump(res, open(f'res_{FLAG}.pkl', 'wb'))
print('done')
