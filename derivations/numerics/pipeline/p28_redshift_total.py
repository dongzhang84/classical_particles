"""Sec. 4.5: the regularized redshift-type invariant z^R = 1/2 h^R_uu + (q/m) a^R_u (mass m = 1).
l >= 2 (all m) and (1, +-1) from the master functions (p26), l = 0 and (1, 0) from p27.  Regularization: fit
  z_l = B + C/((2l-1)(2l+3)) + D/((2l-3)(2l-1)(2l+3)(2l+5)) + E/((2l-5)...(2l+7))
on l in [lfit, lmax]; the C, D, E terms sum to zero over l >= 0, so z^R = sum_{l<=lmax}(z_l - B) - tail."""
import sys, json, time, numpy as np
from p26_redshift import run
from p27_low_modes import l0_mode, l1odd_mode
from p16_circ_sources import orbit

def basis(l, k):
    p = 1.0
    for j in range(1, k + 1):
        p *= (2*l + 1 - 2*j)*(2*l + 1 + 2*j)
    return 1.0/p

def regularize(zl, lmax, lfit, nterms=3):
    ls = np.arange(lfit, lmax + 1)
    A = np.array([[1.0] + [basis(l, k) for k in range(1, nterms + 1)] for l in ls])
    coef, *_ = np.linalg.lstsq(A, np.array([zl[l] for l in ls]), rcond=None)
    B = coef[0]
    # each fitted term sums to zero over all l >= 0, so its tail beyond lmax is exactly minus its partial sum
    # (an earlier version summed the tail only up to l = 20000; the missing ~C/(4*20000) gave a 1.4e-4 y^2 error)
    tail = -sum(sum(coef[k]*basis(l, k) for k in range(1, nterms + 1)) for l in range(0, lmax + 1))
    zR = sum(zl[l] - B for l in range(0, lmax + 1)) + tail
    return zR, B, coef

def compute(M, Q, r0, qm, lmax=30, model='C', nproc=4):
    t0 = time.time()
    zl2 = run(M, Q, r0, qm, lmax, model, nproc)
    zl = {l: 0.5*(v[0] + v[1]) for l, v in zl2.items()}
    side = max(abs(v[0] - v[1])/abs(v[0]) for l, v in zl2.items() if l >= 2)
    z0 = l0_mode(M, Q, r0, qm, model)['z']
    z1o = l1odd_mode(M, Q, r0, qm, model)
    zl[0] = z0
    zl[1] = zl.get(1, 0.0) + 0.5*(z1o['z_out'] + z1o['z_in'])
    out = {}
    for lfit, nt in ((lmax - 14, 3), (lmax - 10, 2), (lmax - 18, 4)):
        out[(lfit, nt)] = regularize(zl, lmax, lfit, nt)
    zR, B, coef = out[(lmax - 14, 3)]
    spread = max(abs(v[0] - zR) for v in out.values())
    return dict(zR=zR, B=B, spread=spread, side=side, zl=zl, time=time.time() - t0)

if __name__ == '__main__':
    M, Q, r0, qm = [float(x) for x in sys.argv[1:5]]
    lmax = int(sys.argv[5]) if len(sys.argv) > 5 else 30
    model = sys.argv[6] if len(sys.argv) > 6 else 'C'
    res = compute(M, Q, r0, qm, lmax, model)
    ut = orbit(M, Q, r0, qm)[0]
    print(f'{model} M={M} Q={Q} r0={r0} q/m={qm} lmax={lmax}: z^R = {res["zR"]:.12e}  (fit spread {res["spread"]:.1e}), '
          f'B = {res["B"]:.12e}, sides agree to {res["side"]:.1e}, u^t z^R = {ut*res["zR"]:.12e}, {res["time"]:.0f} s', flush=True)
