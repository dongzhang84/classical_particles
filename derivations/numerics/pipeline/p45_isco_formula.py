"""ISCO shift from the O(e) conservative self-force, charged particle in RN (equations B and C).
Orbit r_p = r0 (1 - e cos w_r tau), self-acceleration (per unit m, O(eps)):
  F^r = F0 + e F1 cos w_r tau,  F_phi = e w_r Fph1 sin w_r tau,  F_t = e w_r Ft1 sin w_r tau  (conservative parts).
E = f u^t + (q/m) Q/r and L = r^2 u^phi obey dE/dtau = -F_t, dL/dtau = F_phi, so along the orbit
  E(r) = E0 - Ft1 (r - r0)/r0,  L(r) = L0 + Fph1 (r - r0)/r0,  F^r(r) = F0 - F1 (r - r0)/r0.
Orthogonality u.F = 0 at O(e):  ut0 Ft1 + r0 F0/f0 + uph0 Fph1 = 0.
Radial equation  r'' = Feff(r, E, L) + F^r,  Feff = -Gamma^r_tt ut^2 - Gamma^r_phph uph^2 + (q/m) f Q ut / r^2,
ut = (E - (q/m) Q/r)/f, uph = L/r^2 (the -Gamma^r_rr r'^2 term is O(e^2)).
  w_r^2 = -d/dr [Feff(r, E(r), L(r)) + F^r(r)] at r0, with (E0, L0) from the circular conditions
  Feff(r0, E0, L0) + F0 = 0 and the normalization (background metric) ut^2 f - r^2 uph^2 = 1.
Output: w_r^2 = w_r0^2 + alpha F0 + beta F1 + gamma Fph1, and Omega = Omega0 (1 + kappa F0).
Q -> 0 check: Barack-Sago 2009, alpha = -3 (r0 - 4M)/(r0 (r0 - 3M)), beta = 1/r0, gamma = -2 sqrt(M (r0 - 3M))/r0^4,
Omega = Omega0 [1 - r0 (r0 - 3M) F0/(2 M f0)]."""
import sympy as sp

M, Q, qm, r0, r = sp.symbols('M Q qm r0 r', real=True)
E, L, F0, F1, Fph1, Ft1, eps = sp.symbols('E L F0 F1 Fph1 Ft1 epsilon', real=True)
f = 1 - 2*M/r + Q**2/r**2
fp = sp.diff(f, r)

def Feff(rr, EE, LL):
    ff = f.subs(r, rr); ffp = fp.subs(r, rr)
    ut = (EE - qm*Q/rr)/ff; uph = LL/rr**2
    # Gamma^r_tt = f f'/2, Gamma^r_phph = -r f (equator)
    return -ff*ffp/2*ut**2 + rr*ff*uph**2 + qm*ff*Q*ut/rr**2

def norm(rr, EE, LL):
    ff = f.subs(r, rr)
    ut = (EE - qm*Q/rr)/ff; uph = LL/rr**2
    return ff*ut**2 - rr**2*uph**2 - 1

def circular_EL(r0v, Mv, Qv, qmv, F0v):
    """numerical E0, L0 at O(F0) (first-order expansion around the test orbit)."""
    pass

