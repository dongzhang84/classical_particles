"""Step 1a-1: check the BGR closed-form static field (gr-qc/0609041, eqs. (302), (314)-(316)).

Metric  ds^2 = -(1-eps W) f dt^2 + (1+eps W)(dr^2/f + r^2 dOmega^2),  f = 1-2M/r+Q^2/r^2,
Potential  Phi = -A_t = Q/r + eps P.
Claim: W = c N/(r D) with N = (r-M)(b-M) - G2 cos th, D^2 = (r-M)^2+(b-M)^2-2(r-M)(b-M)cos th - G2 sin^2 th,
G2 = M^2-Q^2, c = 2m/(b sqrt f(b)), and P = (M r - Q^2)/(2 r Q) W, solves the linearized
Einstein-Maxwell equations away from the particle (r=b, th=0).
Conventions as in the first paper: G=c=1, 4pi T_ab = F_ac F_b^c - g_ab F^2/4, Phi = Q/r.
Checks: (1) residuals of all field equations vanish off the particle (exact rational points);
(2) near the particle W -> 2m/s and P -> q sqrt f(b)/s, s = proper distance, with
q fixed by Bonnor's condition m = q Q b sqrt f(b)/(M b - Q^2).
"""
import sympy as sp
t, r, th, ph = sp.symbols('t r theta phi')
M, Q, b, m, eps = sp.symbols('M Q b m epsilon', positive=True)
Wf = sp.Function('W')(r, th)
Pf = sp.Function('P')(r, th)
f = 1 - 2*M/r + Q**2/r**2
x = [t, r, th, ph]
g = sp.diag(-(1 - eps*Wf)*f, (1 + eps*Wf)/f, r**2*(1 + eps*Wf), r**2*sp.sin(th)**2*(1 + eps*Wf))
A = [-(Q/r + eps*Pf), 0, 0, 0]
gi = g.inv()

def lin(e):
    return sp.diff(e, eps).subs(eps, 0)

Gam = [[[sum(gi[a, d]*(sp.diff(g[d, bb], x[c]) + sp.diff(g[d, c], x[bb]) - sp.diff(g[bb, c], x[d]))
             for d in range(4))/2 for c in range(4)] for bb in range(4)] for a in range(4)]
def Ric(i, j):
    return sum(sp.diff(Gam[a][i][j], x[a]) - sp.diff(Gam[a][i][a], x[j])
               + sum(Gam[a][a][d]*Gam[d][i][j] - Gam[a][j][d]*Gam[d][i][a] for d in range(4))
               for a in range(4))
F = sp.Matrix(4, 4, lambda i, j: sp.diff(A[j], x[i]) - sp.diff(A[i], x[j]))
Fup = gi*F*gi
F2 = sum(F[i, j]*Fup[i, j] for i in range(4) for j in range(4))
detg = g.det()
# Einstein (trace-reversed, EM stress is traceless): R_ab = 8 pi T_ab = 2 (F_ac F_b^c - g_ab F^2/4)
eqs = {}
for (i, j) in [(0, 0), (1, 1), (2, 2), (3, 3), (1, 2)]:
    FF = sum(F[i, c]*(F*gi)[j, c] for c in range(4))
    eqs[f'E{i}{j}'] = lin(Ric(i, j) - 2*(FF - g[i, j]*F2/4))
for a in range(4):
    eqs[f'Max{a}'] = lin(sum(sp.diff(sp.sqrt(-detg)*Fup[a, c], x[c]) for c in range(4)))

G2 = M**2 - Q**2
N = (r - M)*(b - M) - G2*sp.cos(th)
D = sp.sqrt((r - M)**2 + (b - M)**2 - 2*(r - M)*(b - M)*sp.cos(th) - G2*sp.sin(th)**2)
fb = f.subs(r, b)
c = 2*m/(b*sp.sqrt(fb))
Wcl = c*N/(r*D)          # BGR (302): 2m/(b r) f(b)^(-1/2) N/D
Pcl = (M*r - Q**2)/(2*r*Q)*Wcl

pts = [dict(M=1, Q=sp.Rational(3, 5), b=7, r=sp.Rational(9, 2), th=sp.Rational(7, 10), m=1),
       dict(M=1, Q=sp.Rational(1, 3), b=5, r=11, th=sp.Rational(2, 1), m=1),
       dict(M=2, Q=sp.Rational(3, 2), b=9, r=sp.Rational(17, 4), th=sp.Rational(1, 5), m=1)]
print('(1) field-equation residuals off the particle (should all be 0 to working precision):')
for name, e in eqs.items():
    e2 = e.subs({Wf: Wcl, Pf: Pcl}).doit()
    vals = [sp.N(e2.subs({M: p['M'], Q: p['Q'], b: p['b'], m: p['m']}).subs({r: p['r'], th: p['th']}), 30)
            for p in pts]
    print(f'  {name}:', [sp.N(v, 3) for v in vals], flush=True)

print('(2) source normalization near the particle (ratios should be 1):')
s_ = sp.symbols('s', positive=True)
for p in pts[:2]:
    sub = {M: p['M'], Q: p['Q'], b: p['b'], m: 1}
    fbv = fb.subs(sub)
    q = (sub[M]*sub[b] - sub[Q]**2)/(sub[Q]*sub[b]*sp.sqrt(fbv))      # Bonnor with m = 1
    # approach along th = 0 from above: proper distance s = int dr/sqrt f
    for dr in [sp.Rational(1, 10**4), sp.Rational(1, 10**6)]:
        rr = sub[b] + dr
        s = sp.Integral(1/sp.sqrt(f.subs(sub)), (r, sub[b], rr))
        sv = sp.N(s, 30)
        Wv = sp.N(Wcl.subs(sub).subs({r: rr, th: 0}), 30)
        Pv = sp.N(Pcl.subs(sub).subs({r: rr, th: 0}), 30)
        print(f"  M={p['M']} Q={p['Q']} b={p['b']} dr={dr}: W s/(2m) = {sp.N(Wv*sv/2, 12)},"
              f"  P s/(q sqrt f_b) = {sp.N(Pv*sv/(q*sp.sqrt(fbv)), 12)}")
