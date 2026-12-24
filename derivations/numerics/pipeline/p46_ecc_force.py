"""Sec. 6: O(e) conservative self-force on slightly eccentric orbits, l >= 1 modes from the master functions
(the (1,0) odd and l = 0 modes are added separately, p47).  Per (l, m) and side:
  F(t) = F0 + e [Fc cos(varpi t) + Fs sin(varpi t)]   for F^r, F_t, F_phi (coefficients of Y or D at phi = 0).
Usage: p46_ecc_force.py M Q r0 qm [model] [jmax]"""
import sys, time, json, numpy as np
from multiprocessing import Pool
from scipy.special import sph_harm_y
from ecc_core import ecc_orbit, ExtMode, src_general
from ecc_force import comps, force
import p28_redshift_total as P

KEYS = ('Fr', 'Ft', 'Fph')

def _F(M, Q, r, qm, m, w, em, C, side, ut, ur, uph, model):
    yo, yi = em.field(C, r)
    y = yo if side == '+' else yi
    c = comps(M, Q, em.l, em.parity, model, r, w, y)
    return force(M, Q, r, qm, m, w, c, em.parity, ut, ur, uph)

def mode_task(args):
    M, Q, r0, qm, l, m, model = args
    o = ecc_orbit(M, Q, r0, qm)
    ut, uph, Om, vp = o['ut'], o['uph'], o['Om'], o['varpi']
    w0 = m*Om
    em0 = ExtMode(M, Q, r0, l, m, w0, model=model)
    src = lambda rs, a, b, c: src_general(M, Q, rs, qm, l, m, a, b, c)
    C0 = em0.K(r0, src(r0, ut, 0.0, uph))
    h = float(__import__("os").environ.get("ECC_H", "4e-4"))*r0; du = 1e-6
    out = {}
    # n = +-1 amplitudes
    Cn = {}
    for n in (+1, -1):
        wn = w0 + n*vp
        emn = ExtMode(M, Q, r0, l, m, wn, model=model)
        K = lambda rs, s: emn.K(rs, s)
        Kr = lambda rs: K(rs, src(rs, ut, 0.0, uph))
        dK_dr = (-Kr(r0 + 2*h) + 8*Kr(r0 + h) - 8*Kr(r0 - h) + Kr(r0 - 2*h))/(12*h)
        # source derivatives along the cos direction (u^t, u^phi) and the sin direction (u^r)
        sp_ = src(r0, ut + du*o['dut_c'], 0.0, uph + du*o['duph_c']); sm_ = src(r0, ut - du*o['dut_c'], 0.0, uph - du*o['duph_c'])
        dsrc_c = {k: (sp_[k] - sm_[k])/(2*du) for k in sp_}
        sp_ = src(r0, ut, du*o['ur_s'], uph); sm_ = src(r0, ut, -du*o['ur_s'], uph)
        dsrc_s = {k: (sp_[k] - sm_[k])/(2*du) for k in sp_}
        K0 = K(r0, src(r0, ut, 0.0, uph))
        Cn[n] = (0.5*(o['dr_c']*dK_dr + K(r0, dsrc_c))
                 + 0.5j*n*(K(r0, dsrc_s) - 1j*m*o['dphi_s']*K0), emn, wn)
    for side in '+-':
        F0 = _F(M, Q, r0, qm, m, w0, em0, C0, side, ut, 0.0, uph, model)
        Fp = [_F(M, Q, r0 + k*h, qm, m, w0, em0, C0, side, ut, 0.0, uph, model) for k in (2, 1, -1, -2)]
        Fu_p = _F(M, Q, r0, qm, m, w0, em0, C0, side, ut + du*o['dut_c'], 0.0, uph + du*o['duph_c'], model)
        Fu_m = _F(M, Q, r0, qm, m, w0, em0, C0, side, ut - du*o['dut_c'], 0.0, uph - du*o['duph_c'], model)
        Fr_p = _F(M, Q, r0, qm, m, w0, em0, C0, side, ut, du*o['ur_s'], uph, model)
        Fr_m = _F(M, Q, r0, qm, m, w0, em0, C0, side, ut, -du*o['ur_s'], uph, model)
        Fn = {n: _F(M, Q, r0, qm, m, Cn[n][2], Cn[n][1], Cn[n][0], side, ut, 0.0, uph, model) for n in (1, -1)}
        res = {}
        for k in KEYS:
            dFdr = (-Fp[0][k] + 8*Fp[1][k] - 8*Fp[2][k] + Fp[3][k])/(12*h)
            Fc = o['dr_c']*dFdr + (Fu_p[k] - Fu_m[k])/(2*du) + Fn[1][k] + Fn[-1][k]
            Fs = (Fr_p[k] - Fr_m[k])/(2*du) + 1j*m*o['dphi_s']*F0[k] - 1j*Fn[1][k] + 1j*Fn[-1][k]
            res[k] = (F0[k], Fc, Fs)
        out[side] = res
    return l, m, em0.parity, out

