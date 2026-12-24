"""Gauge-invariance test of (F^r, h_uu) -> du^t at fixed Omega: add a smooth helical gauge vector eta (one even mode
l, m) to h and A, recompute the mode's F^r and h_uu change; du^t must not change."""
import sys; sys.path.insert(0, '.')
import numpy as np, sympy as sp
from circ_force import Fr_general, dut_from
from p16_circ_sources import orbit
r = sp.symbols('r', positive=True)
for (M, Q, r0, qm, l, m) in [(1.0, 0.6, 8.0, 0.5, 2, 2), (1.0, 0.9, 8.0, -0.5, 3, 1), (1.0, 0.3, 10.0, 1.0, 2, 0)]:
    ut, uph, Om, f0n = orbit(M, Q, r0, qm); w = m*Om
    Ms, Qs = sp.nsimplify(M), sp.nsimplify(Q)
    f = 1 - 2*Ms/r + Qs**2/r**2; fp = sp.diff(f, r)
    I = sp.I
    et = sp.exp(-r/7)*r**2/50; er = sp.cos(r/3)/r; X = sp.sin(r/5)*r/3        # arbitrary smooth profiles
    L = l*(l + 1)
    # (L_eta g)_ab at the equator, coefficient of Y (eta_a = (et Y, er Y, X d_A Y))
    H = sp.zeros(4)
    H[0, 0] = -2*I*w*et - f*fp*er
    H[0, 1] = H[1, 0] = -I*w*er + sp.diff(et, r) - fp/f*et
    H[1, 1] = 2*sp.diff(er, r) + fp/f*er
    H[0, 3] = H[3, 0] = I*m*(et - I*w*X)
    H[1, 3] = H[3, 1] = I*m*(sp.diff(X, r) + er - 2*X/r)
    H[3, 3] = 2*(-m*m*X + r*f*er)
    # (L_eta A)_a, A_t = -Q/r;  eta^r = f er, eta^t = -et/f, eta^ph = X/r^2 (equator)
    At = -Qs/r
    dA_t = f*er*sp.diff(At, r) + At*(-I*w)*(-et/f)
    dA_r = At*sp.diff(-et/f, r)
    dA_ph = At*(I*m)*(-et/f)
    frt = sp.diff(dA_t, r) - (-I*w)*dA_r
    frph = sp.diff(dA_ph, r) - (I*m)*dA_r
    ev = lambda e: complex(sp.N(e.subs(r, r0)))
    h = [[ev(H[a, b]) for b in range(4)] for a in range(4)]
    dh = [[ev(sp.diff(H[a, b], r)) for b in range(4)] for a in range(4)]
    dF = Fr_general(M, Q, r0, qm, 1.0, m, w, h, dh, ev(frt), ev(frph), ut, uph)
    dhuu = h[0][0]*ut*ut + 2*h[0][3]*ut*uph + h[3][3]*uph*uph
    # take the real part as for an m and -m pair (field = 2 Re), the test is linear anyway
    d1 = dut_from(M, Q, r0, qm, np.real(dF), np.real(dhuu))
    d2 = dut_from(M, Q, r0, qm, np.imag(dF), np.imag(dhuu))
    print(f'Q={Q} r0={r0} q/m={qm} (l,m)=({l},{m}): dF^r = {dF:.4e}, dh_uu = {dhuu:.4e} -> change of du^t: {d1[0]:.2e}, {d2[0]:.2e} '
          f'(scale {abs(dhuu)*ut:.1e}); change of dr: {d1[1]:.3e}')