def formula():
    # test orbit: ut, uph from the closed form; perturb E, L linearly in eps*F0
    ut_s, uph_s = sp.symbols('ut uph', positive=True)
    f0 = f.subs(r, r0)
    E0t = f0*ut_s + qm*Q/r0; L0t = r0**2*uph_s
    dE, dL = sp.symbols('dE dL')
    eqs = [sp.diff(Feff(r0, E, L), E)*dE + sp.diff(Feff(r0, E, L), L)*dL + F0,
           sp.diff(norm(r0, E, L), E)*dE + sp.diff(norm(r0, E, L), L)*dL]
    sol = sp.solve([e.subs({E: E0t, L: L0t}) for e in eqs], [dE, dL], dict=True)[0]
    # w_r^2
    Er = E + (-Ft1)*(r - r0)/r0; Lr = L + Fph1*(r - r0)/r0
    W = -sp.diff(Feff(r, Er, Lr) + F0 - F1*(r - r0)/r0, r).subs(r, r0)
    W0 = W.subs({Ft1: 0, Fph1: 0, F0: 0, F1: 0})
    # O(F) part: expand W at E = E0t + eps dE, L = L0t + eps dL, keep O(eps); SF coefficients are O(eps) already
    Wfull = W.subs({E: E0t + eps*sol[dE], L: L0t + eps*sol[dL], F0: eps*F0, F1: eps*F1, Fph1: eps*Fph1, Ft1: eps*Ft1}, simultaneous=True)
    W1 = sp.diff(Wfull, eps).subs(eps, 0)
    # orthogonality: Ft1 = -(r0 F0/f0 + uph Fph1)/ut
    W1 = W1.subs(Ft1, -(r0*F0/f0 + uph_s*Fph1)/ut_s)
    Om = (L/r0**2)/((E - qm*Q/r0)/f0)
    Om1 = sp.diff(Om.subs({E: E0t + eps*sol[dE], L: L0t + eps*sol[dL]}), eps).subs(eps, 0)
    W0 = W0.subs({E: E0t, L: L0t})
    return ut_s, uph_s, sp.simplify(W0), W1, Om1

if __name__ == '__main__':
    ut_s, uph_s, W0, W1, Om1 = formula()
    a = sp.diff(W1, F0); b = sp.diff(W1, F1); g = sp.diff(W1, Fph1)
    # Schwarzschild geodesic check
    sub = {Q: 0, qm: 0, ut_s: 1/sp.sqrt(1 - 3*M/r0), uph_s: sp.sqrt(M/r0**3)/sp.sqrt(1 - 3*M/r0)}
    print('w_r0^2 (Schw):', sp.factor(sp.simplify(W0.subs(sub))), '   BS:', sp.factor(M*(r0 - 6*M)/(r0**3*(r0 - 3*M))))
    for name, mine, bs in (('alpha', a, -3*(r0 - 4*M)/(r0*(r0 - 3*M))), ('beta', b, 1/r0),
                           ('gamma', g, -2*sp.sqrt(M*(r0 - 3*M))/r0**4)):
        d = sp.simplify(sp.simplify(mine.subs(sub)) - bs)
        print(f'{name}: mine - BS =', d, '  (numeric at r0=7,M=1:', sp.N((mine.subs(sub) - bs).subs({M: 1, r0: 7})), ')')
    Om0 = sp.sqrt(M/r0**3)
    print('Omega shift / Omega0 / F0 (Schw):', sp.simplify(Om1.subs(sub)/Om0/F0), '  BS:', sp.simplify(-r0*(r0 - 3*M)/(2*M*(1 - 2*M/r0))))

_num = None
def coeffs(Mv, Qv, qmv, r0v):
    """numerical w_r0^2, alpha, beta, gamma, kappa (Omega = Omega0 (1 + kappa F0)) at r0 for the test orbit."""
    global _num
    if _num is None:
        ut_s, uph_s, W0, W1, Om1 = formula()
        args = (M, Q, qm, r0, ut_s, uph_s)
        _num = [sp.lambdify(args, e, 'numpy') for e in
                (W0, sp.diff(W1, F0), sp.diff(W1, F1), sp.diff(W1, Fph1), Om1/F0)]
    import numpy as np
    from ecc_core import ecc_orbit
    o = ecc_orbit(Mv, Qv, r0v, qmv)
    vals = [float(fn(Mv, Qv, qmv, r0v, o['ut'], o['uph'])) for fn in _num]
    vals[4] /= o['Om']
    return dict(wr2=vals[0], alpha=vals[1], beta=vals[2], gamma=vals[3], kappa=vals[4], Om=o['Om'], wr=o['wr'])
