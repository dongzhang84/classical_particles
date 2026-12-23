"""Circular orbits of a charged particle in RN: closed form of u^t from the radial Lorentz-force
equation, checked against the effective potential V(r) = qQ/r + m sqrt(f (1 + L^2/(m^2 r^2))).
  x^2 (r^2 - 3 M r + 2 Q^2) + (q/m) Q r x - r^2 = 0,   x = u^t."""
import sympy as sp
r, M, Q, k, L = sp.symbols('r M Q k L', real=True)      # k = q/m, m = 1
f = 1 - 2*M/r + Q**2/r**2
D = r**2 - 3*M*r + 2*Q**2
x = (-k*Q*r + sp.sqrt(k**2*Q**2*r**2 + 4*r**2*D))/(2*D)
uphi = sp.sqrt(f*x**2 - 1)/r
Lc = r**2*uphi
V = k*Q/r + sp.sqrt(f*(1 + L**2/r**2))
for (Mv, Qv, kv, rv) in [(1, 0.6, 1.5, 7), (1, 0.6, -1.5, 7), (1, 0.9, 0.8, 9), (1, 0, 0, 8)]:
    sub = {M: Mv, Q: Qv, k: kv, r: rv}
    Lv = sp.N(Lc.subs(sub), 20)
    dV = sp.N(sp.diff(V, r).subs(sub).subs(L, Lv), 20)
    E1 = sp.N((f*x + k*Q/r).subs(sub), 20); E2 = sp.N(V.subs(sub).subs(L, Lv), 20)
    Om = sp.N((uphi/x).subs(sub), 15)
    print(f'M={Mv} Q={Qv} q/m={kv} r0={rv}: V\'(r0) = {sp.N(dV, 3)}, E from u^t = {E1}, V(r0) = {E2}, Omega = {Om}')
