"""Sec. 4.4: radial self-force of equation B (EM only, fixed RN) on circular orbits, to compare with Lu et al. 2026.
F^r = q f (u^t dF_rt + u^phi dF_rphi) (field strength: EM-gauge invariant, no metric perturbation in equation B).
Per (l, m): coefficient of Y_lm   f0 = q f0 u^t a_t'   (even; the a_r terms cancel on a circular orbit),
            coefficient of D_lm = sin(th) d_th Y_lm   f1 = q f0 u^phi a_odd'   (odd),
with a_t = f a', a_odd = a from the Maxwell master function a.  D_lm is re-expanded in Y_{l+-1,m} (Lu et al. eq. (fmode)),
one-sided scalar modes F_j are averaged over the two sides (removes A L) and summed after subtracting B^r.
l = 0 from Gauss's law (outside: Y00 f0 = q^2 f0 u^t / r0^2, inside 0)."""
import sys, numpy as np, mpmath as mp
from multiprocessing import Pool
from scipy.special import sph_harm_y
from p16_circ_sources import source_modes, orbit
from circ_modes import CircMode

def mode_task(args):
    M, Q, r0, qm, l, m = args
    S, o = source_modes(M, Q, r0, qm, l, m)
    w = m*o['Om']
    cm = CircMode(M, Q, r0, l, m, w, S, model='B')
    f0 = 1 - 2*M/r0 + Q*Q/r0**2; fp0 = 2*M/r0**2 - 2*Q*Q/r0**3
    L = l*(l + 1); q = qm
    out = {}
    for side, y in (('+', cm.y_out), ('-', cm.y_in)):
        a, da = y[2], y[3]
        if cm.parity == 'even':
            d2a = (-f0*fp0*da - (w*w - f0*L/r0**2)*a)/f0**2
            dat = fp0*da + f0*d2a
            out[side] = ('Y', q*f0*o['ut']*dat)
        else:
            out[side] = ('D', q*f0*o['uph']*da)
    return l, m, cm.parity, out

def Fr_modes(M, Q, r0, qm, jmax=30, nproc=4):
    jobs = [(M, Q, r0, qm, l, m) for l in range(1, jmax + 2) for m in range(0, l + 1)]
    with Pool(nproc) as p:
        res = p.map(mode_task, jobs, chunksize=1)
    f0Y = {}; f1D = {}
    for l, m, par, out in res:
        for side in '+-':
            kind, val = out[side]
            (f0Y if kind == 'Y' else f1D)[(l, m, side)] = val
    ut, uph, Om, f0 = orbit(M, Q, r0, qm)
    q = qm
    c = lambda l, m: np.sqrt((l*l - m*m)/((2*l - 1)*(2*l + 1))) if l >= 1 and abs(m) <= l - 1 + 1 and l*l >= m*m else 0.0
    Fj = {}
    for j in range(0, jmax + 1):
        val = {'+': 0.0, '-': 0.0}
        for side in '+-':
            tot = 0j
            for m in range(0, j + 1):
                Yjm = complex(sph_harm_y(j, m, np.pi/2, 0.0))
                term = f0Y.get((j, m, side), 0.0)
                if j - 1 >= 1 and m <= j - 1:
                    term += (j - 1)*c(j, m)*f1D.get((j - 1, m, side), 0.0)
                if m <= j + 1:
                    term -= (j + 2)*c(j + 1, m)*f1D.get((j + 1, m, side), 0.0)
                tot += (1.0 if m == 0 else 2.0)*np.real(Yjm*term)
            val[side] = np.real(tot)
        Fj[j] = val
    Fj[0]['+'] += q*q*f0*ut/r0**2          # Gauss-law monopole, outside only
    return Fj

def B_analytic(M, Q, r0, qm):
    ut, uph, Om, f0 = orbit(M, Q, r0, qm)
    U = f0*ut*ut; k2 = 1 - 1/U
    ar = qm*Q*f0*ut/r0**2
    K = mp.ellipk(k2); E = mp.ellipe(k2)
    return float(qm*qm*(f0 - r0*ar)/(np.pi*r0**2*np.sqrt(U))*(2*K - E))

def Fr_self(M, Q, r0, qm, jmax=30):
    import p28_redshift_total as P
    Fj = Fr_modes(M, Q, r0, qm, jmax)
    Fbar = {j: 0.5*(v['+'] + v['-']) for j, v in Fj.items()}
    Bth = B_analytic(M, Q, r0, qm)
    zR, Bfit, coef = P.regularize(Fbar, jmax, jmax - 14, 3)
    ut = orbit(M, Q, r0, qm)[0]
    Aj = {j: (v['+'] - v['-'])/(2*(j + 0.5)) for j, v in Fj.items()}
    return dict(Fr=zR, Bfit=Bfit, Bth=Bth, A=Aj[jmax], Ath=qm*qm/(r0**2*ut))

if __name__ == '__main__':
    lu = [(8, 0.3, 0.1, 1.87398), (8, 0.0, 0.1, 1.88080), (8, 0.3, -0.1, 1.88455),
          (10, 0.3, 0.1, 0.96522), (10, 0.0, 0.1, 0.96786), (10, 0.3, -0.1, 0.96945),
          (12, 0.3, 0.1, 0.56112), (12, 0.0, 0.1, 0.56233), (12, 0.3, -0.1, 0.56312),
          (15, 0.3, 0.1, 0.28873), (15, 0.0, 0.1, 0.28920), (15, 0.3, -0.1, 0.28953)]
    which = sys.argv[1] if len(sys.argv) > 1 else 'bench'
    if which == 'bench':
        r = Fr_self(1.0, 0.3, 10.0, 0.1)
        print(f"benchmark F^r = {r['Fr']:.13e}  (Lu et al. 9.6522452146764e-06, rel {r['Fr']/9.6522452146764e-06 - 1:.1e})")
        print(f"  B fit {r['Bfit']:.12e} vs analytic {r['Bth']:.12e};  A(j=30) {r['A']:.12e} vs analytic {r['Ath']:.12e}")
    else:
        for (r0, Q, qm, ref) in lu:
            r = Fr_self(1.0, Q, float(r0), qm)
            v = 1e3*r['Fr']/qm**2
            print(f"r0={r0} Q={Q} q/m={qm:+}: 10^3 F^r/q^2 = {v:.6f}  Lu {ref:.5f}  diff {v - ref:+.1e}   B fit/th - 1 = {r['Bfit']/r['Bth'] - 1:.1e}", flush=True)
