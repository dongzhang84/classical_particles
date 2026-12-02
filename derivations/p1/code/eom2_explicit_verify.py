import sympy as sp, pickle, itertools
out = pickle.load(open('eom2_explicit_reduced.pkl', 'rb'))
raw_res = pickle.load(open('eom2_explicit_res.pkl', 'rb'))
t = sp.Symbol('t'); M, q = sp.symbols('M q')
def clean(e):
    rep = {}
    for i in range(1, 4):
        for nm in ('Za', 'Zb'):
            F = sp.Function(f'{nm}{i}')(t)
            rep[sp.Subs(sp.Derivative(F, (t, 2)), t, 0)] = sp.Symbol(f'{nm}{i}dd')
            rep[sp.Subs(sp.Derivative(F, t), t, 0)] = sp.Symbol(f'{nm}{i}d')
            rep[F.subs(t, 0)] = sp.Symbol(f'{nm}{i}')
    return e.xreplace(rep)
R3 = range(3)
a = [sp.Symbol(f'a{i+1}') for i in R3]; ad = [sp.Symbol(f'a{i+1}d') for i in R3]
B = [sp.Symbol(f'B{i+1}') for i in R3]
Rm = lambda i, j: sp.Symbol(f'R0{min(i,j)+1}0{max(i,j)+1}')
W = lambda j, i, k: sp.Symbol(f'W{j+1}{i+1}{k+1}')          # R_{0jik}
Wdot = lambda j, i, k: sp.Symbol(f'W{j+1}{i+1}{k+1}d')      # time derivative of R_{0jik}
dE = lambda i, k: sp.Symbol(f'dE{i+1}_{k+1}')              # ∂_k F_{i0}
ddE = lambda i, k, l: sp.Symbol(f'ddE{i+1}_{min(k,l)+1}{max(k,l)+1}')
Fij = lambda i, j: sum(sp.LeviCivita(i, j, k) * B[k] for k in R3)
dFij = lambda i, j, k: (sp.Symbol(f'dF{min(i,j)+1}{max(i,j)+1}_{k+1}') * (1 if i < j else -1)) if i != j else 0
C3 = {c: sp.Symbol('C' + ''.join(str(x+1) for x in c)) for c in itertools.combinations_with_replacement(R3, 3)}
X = sp.symbols('x1:4')
g3 = -sum(C3[c] * X[c[0]] * X[c[1]] * X[c[2]] for c in C3)      # third-order part of g00
d3g = lambda i, j, k: sp.diff(g3, X[i], X[j], X[k])
def hs(m, n):  # symmetric h value
    m, n = min(m, n), max(m, n); return sp.Symbol(f'h{m}{n}')
def dh(m, n, r):
    m, n = min(m, n), max(m, n); return sp.Symbol(f'h{m}{n}_{r}')
def ddh(m, n, r, s):
    m, n = min(m, n), max(m, n); r, s = min(r, s), max(r, s); return sp.Symbol(f'h{m}{n}_{r}{s}')
def fv(m, n):   # antisymmetric first-order field strength f_{mn}
    if m == n: return 0
    return sp.Symbol(f'f{min(m,n)}{max(m,n)}') * (1 if m < n else -1)
def df(m, n, r):
    if m == n: return 0
    return sp.Symbol(f'f{min(m,n)}{max(m,n)}_{r}') * (1 if m < n else -1)
def jv(m, n): m, n = min(m, n), max(m, n); return sp.Symbol(f'j{m}{n}')
def dj(m, n, r): m, n = min(m, n), max(m, n); return sp.Symbol(f'j{m}{n}_{r}')
def kv(m, n):
    if m == n: return 0
    return sp.Symbol(f'k{min(m,n)}{max(m,n)}') * (1 if m < n else -1)
Za = [sp.Symbol(f'Za{i+1}') for i in R3]; Zad = [sp.Symbol(f'Za{i+1}d') for i in R3]
Zb = [sp.Symbol(f'Zb{i+1}') for i in R3]; Zbd = [sp.Symbol(f'Zb{i+1}d') for i in R3]; Zbdd = [sp.Symbol(f'Zb{i+1}dd') for i in R3]
qM = q / M
def L(i, Z, Zd):     # first-order deviation operator (per unit mass)
    return -sum(Rm(i, j) * Z[j] for j in R3) + qM * (sum(dE(i, k) * Z[k] for k in R3) + sum(Fij(i, j) * Zd[j] for j in R3))
