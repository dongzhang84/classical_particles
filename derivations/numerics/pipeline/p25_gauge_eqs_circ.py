"""Sec. 4.5 groundwork: equations for the gauge vector taking a RW-gauge mode (omega != 0) to Lorenz gauge.
Even: xi_a = (xt Y, xr Y, X d_A Y) e^{-i w t};  odd: xi_A = Z X_A e^{-i w t} (X_A odd vector harmonic, m = 0 form).
Lorenz condition Z_b[h + L_xi g] = 0, Z_b = g^{ac} nabla_c hbar_ab.  RW-gauge fields: even h_tt = Htt Y,
h_tr = Htr Y, h_rr = Hrr Y, h_AB = r^2 K Omega_AB Y; odd h_tA = ht X_A, h_rA = hr X_A.
Prints the projected operators (coefficients of Y for b = t, r; of d_A Y or X_A for b = A)."""
import sympy as sp
t, r, th, ph = sp.symbols('t r theta phi')
M, Q, L, w = sp.symbols('M Q L omega')
I = sp.I
Y = sp.Function('Y')(th)
E = sp.exp(-I*w*t)
F = {n: sp.Function(n)(r) for n in ['Htt', 'Htr', 'Hrr', 'K', 'ht', 'hr', 'xt', 'xr', 'X', 'Z']}
f = 1 - 2*M/r + Q**2/r**2
x = [t, r, th, ph]
g = sp.diag(-f, 1/f, r**2, r**2*sp.sin(th)**2); gi = g.inv()
Gam = [[[sum(gi[a, d]*(sp.diff(g[d, b], x[c]) + sp.diff(g[d, c], x[b]) - sp.diff(g[b, c], x[d])) for d in range(4))/2
         for c in range(4)] for b in range(4)] for a in range(4)]
Yp = sp.diff(Y, th)
Xph = sp.sin(th)*Yp
def Zb(h):
    tr = sum(gi[a, b]*h[a, b] for a in range(4) for b in range(4))
    hb = h - g*tr/2
    def D(c, a, b):
        return sp.diff(hb[a, b], x[c]) - sum(Gam[d][c][a]*hb[d, b] + Gam[d][c][b]*hb[a, d] for d in range(4))
    return [sum(gi[a, c]*D(c, a, b) for a in range(4) for c in range(4)) for b in range(4)]
def Lie(xi):
    Dx = sp.Matrix(4, 4, lambda a, b: sp.diff(xi[b], x[a]) - sum(Gam[c][a][b]*xi[c] for c in range(4)))
    return Dx + Dx.T
def leg(e):
    e = e.subs(sp.Derivative(Y, (th, 3)), sp.diff(-sp.cot(th)*Yp - L*Y, th))
    e = e.subs(sp.Derivative(Y, (th, 2)), -sp.cot(th)*Yp - L*Y)
    return sp.expand(e)
# even
hE = sp.zeros(4)
hE[0, 0] = F['Htt']*Y*E; hE[0, 1] = hE[1, 0] = F['Htr']*Y*E; hE[1, 1] = F['Hrr']*Y*E
hE[2, 2] = r**2*F['K']*Y*E; hE[3, 3] = r**2*sp.sin(th)**2*F['K']*Y*E
xiE = [F['xt']*Y*E, F['xr']*Y*E, F['X']*Yp*E, 0]
# odd (m = 0 form): h_ph components
hO = sp.zeros(4)
hO[0, 3] = hO[3, 0] = F['ht']*Xph*E; hO[1, 3] = hO[3, 1] = F['hr']*Xph*E
xiO = [0, 0, 0, F['Z']*Xph*E]
out = {}
for name, h, xi, proj in [('even', hE, xiE, [(0, Y), (1, Y), (2, Yp)]), ('odd', hO, xiO, [(3, Xph)])]:
    Zh = Zb(h); Zx = Zb(Lie(xi))
    for (b, ang) in proj:
        src = leg(sp.expand(Zh[b]/(E*ang))); op = leg(sp.expand(Zx[b]/(E*ang)))
        # collect coefficients of each unknown and its r-derivatives (no global simplification: too slow)
        names_xi = ['xt', 'xr', 'X'] if name == 'even' else ['Z']
        names_h = ['Htt', 'Htr', 'Hrr', 'K'] if name == 'even' else ['ht', 'hr']
        def coeffs(e, names):
            res = {}
            for n in names:
                for k in (2, 1, 0):
                    term = sp.Derivative(F[n], (r, k)) if k else F[n]
                    c = sp.simplify(sp.expand(e).coeff(term))
                    if c != 0:
                        res[(n, k)] = c
                        e = sp.expand(e - c*term)
            return res, sp.simplify(e)
        co, rem_o = coeffs(op, names_xi); cs, rem_s = coeffs(src, names_h)
        out[(name, b)] = (co, cs)
        print(f'{name} b={b}: operator remainder {rem_o}, source remainder {rem_s}', flush=True)
        for k_, v in co.items(): print(f'     xi  {k_}: {sp.factor(v)}', flush=True)
        for k_, v in cs.items(): print(f'     RW  {k_}: {sp.factor(v)}', flush=True)
import pickle; pickle.dump(out, open('gauge_eqs_circ.pkl', 'wb'))
