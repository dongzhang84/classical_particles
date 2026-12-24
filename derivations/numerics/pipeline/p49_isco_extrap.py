"""Sec. 6: ISCO shift from the O(e) data at several radii (isco_points.json).
w_r^2(r0) = w_r0^2(r0) + eps S(r0); r_isco = r_c + eps dr, dr = -S(r_c)/w_r0^2'(r_c);
Delta Omega/Omega = (dln Omega0/dr) dr + kappa F0 (all at r_c).  S, F0 extrapolated to r_c by polynomial fits in r0."""
import sys, json, numpy as np
from scipy.optimize import brentq
from p45_isco_formula import coeffs
from ecc_core import ecc_orbit

def isco_shift(M, Q, qm, model, deg=2, data=None, verbose=True):
    data = data or json.load(open('isco_points.json'))
    pts = sorted({d['r0']: d for d in data if d['Q'] == Q and d['qm'] == qm and d['model'] == model}.values(),
                 key=lambda d: d['r0'])
    r = np.array([d['r0'] for d in pts]); S = np.array([d['S'] for d in pts]); F0 = np.array([d['F0'] for d in pts])
    wr2 = lambda x: coeffs(M, Q, qm, x)['wr2']
    lo = min(r) - 1.0
    rc = brentq(wr2, lo, min(r) - 1e-6)
    h = 1e-5
    dwr2 = (wr2(rc + h) - wr2(rc - h))/(2*h)
    Om = lambda x: ecc_orbit(M, Q, x, qm)['Om']
    dlnOm = (np.log(Om(rc + h)) - np.log(Om(rc - h)))/(2*h)
    kap = coeffs(M, Q, qm, rc)['kappa']
    out = []
    for dg in sorted({deg, deg - 1, deg + 1} & set(range(1, len(r)))):
        Sc = np.polyval(np.polyfit(r - rc, S, dg), 0.0); Fc = np.polyval(np.polyfit(r - rc, F0, dg), 0.0)
        dr = -Sc/dwr2
        out.append((dg, dr, dlnOm*dr + kap*Fc, Sc, Fc))
    if verbose:
        print(f'{model} Q={Q} q/m={qm}: r_isco(test) = {rc:.8f}, radii {list(r)}')
        for dg, dr, dO, Sc, Fc in out:
            print(f'   fit degree {dg}: S(r_c) = {Sc:.6e}, F0(r_c) = {Fc:.6e}  ->  Delta r = {dr:.5f}, Delta Omega/Omega = {dO:.5f}')
    return rc, out

if __name__ == '__main__':
    M, Q, qm = [float(x) for x in sys.argv[1:4]]
    model = sys.argv[4] if len(sys.argv) > 4 else 'C'
    isco_shift(M, Q, qm, model)
