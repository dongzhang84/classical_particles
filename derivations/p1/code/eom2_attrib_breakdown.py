import sympy as sp, pickle, itertools
M, q = sp.symbols('M q'); R3 = range(3); qM = q / M
fullforce, contrib = pickle.load(open('attrib.pkl', 'rb'))
a = [sp.Symbol(f'a{i+1}') for i in R3]; ad = [sp.Symbol(f'a{i+1}d') for i in R3]
B = [sp.Symbol(f'B{i+1}') for i in R3]
Rm = lambda i, j: sp.Symbol(f'R0{min(i,j)+1}0{max(i,j)+1}')
W = lambda j, i, k: sp.Symbol(f'W{j+1}{i+1}{k+1}'); Wdot = lambda j, i, k: sp.Symbol(f'W{j+1}{i+1}{k+1}d')
dE = lambda i, k: sp.Symbol(f'dE{i+1}_{k+1}')
ddE = lambda i, k, l: sp.Symbol(f'ddE{i+1}_{min(k,l)+1}{max(k,l)+1}')
Fij = lambda i, j: sum(sp.LeviCivita(i, j, k) * B[k] for k in R3)
dFij = lambda i, j, k: (sp.Symbol(f'dF{min(i,j)+1}{max(i,j)+1}_{k+1}') * (1 if i < j else -1)) if i != j else 0
C3 = {c: sp.Symbol('C' + ''.join(str(x+1) for x in c)) for c in itertools.combinations_with_replacement(R3, 3)}
X = sp.symbols('x1:4'); g3 = -sum(C3[c] * X[c[0]] * X[c[1]] * X[c[2]] for c in C3)
d3g = lambda i, j, k: sp.diff(g3, X[i], X[j], X[k])
hs = lambda m, n: sp.Symbol(f'h{min(m,n)}{max(m,n)}')
dh = lambda m, n, r: sp.Symbol(f'h{min(m,n)}{max(m,n)}_{r}')
ddh = lambda m, n, r, s: sp.Symbol(f'h{min(m,n)}{max(m,n)}_{min(r,s)}{max(r,s)}')
fv = lambda m, n: 0 if m == n else sp.Symbol(f'f{min(m,n)}{max(m,n)}') * (1 if m < n else -1)
df = lambda m, n, r: 0 if m == n else sp.Symbol(f'f{min(m,n)}{max(m,n)}_{r}') * (1 if m < n else -1)
Za = [sp.Symbol(f'Za{i+1}') for i in R3]; Zad = [sp.Symbol(f'Za{i+1}d') for i in R3]
S = lambda f: sum(f(j) for j in R3)
def L(i): return -S(lambda j: Rm(i, j) * Za[j]) + qM * (S(lambda k: dE(i, k) * Za[k]) + S(lambda j: Fij(i, j) * Zad[j]))
def P(k): return qM * fv(k + 1, 0) - a[k] * hs(0, 0) / 2 - dh(k + 1, 0, 0) + dh(0, 0, k + 1) / 2
aZ = S(lambda j: a[j] * Za[j]); adZ = S(lambda j: ad[j] * Za[j]); aZd = S(lambda j: a[j] * Zad[j])
def terms(i):
    I = i + 1
    EMdev = qM * (S(lambda k: dE(i, k) * Za[k]) + S(lambda j: Fij(i, j) * Zad[j]))
    return [
     ('ZZ 2R_{0kij}Z^k Zd^j', 2 * S(lambda k: S(lambda j: W(k, i, j) * Za[k] * Zad[j]))),
     ('ZZ 2/3 Rdot ZZ', sp.Rational(2, 3) * S(lambda j: S(lambda k: Wdot(j, i, k) * Za[j] * Za[k]))),
     ('ZZ -3/2 T ZZ  (g00 cubic)', sp.Rational(1, 4) * S(lambda j: S(lambda k: d3g(i, j, k) * Za[j] * Za[k]))),
     ('ZZ +1/2 a_i R ZZ', a[i] / 2 * S(lambda j: S(lambda k: Rm(j, k) * Za[j] * Za[k]))),
     ('ZZ Zd_i(ad.Z + a.Zd)', Zad[i] * (adZ + aZd)),
     ('ZZ -1/2 a_i |Zd|^2', -a[i] / 2 * S(lambda j: Zad[j]**2)),
     ('ZZ qM[1/2 ZZ ddF_i0 + Z Zd dF_ij]', qM * (S(lambda k: S(lambda l: ddE(i, k, l) * Za[k] * Za[l])) / 2 + S(lambda j: S(lambda k: dFij(i, j, k) * Za[k] * Zad[j])))),
     ('ZZ (a.Z) qM(Z dF + F Zd)', aZ * EMdev),
     ('Zh Z^j d_j(qM f_i0 + 1/2 h00,i - h_i0,0)', S(lambda j: Za[j] * (qM * df(I, 0, j + 1) + ddh(0, 0, I, j + 1) / 2 - ddh(I, 0, 0, j + 1)))),
     ('Zh qM f_ij Zd^j', qM * S(lambda j: fv(I, j + 1) * Zad[j])),
     ('Zh -Zd^j(h0i,j - h0j,i + hij,0)', -S(lambda j: Zad[j] * (dh(0, I, j + 1) - dh(0, j + 1, I) + dh(I, j + 1, 0)))),
     ('Zh -1/2 Zd_i h00,0', -Zad[i] * dh(0, 0, 0) / 2),
     ('Zh -h_ik L_k', -S(lambda k: hs(I, k + 1) * L(k))),
     ('Zh -1/2 h00 qM(Z dF + F Zd)', -hs(0, 0) / 2 * EMdev),
     ('Zh 1/2 a_i (a.Z) h00', a[i] * aZ * hs(0, 0) / 2),
     ('Zh -1/2 a_i Z^j h00,j', -a[i] * S(lambda j: Za[j] * dh(0, 0, j + 1)) / 2),
     ('Zh (ad.Z + a.Zd) h0i', (adZ + aZd) * hs(0, I)),
     ('Zh -a_i Zd^j h0j', -a[i] * S(lambda j: Zad[j] * hs(0, j + 1))),
     ('Zh qM (a.Z) f_i0', qM * aZ * fv(I, 0)),
     ('hh -h_ik P_k', -S(lambda k: hs(I, k + 1) * P(k))),
     ('hh -1/2 h0i h00,0', -hs(0, I) * dh(0, 0, 0) / 2),
     ('hh -1/8 a_i h00^2', -a[i] * hs(0, 0)**2 / 8),
     ('hh -qM/2 h00 f_i0', -qM * hs(0, 0) * fv(I, 0) / 2),
    ]
