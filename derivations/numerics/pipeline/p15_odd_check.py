"""Odd-parity RN perturbations: (1) derive the mode field equations in RW gauge and compare with
Burton & Osburn's odd-parity equations; (2) clean test of their odd master-function relations
(definition of h_odd from the fields, reconstruction of h_t, h_r, the two master equations with
their coefficients and sources).
Odd sector, one (l, m = 0) mode, exp(-i w t):  h_tA = h_t(r) X_A, h_rA = h_r(r) X_A, h_2 = 0 (RW gauge),
a_A = a_odd(r) X_A.  Martel-Poisson harmonics: X_A = -eps_A^B D_B Y, X_AB = -(eps_A^C D_B + eps_B^C D_A) D_C Y / 2.
For m = 0: X_phi = sin(th) Y', X_th = 0, X_thph = (sin(th) Y'' - cos(th) Y')/2.
Source projections (BO decompositions): E^{a phi} = P^a X^phi/(2 r^2), E^{th ph} = P X^{th ph}/r^4,
(nabla_b F^{phi b})_lin = Jflat X^phi / r^2,  with X^A, X^AB raised with the unit-sphere metric."""
import sympy as sp
t, r, th, ph = sp.symbols('t r theta phi')
M, Q, w, eps, L = sp.symbols('M Q omega epsilon L')
I = sp.I
Y = sp.Function('Y')(th)
ht, hr, ao = [sp.Function(n)(r) for n in ['ht', 'hr', 'ao']]
E = sp.exp(-I*w*t)
f = 1 - 2*M/r + Q**2/r**2
x = [t, r, th, ph]
g0 = sp.diag(-f, 1/f, r**2, r**2*sp.sin(th)**2)
Yp = sp.diff(Y, th)
Xph = sp.sin(th)*Yp
h = sp.zeros(4)
h[0, 3] = h[3, 0] = ht*Xph*E
h[1, 3] = h[3, 1] = hr*Xph*E
g = g0 + eps*h
A = [-Q/r, 0, 0, eps*ao*Xph*E]
gi = g0.inv() - eps*g0.inv()*h*g0.inv()
def lin(e): return sp.diff(e, eps).subs(eps, 0)
Gam = [[[sum(gi[a, d]*(sp.diff(g[d, b], x[c]) + sp.diff(g[d, c], x[b]) - sp.diff(g[b, c], x[d])) for d in range(4))/2
         for c in range(4)] for b in range(4)] for a in range(4)]
Gam = [[[lin(Gam[a][b][c])*eps + Gam[a][b][c].subs(eps, 0) for c in range(4)] for b in range(4)] for a in range(4)]
def Ric(i, j):
    return sum(sp.diff(Gam[a][i][j], x[a]) - sp.diff(Gam[a][i][a], x[j])
               + sum(Gam[a][a][d]*Gam[d][i][j] - Gam[a][j][d]*Gam[d][i][a] for d in range(4)) for a in range(4))
F = sp.Matrix(4, 4, lambda i, j: sp.diff(A[j], x[i]) - sp.diff(A[i], x[j]))
Fup = gi*F*gi
F2 = sum(F[i, j]*Fup[i, j] for i in range(4) for j in range(4))
Rij = {(i, j): Ric(i, j) for i in range(4) for j in range(i, 4)}
Rs = sum(gi[i, j]*Rij[(min(i, j), max(i, j))] for i in range(4) for j in range(4))
Elow = sp.zeros(4)
for (i, j), R_ in Rij.items():
    FF = sum(F[i, c]*(F*gi)[j, c] for c in range(4))
    Elow[i, j] = Elow[j, i] = lin(R_ - g[i, j]*Rs/2 - 2*(FF - g[i, j]*F2/4))
Eup = g0.inv()*Elow*g0.inv()
detg = g.det()
Max = [lin(sum(sp.diff(sp.sqrt(-detg)*Fup[a, c], x[c]) for c in range(4))/sp.sqrt(-detg)) for a in range(4)]
def leg(e):
    e = e.subs(sp.Derivative(Y, (th, 3)), sp.diff(-sp.cot(th)*Yp - L*Y, th))
    e = e.subs(sp.Derivative(Y, (th, 2)), -sp.cot(th)*Yp - L*Y)
    return e
Xup_ph = Xph/sp.sin(th)**2
Xthph = (sp.sin(th)*sp.diff(Y, th, 2) - sp.cos(th)*Yp)/2
Xup_thph = Xthph/sp.sin(th)**2
mine = {'Pt': 2*r**2*Eup[0, 3]/Xup_ph, 'Pr': 2*r**2*Eup[1, 3]/Xup_ph, 'P': r**4*Eup[2, 3]/Xup_thph,
        'Jflat': r**2*Max[3]/Xup_ph}
