"""Sec. 6.4 figure: a slightly eccentric orbit precessing and spiralling in near the ISCO, equations B and C.
Precession: Omega_phi and Omega_r with the O(eps) conservative self-force of Sec. 6 (S(r0), F0(r0) interpolated by cubic
fits through the computed radii r_c + 0.05 ... 0.8).  Inward drift: the adiabatic circular-orbit flux of Sec. 5
(dr0/dt = -eps Edot/(dE/dr), grids from insp_grids.json).  The eccentricity is held fixed (its radiative evolution
is O(e^2) in the fluxes and was not computed); the O(e) orbit shape is r = r0 (1 - e cos psi), phi = phi_mean + e dphi_s sin psi.
Usage: p58_ecc_inspiral_fig.py Q qm eps e"""
import sys, json, numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from p45_isco_formula import coeffs
from ecc_core import ecc_orbit
from circ_force import dut_from
from p39_inspiral import Inspiral
plt.rcParams.update({'font.size': 8.5, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.edgecolor': '#888888',
                     'xtick.color': '#444444', 'ytick.color': '#444444', 'mathtext.fontset': 'cm'})
BLUE, ORANGE, GRAY = '#257de0', '#f47230', '#888888'
Q, qm, eps, e = [float(x) for x in sys.argv[1:5]] if len(sys.argv) > 4 else (0.6, 0.5, 0.1, 0.05)
M = 1.0
rc = brentq(lambda y: coeffs(M, Q, qm, y)['wr2'], (3 + np.sqrt(9 - 8*Q*Q))/2 + 0.05, 8.0)
import os
pts = json.load(open('isco_points.json')) + (json.load(open('isco_far_points.json')) if os.path.exists('isco_far_points.json') else [])
grids = json.load(open('insp_grids.json'))
from scipy.interpolate import CubicSpline

def model_funcs(model):
    sel = sorted({d['r0']: d for d in pts if d['Q'] == Q and d['qm'] == qm and d['model'] == model}.values(), key=lambda d: d['r0'])
    x = np.array([d['r0'] for d in sel]) - rc
    splS = CubicSpline(x, [d['S'] for d in sel]); splF = CubicSpline(x, [d['F0'] for d in sel])
    g = [g for g in grids if g['Q'] == Q and g['qm'] == qm and g['model'] == model][0]
    ins = Inspiral(M, Q, qm, g['radii'], np.array(g['Edot']))
    def freqs_exact(r0):
        c = coeffs(M, Q, qm, r0); o = ecc_orbit(M, Q, r0, qm)
        F0 = float(splF(r0 - rc)); S = float(splS(r0 - rc))
        Om = c['Om']*(1 + eps*c['kappa']*F0)
        wr2 = c['wr2'] + eps*S
        dut = dut_from(M, Q, r0, qm, F0, 0.0)[0]          # background-normalized u^t shift at fixed Omega
        ut = o['ut'] + eps*dut
        return Om, np.sqrt(max(wr2, 1e-14))/ut, o['dphi_s'], np.sqrt(max(c["wr2"], 1e-14))/o["ut"], -eps/ins.dtdr(r0)
    # tabulate once on a fine grid, interpolate in the ODE
    rg = np.linspace(x.min() + rc, x.max() + rc, 400)
    tab = np.array([freqs_exact(r) for r in rg])
    def freqs(r0):
        return [np.interp(r0, rg, tab[:, k]) for k in range(5)]
    return freqs, ins, (x.min() + rc, x.max() + rc)

fig, axs = plt.subplots(1, 2, figsize=(7.0, 3.6), constrained_layout=True)
R_START = float(os.environ.get('R_START', '0')) or None
info = {}
for ax, model, col, name in ((axs[0], 'B', ORANGE, 'equation B (EM only)'), (axs[1], 'C', BLUE, 'equation C (fully coupled)')):
    freqs, ins, (rlo, rhi) = model_funcs(model)
    r_start, r_end = (min(R_START, rhi) if R_START else rhi), rlo
    def rhs(t, y):
        r0, psi, ph = y
        Om, Omr, dphis, _, drdt = freqs(r0)
        return [drdt, Omr, Om]
    stop = lambda t, y: y[0] - r_end
    stop.terminal = True
    sol = solve_ivp(rhs, (0, 1e7), [r_start, 0.0, 0.0], events=stop, max_step=5.0, rtol=1e-9, atol=1e-11, dense_output=True)
    T = sol.t[-1]; tt = np.linspace(0, T, 200000)
    r0, psi, ph = sol.sol(tt)
    dphis = np.array([freqs(r)[2] for r in r0[::200]]); dphis = np.interp(np.arange(len(r0)), np.arange(len(r0))[::200], dphis)
    r = r0/(1 + e*np.cos(psi)); phi = ph + e*dphis*np.sin(psi)      # r0 = semi-latus rectum
    ax.plot(r*np.cos(phi), r*np.sin(phi), color=col, lw=0.6)
    # periapsis markers (psi = 2 pi k)
    k = np.arange(0, int(psi[-1]/(2*np.pi)) + 1)
    tk = np.interp(2*np.pi*k, psi, tt)
    r0k, psik, phk = sol.sol(tk)
    rk = r0k/(1 + e); phik = phk
    ax.plot(rk*np.cos(phik), rk*np.sin(phik), 'o', color='#222222', ms=3)
    th = np.linspace(0, 2*np.pi, 300)
    ax.plot(rc*np.cos(th), rc*np.sin(th), ':', color=GRAY, lw=0.8)
    norb = ph[-1]/(2*np.pi); nrad = psi[-1]/(2*np.pi)
    adv = (ph[-1] - psi[-1])/max(nrad, 1e-9)            # mean periapsis advance per radial period
    info[model] = (norb, nrad, adv*180/np.pi, T)
    ax.set_title(f'{name}: {norb:.1f} orbits, {nrad:.1f} radial periods', fontsize=8.5)
    ax.set_aspect('equal'); ax.set_xlabel(r'$x/M$'); ax.set_ylabel(r'$y/M$')
    lim = 1.15*r_start
    ax.set_xlim(-lim, lim); ax.set_ylim(-lim, lim)
out = os.environ.get('FIG_OUT', '../latex/figures/isco_ecc_inspiral')
fig.savefig(out + '.pdf'); fig.savefig(out + '.png', dpi=150)
print(f'Q={Q} q/m={qm} eps={eps} e={e} r_c={rc:.4f}')
for m, (no, nr, adv, T) in info.items():
    print(f'  {m}: {no:.2f} orbits, {nr:.2f} radial periods, mean periapsis advance {adv:.1f} deg per radial period, t = {T:.0f} M')
