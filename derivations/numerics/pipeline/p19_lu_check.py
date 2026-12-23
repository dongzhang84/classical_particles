"""Equation B (EM only, fixed RN) energy fluxes vs Lu et al. 2026 benchmark: r0 = 10M, Q = 0.3, q/mu = 0.1:
Edot_inf = 5.8059995450632e-7, Edot_H = 2.6981729595257e-9 (l <= 22), and their Table I local power."""
import sys, time, numpy as np
from multiprocessing import Pool
from p16_circ_sources import source_modes
from circ_modes import CircMode
def task(args):
    M, Q, r0, qm, l, m, model = args
    S, o = source_modes(M, Q, r0, qm, l, m)
    cm = CircMode(M, Q, r0, l, m, m*o['Om'], S, model=model)
    return l, m, cm.flux(), o['Om']
if __name__ == '__main__':
    lmax = int(sys.argv[1]) if len(sys.argv) > 1 else 22
    t0 = time.time()
    for (r0, Q, qm, ref) in [(10.0, 0.3, 0.1, (5.8059995450632e-7, 2.6981729595257e-9))]:
        jobs = [(1.0, Q, r0, qm, l, m, 'B') for l in range(1, lmax + 1) for m in range(1, l + 1)]
        with Pool(4) as p:
            res = p.map(task, jobs)
        Ei = sum(x[2][0] for x in res); Eh = sum(x[2][1] for x in res)
        print(f'r0={r0} Q={Q} q/m={qm}: M Omega = {res[0][3]:.8f};  Edot_inf = {Ei:.13e} (Lu {ref[0]:.13e}, rel {abs(Ei/ref[0]-1):.1e});'
              f'  Edot_H = {Eh:.13e} (Lu {ref[1]:.13e}, rel {abs(Eh/ref[1]-1):.1e})  [{time.time()-t0:.0f}s]', flush=True)
