"""Radial self-force of equation C per mode, from the RW-gauge fields on one side of the orbit (Sec. 4.5).
F^r = -m g^rr (nabla_c h_rb - 1/2 nabla_r h_cb) u^c u^b + q g^rr (f_rt u^t + f_rph u^ph)
      - q f^2 h_rr (Q/r^2) u^t - 1/2 q h_uu f Q u^t / r^2          (eq. eomC with u^r = 0, P^r_e = delta^r_e)
Each mode is proportional to Y_lm (even) or D_lm = sin(th) d_th Y_lm (odd); the returned value is that coefficient.
Even (RW): h_tt = Htt Y, h_tr = Htr Y, h_rr = Hrr Y, h_phph = r^2 K Y, EM a_t, a_r (f_rt = a_t' + i w a_r, f_rph = -i m a_r);
odd: h_tph = ht D, h_rph = hr D, EM f_rph = ao' D.  Equatorial Christoffels only (Gamma^theta_{.} terms vanish)."""
import numpy as np, sympy as sp
r_ = sp.symbols('r', positive=True)
h0, h1, a0, a1 = sp.symbols('h0 h1 a0 a1')

def field_derivs(M, Q, l, parity, model='C'):
    """lambdified one-sided field values and radial derivatives needed for F^r, in terms of (r, W, h0, h1, a0, a1)."""
    M, Q = sp.nsimplify(M), sp.nsimplify(Q)
    W = sp.symbols('W')
    f = 1 - 2*M/r_ + Q**2/r_**2; fp = sp.diff(f, r_)
    from circ_modes import coefficients
    _, V = coefficients(M, Q, l, parity, model)
    h2 = (-(W**2 + V[0, 0])*h0 - V[0, 1]*a0 - f*fp*h1)/f**2
    a2 = (-V[1, 0]*h0 - (W**2 + V[1, 1])*a0 - f*fp*a1)/f**2
    D = lambda e: sp.diff(e, r_) + h1*sp.diff(e, h0) + h2*sp.diff(e, h1) + a1*sp.diff(e, a0) + a2*sp.diff(e, a1)
    I = sp.I; L = l*(l + 1)
    out = {}
    if parity == 'even':
        if model == 'B':
            at = f*a1; ar = -I*W/f*a0
            out = dict(Htt=0*r_, dHtt=0*r_, Htr=0*r_, Hrr=0*r_, K=0*r_, dK=0*r_, dat=D(at), ar=ar)
        else:
            lam = sp.Rational((l + 2)*(l - 1), 2)
            P = r_*(3*M + lam*r_) - 2*Q**2
            at = f*D(a0 + Q/(2*r_)*h0)
            ar = -I*W/f*(a0 + Q/(2*r_)*h0)
            K = (2*f*(lam + 1)*r_**3*P*h1
                 - (lam + 1)*(-2*r_**2*(6*M**2 + 3*lam*M*r_ + lam*(lam + 1)*r_**2) + 2*Q**2*r_*(11*M + 2*(lam - 1)*r_) - 8*Q**4)*h0
                 - 4*r_**5*f*Q*D(at) - 4*I*W*r_**5*f*Q*ar) / (2*r_*(-2*Q**2*r_*(2*M + lam*r_) + (lam + 1)*r_**3*(3*M + lam*r_) + 2*Q**4))
            Hrr = (r_**2/(2*f)*D(D(K)) + (r_ - M)/f**2*D(K) + (r_**2*W**2/(2*f**3) - (l + 2)*(l - 1)/(2*f**2))*K
                   + 2*Q/f**2*D(at) + 4*Q/(r_*f**2)*at + 2*I*W*Q/f**2*ar)
            Htr = 2/sp.Integer(L)*(I*W*r_*f*Hrr - I*W*r_**2*D(K) - I*W*(2*Q**2 + r_*(r_ - 3*M))/(r_*f)*K)
            Htt = f**2*Hrr
            out = dict(Htt=Htt, dHtt=D(Htt), Htr=Htr, Hrr=Hrr, K=K, dK=D(K), dat=D(at), ar=ar)
    else:
        if model == 'B':
            out = dict(ht=0*r_, dht=0*r_, hr=0*r_, dao=a1)
        else:
            ht = r_*f/2*h1 + f/2*h0
            hr = -I*W*r_/(2*f)*h0
            out = dict(ht=ht, dht=D(ht), hr=hr, dao=a1)
    args = (r_, W, h0, h1, a0, a1)
    return {k: sp.lambdify(args, v, 'numpy') for k, v in out.items()}

