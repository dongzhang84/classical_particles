"""Sec. 6: l = 0 and l = 1 (odd, m = 0) modes on the O(e) eccentric orbit, quasi-static.
l = 0 (gauge K = h_tr = a_r = 0): the constraints (Einstein tt, rr, Gauss) contain no time derivatives, so at each t the
field is the static solution of p27 for a source at r_s = r_p(t) with 4-velocity u(t); outside it depends only on
E and q (constant), inside it is the pure-gauge h_tt = alpha(t) f, a_t = c(t) + alpha(t) Q/(2r).
l = 1 odd, m = 0 (gauge h_r = 0), pure gravity (Q = q = 0): h_t = A/r outside (A ~ L, constant), c(t) r^2 inside.
(The charged l = 1 odd mode has a radiating magnetic dipole and is not quasi-static: not handled here.)
Time derivatives at fixed r: d_t h = (dh/dp) dp/dt with p = (r_s, u^t, u^phi), dp/dt = -e varpi p_c sin(varpi t)."""
import numpy as np
from ecc_core import ecc_orbit
from ecc_force import force_arrays

Y00 = 1/np.sqrt(4*np.pi)

def l0_fields(M, Q, qm, p, r, side, model='C'):
    rs, ut, uph = p
    f = lambda x: 1 - 2*M/x + Q*Q/x**2; fp = lambda x: 2*M/x**2 - 2*Q*Q/x**3
    dens_m = 1.0/(ut*rs**2); dens_q = qm/(ut*rs**2)
    SQtt = 8*np.pi*dens_m*ut*ut*Y00; SJt = 4*np.pi*dens_q*ut*Y00
    h = np.zeros((4, 4)); dh = np.zeros((4, 4)); at = 0.0; dat = 0.0
    if model == 'B':
        dQ = SJt*rs**2
        if side == '+': at, dat = -dQ/r, dQ/r**2
        else: at, dat = -dQ/rs, 0.0
        return h, dh, at, dat
    Hrr_j = rs*SQtt/f(rs); alpha = f(rs)*Hrr_j
    dQ = rs**2*SJt + f(rs)*Q*Hrr_j/2 - alpha*Q/2
    dM = (alpha*f(rs) + 2*Q*dQ/rs**2)*rs/2
    if side == '+':
        Htt = 2*dM/r - 2*Q*dQ/r**2; dHtt = -2*dM/r**2 + 4*Q*dQ/r**3
        Hrr = Htt/f(r)**2; dHrr = dHtt/f(r)**2 - 2*Htt*fp(r)/f(r)**3
        at, dat = -dQ/r, dQ/r**2
    else:
        Htt, dHtt = alpha*f(r), alpha*fp(r); Hrr = dHrr = 0.0
        c = -dQ/rs - alpha*Q/(2*rs)
        at, dat = c + alpha*Q/(2*r), -alpha*Q/(2*r**2)
    h[0, 0], dh[0, 0], h[1, 1], dh[1, 1] = Htt, dHtt, Hrr, dHrr
    return h, dh, at, dat

def l1odd_fields(M, Q, qm, p, r, side, model='C'):
    rs, ut, uph = p
    assert Q == 0 and qm == 0, 'charged l = 1 odd mode is not quasi-static'
    h = np.zeros((4, 4)); dh = np.zeros((4, 4))
    if model == 'B':
        return h, dh, 0.0, 0.0
    Yth = -np.sqrt(3/(4*np.pi))
    SPt = 8*np.pi*uph*Yth            # 16 pi rs^2/L dens_m ut uph Yth with L = 2, dens_m = 1/(ut rs^2)
    c = -SPt/(3*rs); A = c*rs**3
    if side == '+': ht, dht = A/r, -A/r**2
    else: ht, dht = c*r*r, 2*c*r
    h[0, 3] = h[3, 0] = ht; dh[0, 3] = dh[3, 0] = dht
    return h, dh, 0.0, 0.0

def low_contrib(M, Q, r0, qm, which, model='C'):
    """{side: {key: (F0, Fc, Fs)}} for l = 0 (value incl. Y00) or l = 1 odd (coefficient of D_10)."""
    o = ecc_orbit(M, Q, r0, qm)
    p0 = np.array([r0, o['ut'], o['uph']]); pc = np.array([o['dr_c'], o['dut_c'], o['duph_c']])
    fields = l0_fields if which == 'l0' else l1odd_fields
    parity_odd = which == 'l1odd'
    def F(p, r, side, ur=0.0, dth=None):
        h, dh, at, dat = fields(M, Q, qm, p, r, side, model)
        fe = np.zeros((4, 4))
        if not parity_odd:
            fe[1, 0] = dat; fe[0, 1] = -dat
        res = force_arrays(M, Q, r, qm, 0, h.astype(complex), dh.astype(complex),
                           np.zeros((4, 4), dtype=complex) if dth is None else dth, fe.astype(complex), p[1], ur, p[2])
        return {'Fr': res['Fr'].real, 'Ft': res['Ft'].real, 'Fph': res['Fph'].real}
    out = {}
    e = 1e-6
    for side in '+-':
        F0 = F(p0, r0, side)
        Fp = F(p0 + e*pc, r0 + e*pc[0], side); Fm = F(p0 - e*pc, r0 - e*pc[0], side)
        Fur = F(p0, r0, side, ur=e*o['ur_s'])
        hp = fields(M, Q, qm, p0 + e*pc, r0, side, model)[0]; hm = fields(M, Q, qm, p0 - e*pc, r0, side, model)[0]
        dth = (-o['varpi']*(hp - hm)/(2*e)).astype(complex)
        Fdt = F(p0, r0, side, dth=dth)
        out[side] = {k: (F0[k], (Fp[k] - Fm[k])/(2*e), (Fur[k] - F0[k])/e + (Fdt[k] - F0[k])) for k in F0}
        if which == 'l0':
            out[side] = {k: tuple(Y00*x for x in v) for k, v in out[side].items()}
    return out

if __name__ == '__main__':
    for which in ('l0', 'l1odd'):
        print(which, low_contrib(1.0, 0.0, 8.0, 0.0, which))
