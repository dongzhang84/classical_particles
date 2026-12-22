"""Step 1b-1 (part 1): even-parity mode equations of RN perturbations, derived here and compared
with Burton & Osburn 2020 (arXiv:2010.12984), their mode field equations for the even sector.

Setting (BO's conventions = ours): G_ab = 8 pi T_ab, nabla_b F^{ab} = 4 pi J^a,
A^(0)_t = -Q/r, RN in Schwarzschild coordinates.  Regge-Wheeler gauge, even parity, one (l, m=0)
mode with time dependence exp(-i w t):
  h_tt = Htt(r) Y, h_tr = Htr(r) Y, h_rr = Hrr(r) Y, h_AB = r^2 K(r) Omega_AB Y,
  A_t = -Q/r + at(r) Y, A_r = ar(r) Y, A_B = 0  (gauge a_sharp = 0).
Source projections, following BO's decompositions:
  E^{tt} = Qtt Y, E^{tr} = Qtr Y, E^{rr} = Qrr Y, E^{tA} = Qt Y^A/(2 r^2), E^{rA} = Qr Y^A/(2 r^2),
  E^{AB} = [Qflat Omega^AB Y + Qsharp Y^AB / r^2]/(2 r^2),
  (nabla_b F^{ab})_lin = Jt Y, Jr Y (a = t, r),  = Jsharp Y^A / r^2 (a = A),
with E^{ab} = (G^{ab} - 8 pi T_EM^{ab}) at first order (indices raised with the background).
Y(theta) satisfies Legendre's equation, Y^A = Omega^{AB} D_B Y, Y_AB = [D_A D_B + l(l+1)/2 Omega_AB] Y.
For each projection we check that it is theta-independent and compare with BO's expression.
"""
import sympy as sp
t, r, th, ph = sp.symbols('t r theta phi')
M, Q, w, eps, L = sp.symbols('M Q omega epsilon L')        # L = l(l+1)
I = sp.I
Y = sp.Function('Y')(th)
fn = {n: sp.Function(n)(r) for n in ['Htt', 'Htr', 'Hrr', 'K', 'at', 'ar']}
Htt, Htr, Hrr, K, at, ar = [fn[n] for n in ['Htt', 'Htr', 'Hrr', 'K', 'at', 'ar']]
E = sp.exp(-I*w*t)
f = 1 - 2*M/r + Q**2/r**2
x = [t, r, th, ph]
g0 = sp.diag(-f, 1/f, r**2, r**2*sp.sin(th)**2)
h = sp.zeros(4)
h[0, 0] = Htt*Y*E; h[0, 1] = h[1, 0] = Htr*Y*E; h[1, 1] = Hrr*Y*E
h[2, 2] = r**2*K*Y*E; h[3, 3] = r**2*sp.sin(th)**2*K*Y*E
g = g0 + eps*h
A = [-Q/r + eps*at*Y*E, eps*ar*Y*E, 0, 0]
gi = g0.inv() - eps*g0.inv()*h*g0.inv()                       # first-order inverse
def lin(e):
    return sp.diff(e, eps).subs(eps, 0)
Gam = [[[sum(gi[a, d]*(sp.diff(g[d, b], x[c]) + sp.diff(g[d, c], x[b]) - sp.diff(g[b, c], x[d]))
             for d in range(4))/2 for c in range(4)] for b in range(4)] for a in range(4)]
Gam = [[[lin(Gam[a][b][c])*eps + Gam[a][b][c].subs(eps, 0) for c in range(4)] for b in range(4)] for a in range(4)]
def Ric(i, j):
    return sum(sp.diff(Gam[a][i][j], x[a]) - sp.diff(Gam[a][i][a], x[j])
               + sum(Gam[a][a][d]*Gam[d][i][j] - Gam[a][j][d]*Gam[d][i][a] for d in range(4)) for a in range(4))
F = sp.Matrix(4, 4, lambda i, j: sp.diff(A[j], x[i]) - sp.diff(A[i], x[j]))
Fup = gi*F*gi
F2 = sum(F[i, j]*Fup[i, j] for i in range(4) for j in range(4))
# G_ab - 8 pi T_ab = R_ab - g_ab R/2 - 2 (F_ac F_b^c - g_ab F^2/4)
# (the full Einstein tensor is needed: off shell R^(1) != 0 where the source has a trace)
Rij = {}
for i in range(4):
    for j in range(i, 4):
        Rij[(i, j)] = Ric(i, j)
Rs = sum(gi[i, j]*Rij[(min(i, j), max(i, j))] for i in range(4) for j in range(4))
Elow = sp.zeros(4)
for i in range(4):
    for j in range(i, 4):
        FF = sum(F[i, c]*(F*gi)[j, c] for c in range(4))
        Elow[i, j] = Elow[j, i] = lin(Rij[(i, j)] - g[i, j]*Rs/2 - 2*(FF - g[i, j]*F2/4))
gi0 = g0.inv()
Eup = gi0*Elow*gi0
sqrtg = sp.sqrt(f*(1/f))*r**2*sp.sin(th)          # sqrt(-g0); linear part handled below
detg = g.det()
Max = [lin(sum(sp.diff(sp.sqrt(-detg)*Fup[a, c], x[c]) for c in range(4))/sp.sqrt(-detg)) for a in range(4)]
# Legendre: Y'' = -cot Y' - L Y
Yp = sp.diff(Y, th)
def leg(e):
    e = e.subs(sp.Derivative(Y, (th, 3)), sp.diff(-sp.cot(th)*Yp - L*Y, th))
    e = e.subs(sp.Derivative(Y, (th, 2)), -sp.cot(th)*Yp - L*Y)
    e = e.subs(sp.Derivative(Y, (th, 3)), 0)
    return e