def Fr_from_components(M, Q, r0, qm, mass, m, w, comp, parity, ut, uph):
    """comp: dict of one-sided values (Htt, dHtt, Htr, Hrr, K, dK, dat, ar) or (ht, dht, hr, dao)."""
    q = qm*mass
    f0 = 1 - 2*M/r0 + Q*Q/r0**2; fp0 = 2*M/r0**2 - 2*Q*Q/r0**3
    h = np.zeros((4, 4), dtype=complex); dh = np.zeros((4, 4), dtype=complex)
    if parity == 'even':
        h[0, 0] = comp['Htt']; dh[0, 0] = comp['dHtt']
        h[0, 1] = h[1, 0] = comp['Htr']; h[1, 1] = comp['Hrr']
        h[3, 3] = r0**2*comp['K']; dh[3, 3] = 2*r0*comp['K'] + r0**2*comp['dK']
        frt = comp['dat'] + 1j*w*comp['ar']; frph = -1j*m*comp['ar']
    else:
        h[0, 3] = h[3, 0] = comp['ht']; dh[0, 3] = dh[3, 0] = comp['dht']
        h[1, 3] = h[3, 1] = comp['hr']
        frt = 0.0; frph = comp['dao']
    dfac = {0: -1j*w, 3: 1j*m}
    u = {0: ut, 3: uph}
    G = {}
    G[(0, 0, 1)] = G[(0, 1, 0)] = fp0/(2*f0)
    G[(1, 0, 0)] = 0.5*f0*fp0; G[(1, 1, 1)] = -fp0/(2*f0); G[(1, 3, 3)] = -r0*f0; G[(1, 2, 2)] = -r0*f0
    G[(3, 1, 3)] = G[(3, 3, 1)] = 1/r0; G[(2, 1, 2)] = G[(2, 2, 1)] = 1/r0
    g = lambda e, a, b: G.get((e, a, b), 0.0)
    def nab(c, a, b):          # nabla_c h_ab for c in {0,1,3}
        d = dh[a, b] if c == 1 else dfac[c]*h[a, b]
        for e in range(4):
            d -= g(e, c, a)*h[e, b] + g(e, c, b)*h[a, e]
        return d
    T1 = 0
    for c in (0, 3):
        for b in (0, 3):
            T1 += (nab(c, 1, b) - 0.5*nab(1, c, b))*u[c]*u[b]
    T1 *= -mass*f0
    T2 = q*f0*(frt*ut + frph*uph)
    huu = h[0, 0]*ut*ut + 2*h[0, 3]*ut*uph + h[3, 3]*uph*uph
    T3 = -q*f0*f0*h[1, 1]*Q/r0**2*ut
    T4 = -0.5*q*huu*f0*Q*ut/r0**2
    return T1 + T2 + T3 + T4


def Fr_general(M, Q, r0, qm, mass, m, w, h, dh, frt, frph, ut, uph):
    """Same force as Fr_from_components, for arbitrary component arrays h[a][b], dh[a][b] = d_r h_ab (equator,
    one angular factor stripped) and field-strength components f_rt, f_rph."""
    q = qm*mass
    f0 = 1 - 2*M/r0 + Q*Q/r0**2; fp0 = 2*M/r0**2 - 2*Q*Q/r0**3
    dfac = {0: -1j*w, 3: 1j*m}
    u = {0: ut, 3: uph}
    G = {}
    G[(0, 0, 1)] = G[(0, 1, 0)] = fp0/(2*f0)
    G[(1, 0, 0)] = 0.5*f0*fp0; G[(1, 1, 1)] = -fp0/(2*f0); G[(1, 3, 3)] = -r0*f0; G[(1, 2, 2)] = -r0*f0
    G[(3, 1, 3)] = G[(3, 3, 1)] = 1/r0; G[(2, 1, 2)] = G[(2, 2, 1)] = 1/r0
    g = lambda e, a, b: G.get((e, a, b), 0.0)
    def nab(c, a, b):
        d = dh[a][b] if c == 1 else dfac[c]*h[a][b]
        for e in range(4):
            d -= g(e, c, a)*h[e][b] + g(e, c, b)*h[a][e]
        return d
    T1 = 0
    for c in (0, 3):
        for b in (0, 3):
            T1 += (nab(c, 1, b) - 0.5*nab(1, c, b))*u[c]*u[b]
    T1 *= -mass*f0
    T2 = q*f0*(frt*ut + frph*uph)
    huu = h[0][0]*ut*ut + 2*h[0][3]*ut*uph + h[3][3]*uph*uph
    T3 = -q*f0*f0*h[1][1]*Q/r0**2*ut
    T4 = -0.5*q*huu*f0*Q*ut/r0**2
    return T1 + T2 + T3 + T4

def dut_from(M, Q, r0, qm, Fr, huu, mass=1.0):
    """O(m) change of the redshift u^t = dt/dtau at fixed Omega (per unit m).  Equation C is written for a four-velocity
    normalized with the background metric (that is where its last term -1/2 q h_uu F^r_d u^d comes from), so:
    radial equation  G = ut (f'/2 - r Om^2) - (q/m) Q/r^2 = F^r/(m f ut),  background normalization ut^2 (f - r^2 Om^2) = 1
    give (dr, dut_bg); the physical proper time adds dut = dut_bg + 1/2 ut h_uu."""
    from p16_circ_sources import orbit
    ut, uph, Om, f0 = orbit(M, Q, r0, qm)
    fp = 2*M/r0**2 - 2*Q*Q/r0**3; fpp = -4*M/r0**3 + 6*Q*Q/r0**4
    Gr = ut*(0.5*fpp - Om*Om) + 2*qm*Q/r0**3; Gu = 0.5*fp - r0*Om*Om
    Nr = ut*ut*(fp - 2*r0*Om*Om); Nu = 2*ut*(f0 - r0*r0*Om*Om)
    dr, dut_bg = np.linalg.solve(np.array([[Gr, Gu], [Nr, Nu]]), np.array([Fr/(mass*f0*ut), 0.0]))
    return dut_bg + 0.5*ut*huu, dr
