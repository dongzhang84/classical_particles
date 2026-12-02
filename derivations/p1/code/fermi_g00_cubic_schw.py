"""Independent check of T_ijk = (1/3) nabla_(k R_0i0j) + (4/3) a_(k R_0i0j) with a static observer in Schwarzschild.
Static spacetime: Fermi time = Killing time, t = const slice totally geodesic, so along the radial spatial geodesic
g00(s) = -f(r(s))/f(r0), dr/ds = sqrt(f).  Compare with -1 - 2 a s - (a^2 + R_0r0r) s^2 - T_rrr s^3 (+ O(s^4))."""
import sympy as sp
t, r, th, ph, m, r0, s = sp.symbols('t r theta phi m r0 s', positive=True)
f = 1 - 2*m/r
co = [t, r, th, ph]
g = sp.diag(-f, 1/f, r**2, r**2*sp.sin(th)**2); gi = g.inv()
Gam = [[[sp.simplify(sum(gi[a_, d] * (sp.diff(g[d, b], co[c]) + sp.diff(g[d, c], co[b]) - sp.diff(g[b, c], co[d])) for d in range(4)) / 2)
         for c in range(4)] for b in range(4)] for a_ in range(4)]
def Rup(a_, b, c, d):   # same convention as fermiT.py: R^a_{bcd} = d_c Gam^a_{db} - d_d Gam^a_{cb} + ...
    return sp.simplify(sp.diff(Gam[a_][d][b], co[c]) - sp.diff(Gam[a_][c][b], co[d])
                       + sum(Gam[a_][c][l] * Gam[l][d][b] - Gam[a_][d][l] * Gam[l][c][b] for l in range(4)))
Rd = {}
def R(p, b, c, d):
    k = (p, b, c, d)
    if k not in Rd: Rd[k] = sp.simplify(sum(g[p, a_] * Rup(a_, b, c, d) for a_ in range(4)))
    return Rd[k]
# nabla_r R_{t r t r} (coordinate components)
idx = (0, 1, 0, 1)
nab = sp.diff(R(*idx), r)
for slot in range(4):
    for l in range(4):
        G = Gam[l][1][idx[slot]]
        if G != 0:
            new = list(idx); new[slot] = l; nab -= G * R(*new)
nab = sp.simplify(nab)
# frame: e0 = d_t / sqrt(f), er = sqrt(f) d_r  -> factor (1/sqrt f)^2 (sqrt f)^3
E_rr = sp.simplify(R(*idx) * (1/f) * f)
DE = sp.simplify(nab * (1/f) * f**sp.Rational(3, 2))
a = sp.simplify(sp.diff(f, r) / (2 * sp.sqrt(f)))          # proper acceleration of the static observer, radial
T_pred = sp.Rational(1, 3) * DE + sp.Rational(4, 3) * a * E_rr
# exact: r(s) series from dr/ds = sqrt(f)
c1, c2, c3 = sp.symbols('c1 c2 c3')
rs = r0 + c1*s + c2*s**2 + c3*s**3
eq = sp.series(sp.diff(rs, s) - sp.sqrt(f.subs(r, rs)), s, 0, 3).removeO()
sol = sp.solve([eq.coeff(s, k) for k in range(3)], [c1, c2, c3], dict=True)
sol = [S for S in sol if sp.simplify(S[c1].subs({m: 1, r0: 5})) > 0][0]
g00 = sp.series(-f.subs(r, rs.subs(sol)) / f.subs(r, r0), s, 0, 4).removeO()
pred = -1 - 2*a*s - (a**2 + E_rr)*s**2 - T_pred*s**3
for k in range(4):
    print('s^%d:' % k, sp.simplify((g00.coeff(s, k) - pred.coeff(s, k)).subs(r, r0)))
print('with 4/3 -> 0 instead:', sp.simplify((g00.coeff(s, 3) - (-(sp.Rational(1,3)*DE)).subs(r, r0))))

# ---- general direction in the equatorial plane (theta = pi/2), angle alpha from radial ----
al = sp.Symbol('alpha')
eq_sub = {th: sp.pi/2}
N = [0, sp.sqrt(f)*sp.cos(al), 0, sp.sin(al)/r]          # unit spatial vector, coordinate components (phi-hat direction)
e0 = [1/sp.sqrt(f), 0, 0, 0]
def contractR(vecs):
    return sum(R(p, b, c, d) * vecs[0][p] * vecs[1][b] * vecs[2][c] * vecs[3][d]
               for p in range(4) for b in range(4) for c in range(4) for d in range(4)
               if vecs[0][p] != 0 and vecs[1][b] != 0 and vecs[2][c] != 0 and vecs[3][d] != 0)
def nablaR_comp(k, p, b, c, d):
    idx = (p, b, c, d); e = sp.diff(R(*idx), co[k])
    for slot in range(4):
        for l in range(4):
            G = Gam[l][k][idx[slot]]
            if G != 0:
                new = list(idx); new[slot] = l; e -= G * R(*new)
    return e
nabN = sum(nablaR_comp(k, p, b, c, d) * N[k] * e0[p] * N[b] * e0[c] * N[d]
           for k in range(4) for p in range(4) for b in range(4) for c in range(4) for d in range(4)
           if N[k] != 0 and e0[p] != 0 and N[b] != 0 and e0[c] != 0 and N[d] != 0)
EN = contractR([e0, N, e0, N])
aN = a * sp.cos(al)
Tn = sp.Rational(1, 3) * nabN + sp.Rational(4, 3) * aN * EN
# spatial geodesic r(s), phi(s) by series
cr = sp.symbols('cr1:4'); cp = sp.symbols('cp1:4')
rr = r0 + sum(cr[k]*s**(k+1) for k in range(3)); pp = sum(cp[k]*s**(k+1) for k in range(3))
g3 = {(1, 1): 1/f, (3, 3): r**2}
# geodesic equations of the 2D metric dr^2/f + r^2 dphi^2
L2 = (sp.diff(rr, s)**2 / f.subs(r, rr) + rr**2 * sp.diff(pp, s)**2)
geo_r = sp.diff(sp.diff(rr, s) / f.subs(r, rr), s) - (sp.diff(1/f, r).subs(r, rr) * sp.diff(rr, s)**2 / 2 + rr * sp.diff(pp, s)**2)
geo_p = sp.diff(rr**2 * sp.diff(pp, s), s)
init = {cr[0]: sp.sqrt(f.subs(r, r0))*sp.cos(al), cp[0]: sp.sin(al)/r0}
eqs = []
for e in (geo_r, geo_p):
    ser = sp.series(e.subs(init), s, 0, 2).removeO()
    eqs += [ser.coeff(s, 0), ser.coeff(s, 1)]
sol2 = sp.solve(eqs, [cr[1], cr[2], cp[1], cp[2]], dict=True)[0]
rsol = rr.subs(init).subs(sol2)
g00n = sp.series(-f.subs(r, rsol) / f.subs(r, r0), s, 0, 4).removeO()
predn = -(1 + aN*s)**2 - EN*s**2 - Tn*s**3
for k in range(4):
    print('direction alpha, s^%d:' % k, sp.simplify(sp.expand((g00n.coeff(s, k) - sp.expand(predn).coeff(s, k)).subs(eq_sub).subs(r, r0))))
