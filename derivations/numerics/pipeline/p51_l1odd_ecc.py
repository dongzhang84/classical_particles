"""Sec. 6: l = 1 odd (m = 0) mode on the O(e) eccentric orbit, charged case (equations B and C).
EM (A_phi = a_o D): for omega != 0 the l = 1 odd Maxwell master equation decouples from gravity (coupling ~ (l+2)(l-1)):
  f (f a')' + (omega^2 + V) a = -f Jflat delta,  V = -f (2 r^2 + 4 Q^2)/r^4 (C) or -2 f/r^2 (B),
so the n = +-1 parts are radiating magnetic dipoles, solved with outgoing/ingoing conditions.  n = 0: the static
coupled solution (p27).
Gravity (h_t D, gauge h_r = 0): the t-phi Einstein equation has no time derivative; with h_t = r^2 y it integrates to
  r^4 y' = -4 Q a_o + C,   C = C_in inside, C_out = C_in + Delta C outside (Delta C = r_p^2 [h_t'] = 8 pi L Yth, constant),
and the r-phi equation makes C constant in time (total angular momentum of field + hole).  Hence
  y_out(t, r) = -int_r^inf (-4 Q a_o^+ + C_out)/r'^4 dr',  y continuous at r_p(t),
  d_t y_out = 4 Q int_r^inf d_t a_o^+ / r'^4,  d_t y_in(r_p) = d_t y_out(r_p) + (dr_p/dt) Delta C / r_p^4.
Output: {side: {key: (F0, Fc, Fs)}}, coefficients of D_10."""
import numpy as np
from scipy.integrate import quad
from ecc_core import ecc_orbit, ExtMode
from ecc_force import force_arrays
from p27_low_modes import l1odd_mode

Yth = -np.sqrt(3/(4*np.pi))

