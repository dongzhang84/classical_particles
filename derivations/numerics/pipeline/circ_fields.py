"""Reconstruction of the RW-gauge fields of a source-free (e.g. radiative) mode from the master functions,
and the local dissipative force F_t of equation C (Sec. 4.8.3, energy balance).
Even: a_t = f (a + Q h/(2r))', a_r = -(i w/f)(a + Q h/(2r)), K from BO (3.17), h_rr from the corrected (2.2),
h_tr from (3.15), h_tt = f^2 h_rr (all without sources; higher derivatives of the master functions eliminated
with the homogeneous master equations).  Odd: h_t = (r f/2) h' + (f/2) h, h_r = -(i w r/(2 f)) h, a_odd = a.
F_t^self (lower index) from eq. (eomC), on the equator, using only t- and phi-derivatives:
  T1 = q f_{t phi} u^phi,   T2 = -m P_t^d (nabla_c h_db - 1/2 nabla_d h_cb) u^c u^b,
  T3 = -q P_t^e f h_{er} Q u^t / r^2   (the last term of (eomC) vanishes because u^r = 0)."""
import numpy as np, sympy as sp
r_ = sp.symbols('r', positive=True)
h0, h1, a0, a1 = sp.symbols('h0 h1 a0 a1')

def even_fields(M, Q, l, w):
    M, Q = sp.nsimplify(M), sp.nsimplify(Q)
    lam = sp.Rational((l + 2)*(l - 1), 2); L = l*(l + 1)
    W = sp.symbols('W')                   # omega as a symbol (complex numeric substituted at lambdify)
    f = 1 - 2*M/r_ + Q**2/r_**2; fp = sp.diff(f, r_)
    from circ_modes import coefficients
    _, V = coefficients(M, Q, l, 'even')
    h2 = (-(W**2 + V[0, 0])*h0 - V[0, 1]*a0 - f*fp*h1)/f**2
    a2 = (-V[1, 0]*h0 - (W**2 + V[1, 1])*a0 - f*fp*a1)/f**2
    D = lambda e: sp.diff(e, r_) + h1*sp.diff(e, h0) + h2*sp.diff(e, h1) + a1*sp.diff(e, a0) + a2*sp.diff(e, a1)
    I = sp.I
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
    args = (r_, W, h0, h1, a0, a1)
    return {k: sp.lambdify(args, v, 'numpy') for k, v in dict(Htt=Htt, Htr=Htr, K=K, at=at, ar=ar).items()}

def odd_fields(M, Q, l, w):
    M, Q = sp.nsimplify(M), sp.nsimplify(Q)
    W = sp.symbols('W')
    f = 1 - 2*M/r_ + Q**2/r_**2
    ht = r_*f/2*h1 + f/2*h0
    hr = -sp.I*W*r_/(2*f)*h0
    args = (r_, W, h0, h1, a0, a1)
    return {k: sp.lambdify(args, v, 'numpy') for k, v in dict(ht=ht, hr=hr, ao=a0).items()}

def Ft_mode(M, Q, r0, qm, mass, l, m, w, y, Y, Yth, parity, fields, ut, uph):
    """F_t^self contribution of one complex mode (field amplitude at the particle, phase factor 1)."""
    q = qm*mass
    f0 = 1 - 2*M/r0 + Q*Q/r0**2; fp0 = 2*M/r0**2 - 2*Q*Q/r0**3
    vals = {k: complex(fn(r0, w, *y)) for k, fn in fields.items()}
    h = np.zeros((4, 4), dtype=complex)            # components (t, r, th, ph) at the particle
    a = np.zeros(4, dtype=complex)
    if parity == 'even':
        h[0, 0] = vals['Htt']*Y; h[0, 1] = h[1, 0] = vals['Htr']*Y
        h[2, 2] = r0**2*vals['K']*Y; h[3, 3] = r0**2*vals['K']*Y
        a[0] = vals['at']*Y; a[1] = vals['ar']*Y
    else:
        h[0, 3] = h[3, 0] = vals['ht']*Yth; h[1, 3] = h[3, 1] = vals['hr']*Yth
        a[3] = vals['ao']*Yth
    dt = -1j*w; dph = 1j*m                          # derivative factors acting on the mode
    d = {0: dt, 3: dph}
    u = {0: ut, 3: uph}
    ulow = {0: -f0*ut, 3: r0**2*uph}
    # Christoffel symbols needed (equator): Gamma^r_tt, Gamma^r_phph
    Gam = {(1, 0, 0): 0.5*f0*fp0, (1, 3, 3): -r0*f0}
    def G(e, c, dd):
        return Gam.get((e, c, dd), Gam.get((e, dd, c), 0.0))
    def nab_h(c, dd, b):           # nabla_c h_{dd b}, c, dd, b in {0, 3}
        out = d[c]*h[dd, b]
        for e in range(4):
            out -= G(e, c, dd)*h[e, b] + G(e, c, b)*h[dd, e]
        return out
    # T1
    f_tph = dt*a[3] - dph*a[0]
    T1 = q*f_tph*uph
    # T2
    T2 = 0
    for dd in (0, 3):
        P = (1.0 if dd == 0 else 0.0) + ulow[0]*u[dd]
        if P == 0: continue
        s = 0
        for c in (0, 3):
            for b in (0, 3):
                s += (nab_h(c, dd, b) - 0.5*nab_h(dd, c, b))*u[c]*u[b]
        T2 += -mass*P*s
    # T3
    T3 = 0
    for e in (0, 3):
        P = (1.0 if e == 0 else 0.0) + ulow[0]*u[e]
        T3 += -q*P*f0*h[e, 1]*Q*ut/r0**2
    return T1 + T2 + T3