def coeffs(expr):
    return dict(sp.Poly(sp.expand(expr), *sorted(expr.free_symbols - {M, q}, key=str)).terms()) if expr != 0 else {}
i = 0
tl = terms(i)
# map each monomial to the term(s) containing it
from collections import defaultdict
own = defaultdict(list)
for name, e in tl:
    for m in sp.Add.make_args(sp.expand(e)):
        c, mono = m.as_coeff_Mul()
        own[mono].append((name, c))
def coef_of(expr, mono):
    d = {}
    for m in sp.Add.make_args(sp.expand(expr)):
        c, mo = m.as_coeff_Mul()
        d[mo] = d.get(mo, 0) + c
    return d
fulld = coef_of(fullforce[i], None); cd = {F: coef_of(contrib[F][i], None) for F in contrib}
for name, e in tl:
    rows = []
    tot = {F: 0 for F in cd}; n = 0
    for m in sp.Add.make_args(sp.expand(e)):
        c, mono = m.as_coeff_Mul()
        shared = len(own[mono]) > 1
        fr = {F: sp.nsimplify(cd[F].get(mono, 0) / fulld.get(mono, 1)) for F in cd}
        rows.append((mono, c, fulld.get(mono, 0), fr, shared))
    # summarize: distinct fraction patterns
    pats = defaultdict(int)
    for mono, c, fc, fr, shared in rows:
        pats[(tuple(fr.items()), shared)] += 1
    print(name)
    for (fr, shared), k in pats.items():
        print('    %2d monomials  fractions %s%s' % (k, dict(fr), '  [monomial shared with another term]' if shared else ''))