def contrib(M, Q, r0, qm, model='C'):
    o = ecc_orbit(M, Q, r0, qm)
    ut, uph, vp = o['ut'], o['uph'], o['varpi']
    f = lambda r: 1 - 2*M/r + Q*Q/r**2; fp = lambda r: 2*M/r**2 - 2*Q*Q/r**3
    grav = model != 'B'
    # ---- n = 0: static coupled solution at r0 (p27), Taylor-extended with its ODE
    st = l1odd_mode(M, Q, r0, qm, model)
    def rhs(r, y):
        ht, dht, ao, dao = y
        if not grav: ht = dht = 0.0
        dd_ht = (2*ht/r**2 - 4*Q*dao/r**2) if grav else 0.0
        dd_ao = (-2*(M*r - Q*Q)/r**3*dao + 2*ao/r**2 - Q*dht/r**2 + 2*Q*ht/r**3)/f(r)
        return np.array([dht, dd_ht, dao, dd_ao])
    Y0 = {'+': np.array(st['y_out'], dtype=float), '-': np.array(st['y_in'], dtype=float)}
    # ---- n = +-1: EM amplitudes
    def Jf(ut_, uph_):
        return 4*np.pi*qm*uph_*Yth/(2*ut_)
    an = {}
    for n in (1, -1):
        wn = n*vp
        em = ExtMode(M, Q, r0, 1, 0, wn, model=model, span=0.02*r0)
        def basis(r):
            return em.outs[1](r)[2:4], em.ins[1](r)[2:4]
        def K(rs, J):
            bo, bi = basis(rs)
            Mm = np.array([[bo[0], -bi[0]], [bo[1], -bi[1]]])
            return np.linalg.solve(Mm, np.array([0.0, -J/f(rs)]))
        h = 4e-4*r0; du = 1e-6
        J0 = Jf(ut, uph)
        dK = (-K(r0 + 2*h, J0) + 8*K(r0 + h, J0) - 8*K(r0 - h, J0) + K(r0 - 2*h, J0))/(12*h)
        dJc = (Jf(ut + du*o['dut_c'], uph + du*o['duph_c']) - Jf(ut - du*o['dut_c'], uph - du*o['duph_c']))/(2*du)
        Cn = 0.5*(o['dr_c']*dK + K(r0, dJc))            # no u^r dependence, no phase (m = 0)
        bo, bi = basis(r0)
        val = {'+': Cn[0]*bo, '-': Cn[1]*bi}         # (a, a') at r0 on each side
        # y_out,n(r0) = 4 Q int_{r0}^inf a^+_n / r^4  (outgoing solution dense on [r0 - span, ri])
        ri = em.outs[1].t_max if hasattr(em.outs[1], 't_max') else None
        ra = max(em.outs[1].ts) if hasattr(em.outs[1], 'ts') else None
        rmax = ra
        g = lambda r, part: (Cn[0]*em.outs[1](r)[2]).real/r**4 if part == 0 else (Cn[0]*em.outs[1](r)[2]).imag/r**4
        yI = 0.0
        if grav and Q != 0:
            pts = np.concatenate([np.linspace(r0, min(rmax, r0 + 200), 400), np.geomspace(min(rmax, r0 + 200), rmax, 400)[1:]])
            vals = np.array([Cn[0]*em.outs[1](r)[2]/r**4 for r in pts])
            yI = 4*Q*np.trapezoid(vals, pts)
        an[n] = dict(w=wn, val=val, y=yI)
    dC = r0**2*(Y0['+'][1] - Y0['-'][1]) if grav else 0.0   # Delta C = r^2 [h_t'] (constant along the orbit)
    out = {}
    for side in '+-':
        y0 = Y0[side]
        def F(ht, dht, dtht, ao, dao, dtao, r, ut_, ur_, uph_):
            hh = np.zeros((4, 4), dtype=complex); dh = np.zeros((4, 4), dtype=complex); dt = np.zeros((4, 4), dtype=complex)
            hh[0, 3] = hh[3, 0] = ht; dh[0, 3] = dh[3, 0] = dht; dt[0, 3] = dt[3, 0] = dtht
            fe = np.zeros((4, 4), dtype=complex)
            fe[0, 3] = dtao; fe[3, 0] = -dtao; fe[1, 3] = dao; fe[3, 1] = -dao
            res = force_arrays(M, Q, r, qm, 0, hh, dh, dt, fe, ut_, ur_, uph_)
            return {'Fr': res['Fr'], 'Ft': res['Ft'], 'Fph': res['Fph']}
        F0 = F(y0[0], y0[1], 0, y0[2], y0[3], 0, r0, ut, 0.0, uph)
        # cos part: displacement of the static n = 0 field, 4-velocity change, and the n = +-1 fields (cos combination)
        d = rhs(r0, y0)
        e = 1e-6
        yp = y0 + e*o['dr_c']*d
        if grav and side == '-':
            # continuity of y = h_t/r^2 at the moving particle: the interior rigid-rotation constant follows the
            # exterior, y_in(r_p) = y_out(r_p), i.e. an extra dr Delta C/r0^4 in y
            dy = e*o['dr_c']*dC/r0**4
            yp[0] += r0**2*dy; yp[1] += 2*r0*dy
        Fd = F(yp[0], yp[1], 0, yp[2], yp[3], 0, r0 + e*o['dr_c'], ut + e*o['dut_c'], 0.0, uph + e*o['duph_c'])
        Fc = {k: (Fd[k] - F0[k])/e for k in F0}
        Fs = {k: 0j for k in F0}
        # u^r (sin)
        Fu = F(y0[0], y0[1], 0, y0[2], y0[3], 0, r0, ut, e*o['ur_s'], uph)
        for k in F0: Fs[k] += (Fu[k] - F0[k])/e
        # n = +-1 fields: a_n, a_n', d_t a_n = -i w a_n; gravity: y_n = y_out,n (continuous), y_n' = -4 Q a_n / r^4,
        # d_t y_n = -i w y_n (+ for the inside: dr/dt Delta C / r^4, a sin term)
        for n in (1, -1):
            A = an[n]; w = A['w']; a, da = A['val'][side]
            yn = A['y'] if grav else 0.0
            dyn = (-4*Q*a/r0**4) if grav else 0.0
            ht = r0**2*yn; dht = 2*r0*yn + r0**2*dyn; dtht = -1j*w*ht
            Fn = F(ht, dht, dtht, a, da, -1j*w*a, r0, ut, 0.0, uph)
            Fn0 = F(0, 0, 0, 0, 0, 0, r0, ut, 0.0, uph)
            for k in F0:
                v = Fn[k] - Fn0[k]
                Fc[k] += v; Fs[k] += (-1j*v if n == 1 else 1j*v)
        if grav and side == '-':
            dt_extra = r0**2*(o['ur_s']/ut)*dC/r0**4          # d_t h_t inside, sin amplitude
            Fx = F(y0[0], y0[1], dt_extra, y0[2], y0[3], 0, r0, ut, 0.0, uph)
            for k in F0: Fs[k] += Fx[k] - F0[k]
        out[side] = {k: (F0[k].real, Fc[k].real, Fs[k].real) for k in F0}
    return out

if __name__ == '__main__':
    from p47_ecc_low import low_contrib
    from p34_Fr_C import low_l1odd
    print('Q = q = 0 vs p47:')
    a = contrib(1.0, 0.0, 8.0, 0.0); b = low_contrib(1.0, 0.0, 8.0, 0.0, 'l1odd')
    for s in '+-':
        for k in ('Fr', 'Fph', 'Ft'):
            print(f'  {s} {k}: new {a[s][k]}  p47 {b[s][k]}')
    for (Q, qm, model) in ((0.6, 0.5, 'C'), (0.6, 0.5, 'B'), (0.9, -0.5, 'C')):
        a = contrib(1.0, Q, 8.0, qm, model); c = low_l1odd(1.0, Q, 8.0, qm, model)
        print(f'{model} Q={Q} q/m={qm}: static F^r new {a["+"]["Fr"][0]:.10e} {a["-"]["Fr"][0]:.10e}  p34 {complex(c["+"]).real:.10e} {complex(c["-"]).real:.10e}')
        print('   O(e):', {s: {k: (round(a[s][k][1], 8), round(a[s][k][2], 8)) for k in ('Fr', 'Fph')} for s in '+-'})
