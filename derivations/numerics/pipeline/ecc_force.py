"""Field components (RW gauge, from the master functions) and the full self-force F_a (a = t, r, phi) of eq. eomC for a
particle with u^r != 0, at an arbitrary radius r (one angular factor stripped: Y for even, D = sin(th) d_th Y for odd).
Generalizes circ_force.field_derivs / Fr_general."""
import numpy as np, sympy as sp, functools
from circ_modes import coefficients
r_ = sp.symbols('r', positive=True)
h0, h1, a0, a1 = sp.symbols('h0 h1 a0 a1')

@functools.lru_cache(maxsize=None)
def comps_funcs(M, Q, l, parity, model='C'):
    M, Q = sp.nsimplify(M), sp.nsimplify(Q)
    W = sp.symbols('W')
    f = 1 - 2*M/r_ + Q**2/r_**2; fp = sp.diff(f, r_)
    _, V = coefficients(M, Q, l, parity, model)
    h2 = (-(W**2 + V[0, 0])*h0 - V[0, 1]*a0 - f*fp*h1)/f**2
    a2 = (-V[1, 0]*h0 - (W**2 + V[1, 1])*a0 - f*fp*a1)/f**2
    D = lambda e: sp.diff(e, r_) + h1*sp.diff(e, h0) + h2*sp.diff(e, h1) + a1*sp.diff(e, a0) + a2*sp.diff(e, a1)
    I = sp.I; L = l*(l + 1)
    z = 0*r_
    if parity == 'even':
        if model == 'B':
            at = f*a1; ar = -I*W/f*a0
            out = dict(Htt=z, Htr=z, Hrr=z, K=z, at=at, ar=ar)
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
            out = dict(Htt=Htt, Htr=Htr, Hrr=Hrr, K=K, at=at, ar=ar)
        for k in list(out):
            out['d' + k] = D(out[k])
    else:
        if model == 'B':
            out = dict(ht=z, hr=z, ao=a0)
        else:
            out = dict(ht=r_*f/2*h1 + f/2*h0, hr=-I*W*r_/(2*f)*h0, ao=a0)
        for k in list(out):
            out['d' + k] = D(out[k])
    args = (r_, W, h0, h1, a0, a1)
    return {k: sp.lambdify(args, v, 'numpy') for k, v in out.items()}

def comps(M, Q, l, parity, model, r, w, y):
    fn = comps_funcs(float(M), float(Q), l, parity, model)
    return {k: complex(g(r, w, *y)) for k, g in fn.items()}

def tensors(c, parity, r):
    """h_ab, d_r h_ab and EM f_ab (indices t, r, th, ph) from components c."""
    h = np.zeros((4, 4), dtype=complex); dh = np.zeros((4, 4), dtype=complex)
    return h, dh

def force(M, Q, r, qm, m, w, c, parity, ut, ur, uph, mass=1.0):
    """lower-index self-force (F_t, F_r, F_phi) and upper F^r, from mode components c at radius r.
    d_t -> -i w, d_phi -> i m."""
    h = np.zeros((4, 4), dtype=complex); dh = np.zeros((4, 4), dtype=complex); fe = np.zeros((4, 4), dtype=complex)
    if parity == 'even':
        h[0, 0], h[0, 1], h[1, 1], h[3, 3] = c['Htt'], c['Htr'], c['Hrr'], r*r*c['K']
        dh[0, 0], dh[0, 1], dh[1, 1], dh[3, 3] = c['dHtt'], c['dHtr'], c['dHrr'], 2*r*c['K'] + r*r*c['dK']
        h[1, 0], dh[1, 0] = h[0, 1], dh[0, 1]
        h[2, 2], dh[2, 2] = h[3, 3], dh[3, 3]
        frt = c['dat'] + 1j*w*c['ar']
        fe[1, 0] = frt; fe[0, 1] = -frt
        fe[0, 3] = -1j*m*c['at']; fe[3, 0] = -fe[0, 3]
        fe[1, 3] = -1j*m*c['ar']; fe[3, 1] = -fe[1, 3]
    else:
        h[0, 3] = h[3, 0] = c['ht']; dh[0, 3] = dh[3, 0] = c['dht']
        h[1, 3] = h[3, 1] = c['hr']; dh[1, 3] = dh[3, 1] = c['dhr']
        fe[0, 3] = -1j*w*c['ao']; fe[3, 0] = -fe[0, 3]
        fe[1, 3] = c['dao']; fe[3, 1] = -fe[1, 3]
    return force_arrays(M, Q, r, qm, m, h, dh, -1j*w*h, fe, ut, ur, uph, mass)

def force_arrays(M, Q, r, qm, m, h, dh, dth, fe, ut, ur, uph, mass=1.0):
    """same force from explicit arrays: h_ab, d_r h_ab, d_t h_ab, EM f_ab; d_phi -> i m."""
    q = qm*mass
    f = 1 - 2*M/r + Q*Q/r**2; fp = 2*M/r**2 - 2*Q*Q/r**3
    g = np.diag([-f, 1/f, r*r, r*r]); gi = np.diag([-1/f, f, 1/(r*r), 1/(r*r)])
    G = np.zeros((4, 4, 4))
    G[0, 0, 1] = G[0, 1, 0] = fp/(2*f)
    G[1, 0, 0] = 0.5*f*fp; G[1, 1, 1] = -fp/(2*f); G[1, 2, 2] = -r*f; G[1, 3, 3] = -r*f
    G[2, 1, 2] = G[2, 2, 1] = 1/r; G[3, 1, 3] = G[3, 3, 1] = 1/r
    u = np.array([ut, ur, 0.0, uph]); ul = g @ u
    def nab(cc, a, b):
        d = dh[a, b] if cc == 1 else (dth[a, b] if cc == 0 else (1j*m*h[a, b] if cc == 3 else 0.0))
        for e in range(4):
            d -= G[e, cc, a]*h[e, b] + G[e, cc, b]*h[a, e]
        return d
    idx = (0, 1, 3)
    # T1^a = -mass P^{ad} (nab_c h_db - 1/2 nab_d h_cb) u^c u^b
    Vd = np.zeros(4, dtype=complex)
    for d in idx:
        s = 0
        for cc in idx:
            for b in idx:
                s += (nab(cc, d, b) - 0.5*nab(d, cc, b))*u[cc]*u[b]
        Vd[d] = s
    P_up = gi + np.outer(u, u)
    T1 = -mass*(P_up @ Vd)
    # background F_ab: F_rt = Q/r^2
    Fb = np.zeros((4, 4)); Fb[1, 0] = Q/r**2; Fb[0, 1] = -Q/r**2
    T2 = q*(gi @ (fe @ u))
    hup = gi @ h @ gi
    Pmix = np.eye(4) + np.outer(u, ul)          # P^a_e
    T3 = -q*(Pmix @ (h @ (gi @ (Fb @ u))))      # -q P^a_e h^{e}_{d'}... : h^{ed} F_db u^b = gi h gi Fb u -> careful below
    T3 = -q*(Pmix @ (hup @ (Fb @ u)))
    huu = u @ h @ u
    T4 = -0.5*q*huu*(gi @ (Fb @ u))
    Fup = T1 + T2 + T3 + T4
    Flow = g @ Fup
    return dict(Ft=Flow[0], Fr_low=Flow[1], Fph=Flow[3], Fr=Fup[1])