def P(i, val, dval, F):    # first-order force from a perturbation (metric val/dval, field strength F)
    return qM * F(i + 1, 0) - a[i] * val(0, 0) / 2 - dval(i + 1, 0, 0) + dval(0, 0, i + 1) / 2
aZ = sum(a[j] * Za[j] for j in R3); adZ = sum(ad[j] * Za[j] for j in R3); aZd = sum(a[j] * Zad[j] for j in R3)
Zd2 = sum(Zad[j]**2 for j in R3)
for i in R3:
    I = i + 1
    N_ZZ = (2 * sum(W(k, i, j) * Za[k] * Zad[j] for k in R3 for j in R3)
            + sp.Rational(2, 3) * sum(Wdot(j, i, k) * Za[j] * Za[k] for j in R3 for k in R3)
            + sp.Rational(1, 4) * sum(d3g(i, j, k) * Za[j] * Za[k] for j in R3 for k in R3)
            + a[i] / 2 * sum(Rm(j, k) * Za[j] * Za[k] for j in R3 for k in R3)
            + Zad[i] * (adZ + aZd) - a[i] * Zd2 / 2
            + qM * (sum(ddE(i, k, l) * Za[k] * Za[l] for k in R3 for l in R3) / 2
                    + sum(dFij(i, j, k) * Za[k] * Zad[j] for j in R3 for k in R3)
                    + aZ * (sum(dE(i, k) * Za[k] for k in R3) + sum(Fij(i, j) * Zad[j] for j in R3))))
    N_Zh = (sum(Za[j] * (qM * df(I, 0, j + 1) + ddh(0, 0, I, j + 1) / 2 - ddh(I, 0, 0, j + 1)) for j in R3)
            + qM * sum(fv(I, j + 1) * Zad[j] for j in R3)
            - sum(Zad[j] * (dh(0, I, j + 1) - dh(0, j + 1, I)) for j in R3)
            - sum(Zad[j] * dh(I, j + 1, 0) for j in R3) - Zad[i] * dh(0, 0, 0) / 2
            - sum(hs(I, k + 1) * L(k, Za, Zad) for k in R3)
            - hs(0, 0) / 2 * qM * (sum(dE(i, k) * Za[k] for k in R3) + sum(Fij(i, j) * Zad[j] for j in R3))
            + a[i] * aZ * hs(0, 0) / 2 - a[i] * sum(Za[j] * dh(0, 0, j + 1) for j in R3) / 2
            + adZ * hs(0, I) - a[i] * sum(Zad[j] * hs(0, j + 1) for j in R3) + hs(0, I) * aZd
            + qM * aZ * fv(I, 0))
    P1 = lambda k: P(k, hs, dh, fv)
    N_hh = (-sum(hs(I, k + 1) * P1(k) for k in R3) - hs(0, I) * dh(0, 0, 0) / 2
            - a[i] * hs(0, 0)**2 / 8 - qM * hs(0, 0) * fv(I, 0) / 2)
    rhs = L(i, Zb, Zbd) + P(i, jv, dj, kv) + N_ZZ + N_Zh + N_hh
    resid = clean(out[i][1])
    sol = {}
    for suf in ('', 'd'):
        Wd = {(j,i_,k): sp.Symbol(f'W{j}{i_}{k}{suf}') for j in range(1,4) for i_ in range(1,4) for k in range(1,4)}
        eqs = [Wd[j,i_,k] + Wd[j,k,i_] for (j,i_,k) in Wd] + [Wd[j,i_,k] + Wd[i_,k,j] + Wd[k,j,i_] for (j,i_,k) in Wd]
        sol.update(sp.solve(eqs, list(Wd.values()), dict=True)[0])
    diff = sp.expand((resid - (Zbdd[i] - rhs)).subs(sol))
    print('component', i, 'difference terms:', len(sp.Add.make_args(diff)) if diff != 0 else 0)
    if diff != 0: print('   ', diff)
    # q = 0 vacuum limit, on the raw (un-reduced) λ² coefficient: q = 0 forces a = 0 at zeroth order
    raw = clean(raw_res[i][2])
    lim = {q: 0, **{x: 0 for x in a + ad}}
    d0 = sp.expand((raw - (Zbdd[i] - rhs)).subs(lim).subs(sol))
    print('component', i, 'q=0 vacuum limit, difference terms:', len(sp.Add.make_args(d0)) if d0 != 0 else 0)
    if d0 != 0: print('   ', d0)
