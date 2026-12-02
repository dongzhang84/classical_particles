# Usage: python eom2_attrib_compare.py eom2_explicit_res.pkl  (after the three eom2_attrib_derive.py runs); then python eom2_attrib_breakdown.py
import sympy as sp, pickle, itertools, sys
sys.setrecursionlimit(100000)
t = sp.Symbol('t'); M, q = sp.symbols('M q')
R3 = range(3)
def clean(e):
    rep = {}
    for i in range(1, 4):
        for nm in ('Za', 'Zb'):
            F = sp.Function(f'{nm}{i}')(t)
            rep[sp.Subs(sp.Derivative(F, (t, 2)), t, 0)] = sp.Symbol(f'{nm}{i}dd')
            rep[sp.Subs(sp.Derivative(F, t), t, 0)] = sp.Symbol(f'{nm}{i}d')
            rep[F.subs(t, 0)] = sp.Symbol(f'{nm}{i}')
    return e.xreplace(rep)
a = sp.symbols('a1:4'); E = sp.symbols('E1:4'); ad = sp.symbols('a1d:4'); Ed = sp.symbols('E1d:4')
zsub = {E[i]: M * a[i] / q for i in R3}; zsub.update({Ed[i]: M * ad[i] / q for i in R3})
sol = {}
for suf in ('', 'd'):
    Wd = {(j,i_,k): sp.Symbol(f'W{j}{i_}{k}{suf}') for j in range(1,4) for i_ in range(1,4) for k in range(1,4)}
    eqs = [Wd[j,i_,k] + Wd[j,k,i_] for (j,i_,k) in Wd] + [Wd[j,i_,k] + Wd[i_,k,j] + Wd[k,j,i_] for (j,i_,k) in Wd]
    sol.update(sp.solve(eqs, list(Wd.values()), dict=True)[0])
def lam2(path):
    res = pickle.load(open(path, 'rb'))
    return [sp.expand(clean(r[2]).subs(zsub).subs(sol)) for r in res]
full = lam2(sys.argv[1])
tog = {F: lam2(f'res_{F}.pkl') for F in ('nog0', 'nosq', 'nohinv')}
# residual = xdd - force, so force contribution = -residual
contrib = {F: [sp.expand(-(full[i] - tog[F][i])) for i in R3] for F in tog}
fullforce = [sp.expand(-full[i]) for i in R3]
pickle.dump((fullforce, contrib), open('attrib.pkl', 'wb'))
for i in R3:
    print('component', i, {F: len(sp.Add.make_args(contrib[F][i])) for F in contrib})
