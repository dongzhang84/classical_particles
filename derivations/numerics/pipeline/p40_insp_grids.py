"""Ch. 5: flux grids for the inspiral, equations B and C, large-charge parameter set.
Q/M = 0.3, 0.6, 0.9, 0.99;  q/m = -1, -0.5, +0.5, +1, Q/M.  N = 30 radii from the ISCO (s^2 spacing) to 40M.
Writes insp_grids.json (one record per (Q, q/m, model))."""
import json, os, time, numpy as np
from multiprocessing import Pool
from p20_flux_compare import isco
from p39_inspiral import flux_grid
if __name__ == '__main__':
    fn = 'insp_grids.json'
    D = json.load(open(fn)) if os.path.exists(fn) else []
    have = {(d['Q'], d['qm'], d['model']) for d in D}
    sets = [(Q, qm) for Q in (0.3, 0.6, 0.9, 0.99) for qm in (-1.0, -0.5, 0.5, 1.0, Q)]
    with Pool(4) as pool:
        for Q, qm in sets:
            ri = isco(1.0, Q, qm); rmax = 40.0
            radii = list(ri + (rmax - ri)*np.linspace(0.02, 1.0, 30)**2)
            for model in ('B', 'C'):
                if (Q, qm, model) in have: continue
                t0 = time.time()
                Ed = flux_grid(pool, 1.0, Q, qm, model, radii)
                D.append(dict(Q=Q, qm=qm, model=model, isco=ri, radii=radii, Edot=list(Ed)))
                json.dump(D, open(fn, 'w'))
                print(f'Q={Q} q/m={qm:+.2f} {model}: ISCO {ri:.4f}, Edot(ISCO+) {Ed[0]:.3e} .. Edot(40M) {Ed[-1]:.3e}  ({time.time() - t0:.0f} s)', flush=True)
    print('done', flush=True)
