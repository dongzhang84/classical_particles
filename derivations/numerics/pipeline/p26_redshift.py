"""Sec. 4.5: redshift-type invariant for circular orbits, from the RW-gauge field on each side of the orbit.
  z = 1/2 h_uu + (q/m) a_u,   u = u^t (1, 0, 0, Omega)
is unchanged by any helically symmetric gravitational gauge vector xi (delta(1/2 h_uu) = -xi_b a^b,
delta a_u = xi^b F_ba u^a, m a^b = q F^b_c u^c) and by any helically symmetric EM gauge function, even when xi
is discontinuous at r0, because only derivatives along u (t and phi) enter.  Hence the one-sided RW-gauge
values of each l-mode must agree with each other and with the (continuous) Lorenz-gauge value.
This script: modes l >= 2 (all m, incl. static m = 0) and (l, m) = (1, +-1); retarded field; returns per l
the two one-sided values (sum over m)."""
import sys, json, time, numpy as np
from multiprocessing import Pool
from p16_circ_sources import source_modes
from circ_modes import CircMode
from circ_fields import even_fields, odd_fields

_cache = {}
def fields_for(M, Q, l, parity):
    k = (M, Q, l, parity)
    if k not in _cache:
        _cache[k] = even_fields(M, Q, l, 0) if parity == 'even' else odd_fields(M, Q, l, 0)
    return _cache[k]

def z_side(M, Q, r0, qm, w, y, Y, Yth, parity, fl, ut, Om, model='C', only_h=False):
    v = {k: complex(fn(r0, w, *y)) for k, fn in fl.items()}
    if parity == 'even':
        h_kk = v['Htt']*Y + Om*Om*r0**2*v['K']*Y         # h_tt + 2 Om h_tph + Om^2 h_phph, h_tph = 0 (RW)
        a_k = v['at']*Y                                  # a_ph = 0 (even EM gauge of the master functions)
    else:
        h_kk = 2*Om*v['ht']*Yth                          # odd: h_tph = h_t X_ph, X_ph = d_th Y at the equator
        a_k = Om*v['ao']*Yth
    if model == 'B':
        h_kk = 0.0                                       # equation B: fixed metric
    if only_h:
        return 0.5*ut*ut*h_kk                           # 1/2 h_uu alone (Sec. 4.5, redshift)
    return 0.5*ut*ut*h_kk + qm*ut*a_k

def task(args):
    M, Q, r0, qm, l, m, model = args[:7]
    only_h = args[7] if len(args) > 7 else False
    S, o = source_modes(M, Q, r0, qm, l, m)
    w = m*o['Om']
    cm = CircMode(M, Q, r0, l, m, w, S, model=model)
    fl = fields_for(M, Q, l, cm.parity)
    yo, yi = cm.y_out.copy(), cm.y_in.copy()
    if model == 'B':
        # equation B: no metric perturbation; the EM field follows from a alone (a_t = f a', a_r = -i w a/f)
        yo[:2] = 0; yi[:2] = 0
    zo = z_side(M, Q, r0, qm, w, yo, o['Y'], o['Yth'], cm.parity, fl, o['ut'], o['Om'], model, only_h)
    zi = z_side(M, Q, r0, qm, w, yi, o['Y'], o['Yth'], cm.parity, fl, o['ut'], o['Om'], model, only_h)
    wt = 1.0 if m == 0 else 2.0
    return l, m, wt*np.real(zo), wt*np.real(zi)

def run(M, Q, r0, qm, lmax, model='C', nproc=4, only_h=False):
    jobs = [(M, Q, r0, qm, l, m, model, only_h) for l in range(1, lmax + 1) for m in range(0 if l >= 2 else 1, l + 1)]
    with Pool(nproc) as p:
        res = p.map(task, jobs, chunksize=1)
    zl = {}
    for l, m, zo, zi in res:
        a = zl.setdefault(l, [0.0, 0.0]); a[0] += zo; a[1] += zi
    return zl

if __name__ == '__main__':
    M, Q, r0, qm = [float(x) for x in sys.argv[1:5]]
    lmax = int(sys.argv[5]); model = sys.argv[6] if len(sys.argv) > 6 else 'C'
    t0 = time.time()
    zl = run(M, Q, r0, qm, lmax, model)
    for l in sorted(zl):
        zo, zi = zl[l]
        print(f'l={l:3d}  z+ = {zo: .14e}  z- = {zi: .14e}  rel diff {abs(zo - zi)/max(abs(zo), 1e-300):.1e}', flush=True)
    print(f'time {time.time() - t0:.1f} s')
