"""Sec. 6 check: periastron advance from the O(e) data, Schwarzschild, compared with Damour's PN expansion of rho(x):
  1/K^2 = 1 - 6x + nu rho(x),  x = (M_tot Omega)^{2/3},  rho = 14 x^2 + (397/2 - 123 pi^2/16) x^3 + O(x^4 ln x).
From our data at r0: Omega = Omega0 (1 + eps kappa F0), w_r^2 = w_r0^2 + eps S, u^t_bg = u^t_0 + eps dut_bg,
Omega_r = w_r/u^t_bg; at fixed Omega (radius shifted by dr = -eps kappa F0 Omega0/Omega0'),
rho = d(1/K^2)/d eps|_Omega + 4 x0  (the 4 x0: x uses M_tot = M (1 + eps))."""
import json, sys, numpy as np
from p45_isco_formula import coeffs
from ecc_core import ecc_orbit
from circ_force import dut_from

def rho(d):
    M, Q, qm, r0 = d['M'], d['Q'], d['qm'], d['r0']
    o = ecc_orbit(M, Q, r0, qm); c = coeffs(M, Q, qm, r0)
    _, dr_bg = dut_from(M, Q, r0, qm, d['F0'], 0.0)
    # u^t_bg shift at fixed r0: background normalization with the SF-corrected Omega
    dut_bg_val = dut_from(M, Q, r0, qm, d['F0'], 0.0)[0]   # this is du^t at fixed Omega (with huu = 0)
    invK2 = lambda wr2, ut, Om: wr2/(ut*ut*Om*Om)
    # everything at fixed Omega: u^t_bg(Omega) shift = dut_bg_val; w_r^2 shift at fixed Omega = S - (dw_r0^2/dr) dr_Om
    h = 1e-4
    wr2f = lambda x: coeffs(M, Q, qm, x)['wr2']
    dwr2 = (wr2f(r0 + h) - wr2f(r0 - h))/(2*h)
    Omf = lambda x: ecc_orbit(M, Q, x, qm)['Om']
    dOm = (Omf(r0 + h) - Omf(r0 - h))/(2*h)
    dr_Om = -c['kappa']*d['F0']*o['Om']/dOm          # radius change that restores Omega
    dwr2_Om = d['S'] + dwr2*dr_Om
    k0 = invK2(c['wr2'], o['ut'], o['Om'])
    dk = k0*(dwr2_Om/c['wr2'] - 2*dut_bg_val/o['ut'])
    x0 = (M*o['Om'])**(2/3)
    return k0, 1 - 6*x0, dk + 4*x0, x0

if __name__ == '__main__':
    data = json.load(open('isco_points.json'))
    for d in data:
        if d['Q'] == 0 and d['qm'] == 0:
            k0, k0chk, rh, x = rho(d)
            pn = 14*x*x + (397/2 - 123*np.pi**2/16)*x**3
            print(f"r0 = {d['r0']}: 1/K0^2 = {k0:.10f} (1-6x = {k0chk:.10f}); rho = {rh:.6e}, PN (2 terms) {pn:.6e}, ratio {rh/pn:.4f}")
