"""Energy flux for a circular orbit, Schwarzschild check (Q = 0, q = 0) and a charged case."""
import sys, time, numpy as np
from multiprocessing import Pool
from p16_circ_sources import source_modes, orbit
from circ_modes import CircMode

def task(args):
    M, Q, r0, qm, l, m = args
    S, o = source_modes(M, Q, r0, qm, l, m)
    w = m*o['Om']
    cm = CircMode(M, Q, r0, l, m, w, S)
    Ei, Eh = cm.flux()
    return l, m, Ei, Eh, cm.Cplus, cm.Cminus

def total(M, Q, r0, qm, lmax, nproc=4):
    jobs = [(M, Q, r0, qm, l, m) for l in range(2 if Q == 0 and qm == 0 else 1, lmax + 1) for m in range(1, l + 1)]
    with Pool(nproc) as p:
        res = p.map(task, jobs)
    Ei = sum(r[2] for r in res); Eh = sum(r[3] for r in res)
    return Ei, Eh, res

if __name__ == '__main__':
    t0 = time.time()
    for r0 in [10.0, 6.0]:
        Ei, Eh, res = total(1.0, 0.0, r0, 0.0, int(sys.argv[1]) if len(sys.argv) > 1 else 12)
        l22 = [r for r in res if r[0] == 2 and r[1] == 2][0]
        print(f'Schwarzschild r0={r0}: Edot_inf = {Ei:.8e}, Edot_hor = {Eh:.3e}, (2,2) inf {l22[2]:.8e}  [{time.time()-t0:.0f}s]', flush=True)