Ytf = (sp.diff(Y, th, 2) + L*Y/2)                # Y_thth (unit-sphere, trace-free)
mine = {
 'Qtt': Eup[0, 0]/Y, 'Qtr': Eup[0, 1]/Y, 'Qrr': Eup[1, 1]/Y,
 'Qt': 2*r**2*Eup[0, 2]/Yp, 'Qr': 2*r**2*Eup[1, 2]/Yp,
 'Qflat': r**2*(Eup[2, 2]*r**2*0 + (Eup[2, 2] + Eup[3, 3]*sp.sin(th)**2))/Y,
 'Qsharp': 2*r**4*(Eup[2, 2] - (Eup[2, 2] + Eup[3, 3]*sp.sin(th)**2)/2)/Ytf,
 'Jt': Max[0]/Y, 'Jr': Max[1]/Y, 'Jsharp': r**2*Max[2]/Yp,
}
# Omega_AB E^AB = E^thth + sin^2 E^phph (Omega_thth = 1, Omega_phph = sin^2); traceless part on thth
d = sp.diff
BO = {
 'Jt': d(at, r, 2) + 2/r*d(at, r) + I*w*d(ar, r) - L/(r**2*f)*at + 2*I*w/r*ar
       + Q/(2*r**2*f)*d(Htt, r) - f*Q/(2*r**2)*d(Hrr, r) + Q/r**2*d(K, r) + Q*(Q**2 - M*r)/(r**5*f**2)*(Htt + f**2*Hrr),
 'Jr': I*w*d(at, r) + I*w*Q/(2*r**2*f)*Htt - I*w*f*Q/(2*r**2)*Hrr + I*w*Q/r**2*K - (w**2 - f*L/r**2)*ar,
 'Jsharp': f*d(ar, r) + I*w/f*at - 2*(Q**2 - M*r)/r**3*ar,
 'Qtt': -d(K, r, 2) - (2*Q**2 + r*(3*r - 5*M))/(f*r**3)*d(K, r) + f/r*d(Hrr, r) + (L - 2)/(2*f*r**2)*K
        - (4*Q**2 - r*(4*M + r*(L + 2)))/(2*r**4)*Hrr - Q**2/(r**4*f**2)*Htt - 2*Q/(r**2*f)*d(at, r) - 2*I*w*Q/(r**2*f)*ar,
 'Qtr': -I*w*d(K, r) - L/(2*r**2)*Htr + I*w*f/r*Hrr - I*w*(2*Q**2 + r*(r - 3*M))/(r**3*f)*K,
 'Qrr': f*(r - M)/r**2*d(K, r) - f/r*d(Htt, r) + (w**2 - f*(L - 2)/(2*r**2))*K - f**2/r**2*Hrr
        - (2*Q**2 - r*(4*M + r*L))/(2*r**4)*Htt - 2*I*w*f/r*Htr + 2*f*Q/r**2*d(at, r) + 2*I*w*f*Q/r**2*ar,
 'Qt': -d(Htr, r) - I*w*Hrr + 2*(Q**2 - M*r)/(r**3*f)*Htr - I*w/f*K - 4*Q/r**2*ar,
 'Qr': d(Htt, r) - f*d(K, r) - (r - M)/(r**2*f)*Htt + I*w*Htr + f*(r - M)/r**2*Hrr + 4*Q/r**2*at,
 'Qflat': f*d(K, r, 2) - d(Htt, r, 2) + 2*(r - M)/r**2*d(K, r) - (2/r - (r - M)/(r**2*f))*d(Htt, r)
          - f*(r - M)/r**2*d(Hrr, r) - 2*I*w*d(Htr, r) + L/(2*r**2*f)*(Htt - f**2*Hrr)
          + 2*(r - M)*(Q**2 - M*r)/(f**2*r**5)*(Htt + f**2*Hrr) + w**2*Hrr + w**2/f*K
          - 2*I*w*(r - M)/(r**2*f)*Htr - 4*Q/r**2*d(at, r) - 4*I*w*Q/r**2*ar,
 'Qsharp': Htt/f - f*Hrr,
}
# numerical comparison: random smooth test functions, several (r, theta) points
import random
random.seed(1)
tf = {Htt: sp.exp(r/3)*sp.sin(r), Htr: r**2*sp.cos(r/2), Hrr: sp.log(r)*r, K: sp.exp(-r/5)*r**3,
      at: sp.sin(r/2)/r, ar: sp.cos(r)*r}
for (lv, Qv, wv) in [(3, sp.Rational(3, 5), sp.Rational(2, 7)), (2, sp.Rational(9, 10), sp.Rational(5, 3)),
                     (6, sp.Rational(1, 4), 0)]:
  vals = {M: sp.Rational(1), Q: Qv, w: wv, L: lv*(lv + 1)}
  Yt = sp.legendre(lv, sp.cos(th))
  print(f'l = {lv}, Q = {Qv}, omega = {wv}:')
  for name in BO:
      out = []
      for (rv, thv) in [(sp.Rational(7, 2), sp.Rational(3, 5)), (sp.Rational(11, 2), sp.Rational(13, 10))]:
          a_ = leg(sp.expand(mine[name]/E))
          a_ = a_.subs(tf).doit().subs(vals).subs(Y, Yt).doit()
          b_ = BO[name].subs(tf).doit().subs(vals)
          av = complex(sp.N(a_.subs({r: rv, th: thv, t: 0}), 25))
          bv = complex(sp.N(b_.subs({r: rv}), 25))
          out.append((av, bv))
      ratio = [o[0]/o[1] for o in out]
      print(f'{name:7s} mine/BO = {ratio[0]:.15f}, {ratio[1]:.15f}', flush=True)