d = lambda e, n=1: sp.diff(e, r, n)
BO = {
 'Jflat': f*d(ao, 2) + 2*(M*r - Q**2)/r**3*d(ao) + (w**2/f - L/r**2)*ao + Q/r**2*d(ht) - 2*Q/r**3*ht + I*w*Q/r**2*hr,
 'Pt': d(ht, 2) + I*w*d(hr) + 2*I*w/r*hr - (L*r**2 - 4*M*r + 2*Q**2)/(f*r**4)*ht + 4*Q/r**2*d(ao),
 'Pr': I*w*d(ht) - 2*I*w/r*ht - (w**2 - f*(L - 2)/r**2)*hr + 4*I*w*Q/r**2*ao,
 'P': f*d(hr) - 2*(Q**2 - M*r)/r**3*hr + I*w/f*ht,
}
tf = {ht: sp.exp(r/3)*sp.sin(r), hr: sp.log(r)*r, ao: sp.sin(r/2)/r}
print('(1) odd-parity field equations, mine/BO (should be 1):', flush=True)
for (lv, Qv, wv) in [(2, sp.Rational(3, 5), sp.Rational(2, 7)), (3, sp.Rational(9, 10), sp.Rational(5, 3))]:
    vals = {M: 1, Q: Qv, w: wv, L: lv*(lv + 1)}
    Yt = sp.legendre(lv, sp.cos(th))
    for name in BO:
        out = []
        for (rv, thv) in [(sp.Rational(7, 2), sp.Rational(3, 5)), (sp.Rational(11, 2), sp.Rational(13, 10))]:
            a_ = leg(sp.expand(mine[name]/E)).subs(tf).doit().subs(vals).subs(Y, Yt).doit()
            b_ = BO[name].subs(tf).doit().subs(vals)
            out.append(complex(sp.N(a_.subs({r: rv, th: thv, t: 0}), 25))/complex(sp.N(b_.subs(r, rv), 25)))
        print(f'   l={lv} Q={Qv} w={wv}  {name:6s}', ', '.join(f'{z.real:.12f}{z.imag:+.1e}j' for z in out), flush=True)

print('(2) clean test of the odd master-function relations (residuals should vanish):', flush=True)
for (lv, Qv, wv) in [(2, sp.Rational(3, 5), sp.Rational(2, 7)), (4, sp.Rational(3, 10), sp.Rational(3, 2))]:
    Lv = lv*(lv + 1); lam = sp.Rational((lv + 2)*(lv - 1), 2)
    vals = {M: 1, Q: Qv, w: wv, L: Lv}
    fv = f.subs(vals)
    Ht, Hr, Ao = sp.exp(-r/7)*(1 + 1/r), sp.sin(r/3)/r, sp.log(r)/r**3
    sub = {ht: Ht, hr: Hr, ao: Ao}
    src = {k: v.subs(sub).doit().subs(vals) for k, v in BO.items()}
    Mv_, Qv_, wv_ = 1, Qv, wv
    hodd = (I*wv_*r*Hr - 2*Ht + r*d(Ht) + 4*Qv_/r*Ao)/lam                                       # (B1)
    tests = {}
    tests['(3.1) h_t'] = Ht - (r*fv/2*d(hodd) + fv/2*hodd - fv*r**2/((lv + 2)*(lv - 1))*src['Pt'])
    tests['(3.2) h_r'] = Hr - (-I*wv_*r/(2*fv)*hodd + r**2/(fv*(lv + 2)*(lv - 1))*src['Pr'])
    dd = lambda X: fv*d(fv*d(X))
    al = -fv*(Lv*r**2 - 6*Mv_*r + 4*Qv_**2)/r**4; be = 8*fv*Qv_/r**3
    si = -fv*(Lv*r**2 + 4*Qv_**2)/r**4; ga = fv*Qv_*(lv + 2)*(lv - 1)/(2*r**3)
    S = 4*fv*(Mv_*r - Qv_**2)/(r**2*(lv + 2)*(lv - 1))*src['Pt'] - 2*I*wv_*r/((lv + 2)*(lv - 1))*src['Pr'] \
        + 2*fv**2*r/((lv + 2)*(lv - 1))*d(src['Pt'])
    Z = fv*src['Jflat']
    tests['(3.3) h_odd eq.'] = dd(hodd) + (wv_**2 + al)*hodd + be*Ao - S
    tests['(3.4) a_odd eq.'] = dd(Ao) + ga*hodd + (wv_**2 + si)*Ao - Z
    print(f'   l={lv} Q={Qv} w={wv}', flush=True)
    for name, e in tests.items():
        vals_ = [abs(complex(sp.N(e.subs(r, rv), 25))) for rv in (sp.Rational(37, 10), sp.Rational(61, 10))]
        print(f'      {name:16s} residual {vals_[0]:.2e}  {vals_[1]:.2e}', flush=True)
