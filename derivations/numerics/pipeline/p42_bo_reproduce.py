"""Sec. 5.4: reproduce Burton-Osburn 2020 (Fig. smallCharge): dephasing of a charged inspiral relative to the
neutral (Schwarzschild) one, both starting at the same orbital frequency (Schwarzschild orbit at 20M), phase difference
at the time t_max when the faster one reaches r_ISCO + delta.  Equation C.  Fit Delta phi = c eps^-1 kappa^2:
  -q/m = Q/M = kappa: 930;  Q = 0, q/m = kappa: 240;  q = 0, Q/M = kappa: 200;  q/m = Q/M = kappa: -55.
Writes bo_grids.json and prints c for kappa = 0.01, 0.02."""
import json, os, time, numpy as np
from multiprocessing import Pool
from scipy.integrate import quad
from scipy.optimize import brentq
from p20_flux_compare import isco
from p39_inspiral import flux_grid, Inspiral
from p16_circ_sources import orbit

Om0 = 20.0**-1.5
def phase_track(ins, r_in, r_end, n=4000):
    """t(r), phi(r) on a fine r grid (eps = 1)."""
    rs = np.linspace(r_in, r_end, n)
    ts = [0.0]; ps = [0.0]
    for a, b in zip(rs[:-1], rs[1:]):
        ts.append(ts[-1] + quad(ins.dtdr, b, a, epsrel=1e-12)[0])
        ps.append(ps[-1] + quad(lambda r: ins.Omega(r)*ins.dtdr(r), b, a, epsrel=1e-12)[0])
    return np.array(ts), np.array(ps)

def dephase(insA, insB, delta=0.05):
    """phase(A) - phase(B) at the time the faster one reaches ISCO + delta, eps = 1 (multiply by 1/eps)."""
    out = []
    tr = {}
    for k, ins in (('A', insA), ('B', insB)):
        r_in = brentq(lambda r: orbit(1.0, ins.Q, r, ins.qm)[2] - Om0, ins.ri + 1e-6, 39.9)
        tr[k] = phase_track(ins, r_in, ins.ri + delta)
    tmax = min(tr['A'][0][-1], tr['B'][0][-1])
    ph = {k: np.interp(tmax, tr[k][0], tr[k][1]) for k in tr}
    return ph['A'] - ph['B'], tmax

if __name__ == '__main__':
    fn = 'bo_grids.json'
    G = json.load(open(fn)) if os.path.exists(fn) else []
    have = {(g['Q'], g['qm']) for g in G}
    cases = {'-q/m = Q/M': lambda k: (k, -k), 'Q = 0': lambda k: (0.0, k), 'q = 0': lambda k: (k, 0.0), 'q/m = Q/M': lambda k: (k, k)}
    sets = [(0.0, 0.0)] + [cases[c](k) for k in (0.005, 0.01, 0.02) for c in cases]
    with Pool(4) as pool:
        for Q, qm in sets:
            if (Q, qm) in have: continue
            t0 = time.time()
            ri = isco(1.0, Q, qm)
            radii = list(ri + (40.0 - ri)*np.linspace(0.02, 1.0, 30)**2)
            Ed = flux_grid(pool, 1.0, Q, qm, 'C', radii)
            G.append(dict(Q=Q, qm=qm, isco=ri, radii=radii, Edot=list(Ed))); json.dump(G, open(fn, 'w'))
            print(f'grid Q={Q} q/m={qm}: done ({time.time() - t0:.0f} s)', flush=True)
    ins = {(g['Q'], g['qm']): Inspiral(1.0, g['Q'], g['qm'], g['radii'], np.array(g['Edot'])) for g in G}
    ref = {'-q/m = Q/M': 930, 'Q = 0': 240, 'q = 0': 200, 'q/m = Q/M': -55}
    for c, f in cases.items():
        for k in (0.005, 0.01, 0.02):
            dph, tmax = dephase(ins[f(k)], ins[(0.0, 0.0)])
            print(f'{c:12s} kappa={k}: Delta phi * eps = {dph:+.5e}  ->  c = {dph/k**2:+.1f}   (Burton-Osburn {ref[c]:+d})', flush=True)
    print('done', flush=True)
