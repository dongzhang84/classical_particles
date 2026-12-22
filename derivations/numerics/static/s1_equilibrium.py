"""Step 1a-3: first-order static equilibrium in invariant form, from the BGR field plus l = 0 modes.

Facts used (checked in s1_bgr_check.py, s1_globals.py):
 * the BGR W and P have the form (smooth)/D, whose regular value (l=0, r^0) and regular
   gradient (l=1, r^1) at the particle vanish by parity; so the regular fields at the particle
   are those of the homogeneous l = 0 modes added to BGR;
 * BGR's integration constants leave the hole's flux mass unchanged and change its charge by
   dQ_BH = -m G2/(Q b sqrt f(b)) = -q G2/(M b - Q^2) (Bonnor).
Convention (user, 2026-12-21): fix the big hole's own flux mass M and Gauss charge Q.
Then add alpha_Q = q G2/(M b - Q^2) of the RN dQ mode; the regular fields near the particle are
exactly RN(M, Q + alpha_Q) to first order, so the particle balances by Bonnor in RN(M, Q+alpha_Q):
    q/m = Bon(M, Q + alpha_Q; N_R),   N_R = sqrt(f_{M,Q+alpha_Q}(b)),
    Bon(M, Q; N) = (M R - Q^2)/(Q R N) with N^2 = 1 - 2M/R + Q^2/R^2 (outer root).
Outputs:
 (i)  relative correction at fixed own (M, Q) and invariant redshift N_R:
      C_own = (q/m)/Bon(M, Q; N_R) - 1  (first order, per unit q);
 (ii) the same in the first paper's convention, totals M_tot = M + m N_b + q Q/b,
      Q_tot = Q + q:  C_tot = (q/m)/Bon(M_tot, Q_tot; N_R) - 1, compared with the first paper's
      closed form B1 = e m2 R^2 (e2^2 - m2^2)(R - m2) / (e2 (e2^2 - m2 R)^3) with e -> q,
      m2 -> M, e2 -> Q, R -> b (an analytic continuation to e2 < m2, to be checked).
"""
import sympy as sp
M, Q, b, q, N, R = sp.symbols('M Q b q N R', positive=True)

def Bon_N(Mv, Qv, Nv):
    # outer root R of N^2 = 1 - 2M/R + Q^2/R^2  ->  (1-N^2) R^2 - 2 M R + Q^2 = 0
    Rv = (Mv + sp.sqrt(Mv**2 - (1 - Nv**2)*Qv**2))/(1 - Nv**2)
    return (Mv*Rv - Qv**2)/(Qv*Rv*Nv)

f = lambda Mv, Qv, r: 1 - 2*Mv/r + Qv**2/r**2
G2 = M**2 - Q**2
fb = f(M, Q, b)
m = q*Q*b*sp.sqrt(fb)/(M*b - Q**2)                  # Bonnor (zeroth order), m in terms of q
alphaQ = q*G2/(M*b - Q**2)
eps = sp.symbols('epsilon')
NR = sp.sqrt(f(M, Q + eps*alphaQ, b))
lhs = 1/(Q*b*sp.sqrt(fb)/(M*b - Q**2))              # q/m at zeroth order (exact: Bon in RN(M,Q+aQ))
lhs_full = Bon_N(M, Q + eps*alphaQ, NR)             # = q/m including the first-order shift
C_own = sp.diff(lhs_full/Bon_N(M, Q, NR), eps).subs(eps, 0)
Mtot = M + eps*(m*sp.sqrt(fb) + q*Q/b)
Qtot = Q + eps*q
C_tot = sp.diff(lhs_full/Bon_N(Mtot, Qtot, NR), eps).subs(eps, 0)
B1 = q*M*b**2*(Q**2 - M**2)*(b - M)/(Q*(Q**2 - M*b)**3)
pts = [(1, sp.Rational(3, 5), 7), (1, sp.Rational(3, 10), 4), (1, sp.Rational(9, 10), 12),
       (2, sp.Rational(1, 2), 5), (1, sp.Rational(99, 100), 3)]
print(' M     Q      b      C_own/q            C_tot/q            B1/q (first paper, continued)')
for (Mv, Qv, bv) in pts:
    sub = {M: Mv, Q: Qv, b: bv, q: 1}
    co, ct, b1 = [sp.N(x.subs(sub), 15) for x in (C_own, C_tot, B1)]
    print(f' {Mv}  {str(Qv):>6} {bv:>4}   {co:>18}  {ct:>18}  {b1:>18}')
print('closed forms:')
print('  C_own =', sp.factor(sp.simplify(C_own)))
print('  C_tot =', sp.factor(sp.simplify(C_tot)))
print('  C_tot - B1 =', sp.simplify(C_tot - B1))
