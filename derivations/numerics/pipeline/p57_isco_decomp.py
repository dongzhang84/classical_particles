"""Sec. 6.4.2: ISCO-shift decomposition.  At r_c, with cubic extrapolation of F0, F1, Fph1:
DeltaOmega/Omega = P alpha F0 + P beta F1 + P gamma Fph1 + kappa F0,  P = -(dln Omega_hat/dr)/w_r0^2'(r_c).
Prints LaTeX rows: (a) extrapolated forces, (b) the four contributions."""
import json, numpy as np
from scipy.optimize import brentq
from p45_isco_formula import coeffs
from ecc_core import ecc_orbit
D = json.load(open('isco_points.json'))
sets = [(0.0, 0.0)] + [(Q, qm) for Q in (0.3, 0.6, 0.9) for qm in (-0.5, 0.5, Q)]
rowsA, rowsB = [], []
for Q, qm in sets:
    lo = (3 + np.sqrt(9 - 8*Q*Q))/2 + 0.05
    rc = brentq(lambda y: coeffs(1.0, Q, qm, y)['wr2'], lo, 8.0)
    c = coeffs(1.0, Q, qm, rc); h = 1e-5
    dw = (coeffs(1.0, Q, qm, rc + h)['wr2'] - coeffs(1.0, Q, qm, rc - h)['wr2'])/(2*h)
    dl = (np.log(ecc_orbit(1.0, Q, rc + h, qm)['Om']) - np.log(ecc_orbit(1.0, Q, rc - h, qm)['Om']))/(2*h)
    P = -dl/dw
    for model in (('C',) if Q == 0 else ('B', 'C')):
        sel = sorted({d['r0']: d for d in D if d['Q'] == Q and d['qm'] == qm and d['model'] == model and d['r0'] < rc + 0.85}.values(), key=lambda d: d['r0'])
        x = np.array([d['r0'] for d in sel]) - rc
        ext = {k: np.polyval(np.polyfit(x, [d[k] for d in sel], 3), 0.0) for k in ('F0', 'F1', 'Fph1', 'S')}
        a0 = P*c['alpha']*ext['F0']; a1 = P*c['beta']*ext['F1']; ap = P*c['gamma']*ext['Fph1']; k0 = c['kappa']*ext['F0']
        tot = a0 + a1 + ap + k0
        lab = f'{Q:.1f} & {qm:+.1f} & {model}'
        rowsA.append(f"{lab} & {ext['F0']:+.4e} & {ext['F1']:+.4e} & {ext['Fph1']:+.4e} & {ext['S']:+.4e} & {-ext['S']/dw:+.3f}\\\\")
        rowsB.append(f"{lab} & {a0:+.4f} & {a1:+.4f} & {ap:+.4f} & {k0:+.4f} & {tot:.4f}\\\\")
        print(lab, f"P={P:.2f} alpha={c['alpha']:.4f} beta={c['beta']:.4f} gamma={c['gamma']:.5f} kappa={c['kappa']:.3f} | a0 {a0:+.4f} a1 {a1:+.4f} aph {ap:+.4f} kF0 {k0:+.4f} tot {tot:.4f}")
open('../latex/isco_forces_table.tex', 'w').write('\n'.join(rowsA) + '\n')
open('../latex/isco_decomp_table.tex', 'w').write('\n'.join(rowsB) + '\n')