def cfac(l, m):
    if l < 1 or abs(m) >= l: return 0.0
    return np.sqrt((l*l - m*m)/((2*l - 1)*(2*l + 1)))

def jmodes(res, jmax):
    """combine (l, m) coefficients into scalar-harmonic j-modes; returns Fj[key][part][j][side] (part 0, c, s)."""
    Y = {}; D = {}
    for l, m, par, out in res:
        for s in '+-':
            (Y if par == 'even' else D)[(l, m, s)] = out[s]
    Fj = {k: [{}, {}, {}] for k in KEYS}
    for j in range(0, jmax + 1):
        for k in KEYS:
            for p in range(3):
                Fj[k][p][j] = {}
                for s in '+-':
                    tot = 0.0
                    for m in range(0, j + 1):
                        Yjm = complex(sph_harm_y(j, m, np.pi/2, 0.0))
                        term = Y[(j, m, s)][k][p] if (j, m, s) in Y else 0.0
                        if (j - 1, m, s) in D: term += (j - 1)*cfac(j, m)*D[(j - 1, m, s)][k][p]
                        if (j + 1, m, s) in D: term -= (j + 2)*cfac(j + 1, m)*D[(j + 1, m, s)][k][p]
                        tot += (1.0 if m == 0 else 2.0)*np.real(Yjm*term)
                    Fj[k][p][j][s] = tot
    return Fj

def run(M, Q, r0, qm, model='C', jmax=30, nproc=4):
    jobs = [(M, Q, r0, qm, l, m, model) for l in range(1, jmax + 2) for m in range(0, l + 1) if not (l == 1 and m == 0)]
    jobs.sort(key=lambda a: -a[4])
    with Pool(nproc) as p:
        res = p.map(mode_task, jobs, chunksize=1)
    return jmodes(res, jmax)

if __name__ == '__main__':
    M, Q, r0, qm = [float(x) for x in sys.argv[1:5]]
    model = sys.argv[5] if len(sys.argv) > 5 else 'C'
    jmax = int(sys.argv[6]) if len(sys.argv) > 6 else 30
    t0 = time.time()
    Fj = run(M, Q, r0, qm, model, jmax)
    print(f'{model} Q={Q} r0={r0} q/m={qm}: {time.time() - t0:.0f} s')
    for k in KEYS:
        for p, name in enumerate(('0', 'c', 's')):
            Fbar = {j: 0.5*(v['+'] + v['-']) for j, v in Fj[k][p].items()}
            R, B, coef = P.regularize(Fbar, jmax, jmax - 14, 3)
            R2 = P.regularize(Fbar, jmax, jmax - 10, 2)[0]
            print(f'  {k}_{name}: sum-B = {R: .10e}  B = {B: .6e}  (spread {abs(R - R2):.1e})  j=2,10,20,30: '
                  + ' '.join(f'{Fbar[j]: .3e}' for j in (2, 10, 20, 30)))
    json.dump({k: [{str(j): v for j, v in part.items()} for part in Fj[k]] for k in KEYS},
              open(f'ecc_modes_{model}_Q{Q}_r{r0}_q{qm}.json', 'w'))
