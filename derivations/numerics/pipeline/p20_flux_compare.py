"""Dissipative part, first look: energy-loss rate on circular orbits from equation B (EM only, fixed RN)
and equation C (fully coupled), Edot = Edot_inf + Edot_H, per (m/M)^2 (q = (q/m) m).
ISCO from the minimum of E(r0) along the circular-orbit family (eq. circ-ut).
Usage: python p20_flux_compare.py  -> flux_compare.json"""
import json, time, numpy as np
from multiprocessing import Pool
from scipy.optimize import minimize_scalar
from p16_circ_sources import source_modes, orbit
from circ_modes import CircMode

def energy(M, Q, r0, qm):
    ut, uph, Om, f0 = orbit(M, Q, r0, qm)
    return f0*ut + qm*Q/r0

def isco(M, Q, qm):
    """ISCO = minimum of E(r0) on the circular-orbit family; grid search, then bounded refinement.
    Radii where no circular orbit exists (complex u^t or f (u^t)^2 < 1) are skipped."""
    rp = M + np.sqrt(M*M - Q*Q)
    rs = np.linspace(rp + 0.05, 40, 8000)
    Es = np.full(len(rs), np.nan)
    with np.errstate(all='ignore'):
        for k, r0 in enumerate(rs):
            ut, uph, Om, f0 = orbit(M, Q, r0, qm)
            if np.isfinite(ut) and ut > 0 and f0*ut*ut > 1:
                Es[k] = f0*ut + qm*Q/r0
    i = int(np.nanargmin(Es))
    lo, hi = rs[max(i - 3, 0)], rs[min(i + 3, len(rs) - 1)]
    res = minimize_scalar(lambda r: energy(M, Q, r, qm), bounds=(lo, hi), method='bounded', options=dict(xatol=1e-9))
    return res.x

def task(args):
    M, Q, r0, qm, l, m, model = args
    S, o = source_modes(M, Q, r0, qm, l, m)
    cm = CircMode(M, Q, r0, l, m, m*o['Om'], S, model=model)
    w, l_ = cm.w, cm.l
    lam4 = (l_ + 2)*(l_ + 1)*l_*(l_ - 1)
    # gravitational and electromagnetic parts separately (they decouple at infinity and at the horizon)
    Eg = w*w/(32*np.pi)*lam4*(abs(cm.Cplus[0])**2 + abs(cm.Cminus[0])**2)
    Ee = w*w/(32*np.pi)*16*l_*(l_ + 1)*(abs(cm.Cplus[1])**2 + abs(cm.Cminus[1])**2)
    return model, l, m, Eg, Ee

if __name__ == '__main__':
    lmax = 14
    out = []
    t0 = time.time()
    for Q in [0.3, 0.6, 0.9]:
        for qm in [-1.0, -0.5, 0.5, 1.0]:
            ri = isco(1.0, Q, qm)
            radii = [round(ri + 0.5, 3) + 0.001, 8.0, 10.0, 15.0]   # +0.001: rounding must not drop the near-ISCO point
            radii = sorted(set(r for r in radii if r >= ri + 0.5))
            for r0 in radii:
                jobs = [(1.0, Q, r0, qm, l, m, mod) for mod in ('B', 'C') for l in range(1, lmax + 1) for m in range(1, l + 1)]
                with Pool(4) as p:
                    res = p.map(task, jobs)
                EB = sum(x[4] for x in res if x[0] == 'B')
                ECg = sum(x[3] for x in res if x[0] == 'C'); ECe = sum(x[4] for x in res if x[0] == 'C')
                EC = ECg + ECe
                lastC = sum(x[3] + x[4] for x in res if x[0] == 'C' and x[1] == lmax)
                rec = dict(Q=Q, qm=qm, isco=ri, r0=r0, EB=EB, EC=EC, ECg=ECg, ECe=ECe, ratio=EC/EB, lastC=lastC)
                out.append(rec)
                print(f'Q={Q} q/m={qm:+} isco={ri:.3f} r0={r0}: B(EM)={EB:.6e}  C: GW={ECg:.6e} EM={ECe:.6e} '
                      f'total/B={EC/EB:.4f} EM_C/EM_B={ECe/EB:.6f} '
                      f'(l={lmax} share {lastC/EC:.1e})  [{time.time()-t0:.0f}s]', flush=True)
                json.dump(out, open('flux_compare.json', 'w'))
    print('done', flush=True)
