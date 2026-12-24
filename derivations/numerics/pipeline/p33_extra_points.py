"""Sec. 4.6: extra parameter points.  Q/M = 0.99 with q/m = +-0.5, +-1, and the special points q/m = Q/M
(Q/M = 0.6, 0.9), where the total electric dipole (q - Qm/M) x_p vanishes.  (qQ = mM was tried first by mistake:
there the Newtonian forces cancel, E > 1 and decreases monotonically outward, so there is no stable circular orbit.)
For each point: energy flux (equations B and C, l <= 14) and the invariant z (l_max = 30).
Appends to flux_compare_extra.json and z_compare_extra.json."""
import json, os, time, numpy as np
from multiprocessing import Pool
from p20_flux_compare import isco, task as flux_task
from p28_redshift_total import compute
from p16_circ_sources import orbit

if __name__ == '__main__':
    sets = [(0.99, -1.0), (0.99, -0.5), (0.99, 0.5), (0.99, 1.0), (0.6, 0.6), (0.9, 0.9)]   # q/m = Q/M: total dipole (q - Qm/M) x_p = 0
    ff, fz = 'flux_compare_extra.json', 'z_compare_extra.json'
    F = json.load(open(ff)) if os.path.exists(ff) else []
    Z = json.load(open(fz)) if os.path.exists(fz) else []
    have = {(p['Q'], p['qm'], p['r0']) for p in Z}
    lmax = 14
    for Q, qm in sets:
        ri = isco(1.0, Q, qm)
        radii = sorted(set(r for r in [round(ri + 0.5, 3) + 0.001, 8.0, 10.0, 15.0] if r >= ri + 0.5))
        print(f'Q={Q} q/m={qm:+.4f}: ISCO {ri:.4f}, radii {radii}', flush=True)
        for r0 in radii:
            if (Q, qm, r0) in have: continue
            t0 = time.time()
            jobs = [(1.0, Q, r0, qm, l, m, mod) for mod in ('B', 'C') for l in range(1, lmax + 1) for m in range(1, l + 1)]
            with Pool(4) as p:
                res = p.map(flux_task, jobs)
            EB = sum(x[4] for x in res if x[0] == 'B')
            ECg = sum(x[3] for x in res if x[0] == 'C'); ECe = sum(x[4] for x in res if x[0] == 'C')
            F.append(dict(Q=Q, qm=qm, isco=ri, r0=r0, EB=EB, EC=ECg + ECe, ECg=ECg, ECe=ECe, ratio=(ECg + ECe)/EB))
            json.dump(F, open(ff, 'w'), indent=1)
            rC = compute(1.0, Q, r0, qm, 30, 'C'); rB = compute(1.0, Q, r0, qm, 30, 'B')
            Z.append(dict(Q=Q, qm=qm, r0=r0, isco=ri, ut=orbit(1.0, Q, r0, qm)[0], zC=rC['zR'], zB=rB['zR'],
                          spreadC=rC['spread'], spreadB=rB['spread'], sideC=rC['side'], sideB=rB['side']))
            json.dump(Z, open(fz, 'w'), indent=1)
            print(f'  r0={r0}: EB={EB:.4e} EC={ECg + ECe:.4e} (grav {ECg:.3e}, EM {ECe:.3e}) EM_C/EB={ECe/EB:.4f} | '
                  f'zC={rC["zR"]:.6e} zB={rB["zR"]:.6e} sides {rC["side"]:.0e}  ({time.time() - t0:.0f} s)', flush=True)
    print('done', flush=True)
