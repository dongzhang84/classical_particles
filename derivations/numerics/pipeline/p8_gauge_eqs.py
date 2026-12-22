"""Route B, step 1: ODEs for the static even-parity gauge vector that takes a mode of the closed-form
field (H0 = H2 = K = W, conformally flat gauge) to Lorenz gauge.
xi_a = (0, xr(r) Y, X(r) d_th Y, 0).  Condition: Z_b[h + L_xi g] = 0, Z_b = g^{ac} nabla_c hbar_ab,
hbar = h - g tr(h)/2.  Projections: Z_r = Zr(r) Y, Z_th = Zth(r) d_th Y (Z_t = 0 for static fields).
Output: the coefficients of the two ODEs, saved to gauge_eqs.pkl."""
import sympy as sp, pickle
t, r, th, ph = sp.symbols('t r theta phi')
M, Q, L = sp.symbols('M Q L')
Y = sp.Function('Y')(th)
W, xr, X = [sp.Function(n)(r) for n in ['W', 'xr', 'X']]
f = 1 - 2*M/r + Q**2/r**2
x = [t, r, th, ph]
g = sp.diag(-f, 1/f, r**2, r**2*sp.sin(th)**2)
gi = g.inv()
Gam = [[[sum(gi[a, d]*(sp.diff(g[d, b], x[c]) + sp.diff(g[d, c], x[b]) - sp.diff(g[b, c], x[d])) for d in range(4))/2
         for c in range(4)] for b in range(4)] for a in range(4)]
def cov_vec(v):   # nabla_a v_b (lower)
    return sp.Matrix(4, 4, lambda a, b: sp.diff(v[b], x[a]) - sum(Gam[c][a][b]*v[c] for c in range(4)))
xi = [0, xr*Y, X*sp.diff(Y, th), 0]
Dxi = cov_vec(xi)
Lg = Dxi + Dxi.T
hW = sp.diag(f*W*Y, W*Y/f, r**2*W*Y, r**2*sp.sin(th)**2*W*Y)
def Z(h):
    tr = sum(gi[a, b]*h[a, b] for a in range(4) for b in range(4))
    hb = h - g*tr/2
    # nabla_c hb_ab
    def D(c, a, b):
        return sp.diff(hb[a, b], x[c]) - sum(Gam[d][c][a]*hb[d, b] + Gam[d][c][b]*hb[a, d] for d in range(4))
    return [sp.simplify(sum(gi[a, c]*D(c, a, b) for a in range(4) for c in range(4))) for b in range(4)]
Yp = sp.diff(Y, th)
def leg(e):
    e = e.subs(sp.Derivative(Y, (th, 3)), sp.diff(-sp.cot(th)*Yp - L*Y, th))
    e = e.subs(sp.Derivative(Y, (th, 2)), -sp.cot(th)*Yp - L*Y)
    return sp.simplify(e)
out = {}
for name, h in [('W', hW), ('xi', Lg)]:
    Zb = Z(h)
    Zr = leg(Zb[1]/Y); Zth = leg(Zb[2]/Yp)
    out[name] = (sp.simplify(Zr), sp.simplify(Zth))
    print(name, 'Z_r  =', out[name][0]); print(name, 'Z_th =', out[name][1])
    print('   Z_t =', sp.simplify(Zb[0]), ' Z_ph =', sp.simplify(Zb[3]))
pickle.dump(out, open('gauge_eqs.pkl', 'wb'))
