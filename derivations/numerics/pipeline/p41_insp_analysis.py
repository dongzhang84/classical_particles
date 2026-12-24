"""Ch. 5: inspiral from a common initial orbital frequency M Omega_0 = 20^{-3/2} (the Schwarzschild orbit at 20M) to
r_ISCO + delta, for equations B and C; eps-scaled time and number of orbits (eps t, eps N).  Also delta sensitivity."""
import json, sys, numpy as np
from scipy.optimize import brentq
from p39_inspiral import Inspiral
from p16_circ_sources import orbit

Om0 = 20.0**-1.5

def r_of_Omega(M, Q, qm, Om, ri):
    return brentq(lambda r: orbit(M, Q, r, qm)[2] - Om, ri + 1e-6, 39.9)

def run(D, deltas=(0.05,)):
    out = []
    for d in D:
        ins = Inspiral(1.0, d['Q'], d['qm'], d['radii'], np.array(d['Edot']))
        try:
            r_in = r_of_Omega(1.0, d['Q'], d['qm'], Om0, d['isco'])
        except ValueError:
            r_in = None
        rec = dict(Q=d['Q'], qm=d['qm'], model=d['model'], isco=d['isco'], r_in=r_in)
        if r_in is not None:
            for delta in deltas:
                t, ph = ins.t_phi(r_in, d['isco'] + delta)
                rec[f't_{delta}'] = t; rec[f'N_{delta}'] = ph/(2*np.pi)
        out.append(rec)
    return out

if __name__ == '__main__':
    D = json.load(open('insp_grids.json'))
    res = run(D, (0.02, 0.05, 0.1))
    json.dump(res, open('insp_results.json', 'w'), indent=1)
    for r in res:
        if r['r_in'] is None:
            print(f"Q={r['Q']} q/m={r['qm']:+.2f} {r['model']}: Omega_0 not on the orbit family"); continue
        print(f"Q={r['Q']} q/m={r['qm']:+.2f} {r['model']}: r_in={r['r_in']:.3f} ISCO={r['isco']:.3f}  eps*t={r['t_0.05']:.5e}  eps*N={r['N_0.05']:.5e}"
              f"  (delta 0.02/0.1: N {r['N_0.02']/r['N_0.05'] - 1:+.1e}/{r['N_0.1']/r['N_0.05'] - 1:+.1e})")
