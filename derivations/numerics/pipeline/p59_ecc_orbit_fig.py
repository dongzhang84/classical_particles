"""Eccentric inspiral illustration, equations B and C: exact charged eccentric geodesic of RN with fixed e, semi-latus
rectum p(t) shrinking at the adiabatic circular-orbit rate of Sec. 5 (dp/dt = -eps Edot/(dE/dr) at r = p), stopped at
the separatrix (third root of the radial potential meets r_min).  Usage: p59_ecc_orbit_fig.py Q qm eps e p0 [out]"""
import sys, json, numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.optimize import fsolve
from scipy.integrate import solve_ivp
from p39_inspiral import Inspiral
from ecc_core import ecc_orbit
plt.rcParams.update({'font.size': 8.5, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.edgecolor': '#888888',
                     'xtick.color': '#444444', 'ytick.color': '#444444', 'mathtext.fontset': 'cm'})
BLUE, ORANGE, GRAY = '#257de0', '#f47230', '#888888'
Q, k, eps, e, p0 = [float(x) for x in sys.argv[1:6]]
out = sys.argv[6] if len(sys.argv) > 6 else '../latex/figures/ecc_inspiral'
M = 1.0
f = lambda r: 1 - 2*M/r + Q*Q/r**2
def R(r, E, L):          # (dr/dtau)^2
    return (E - k*Q/r)**2 - f(r)*(1 + L*L/r**2)
def EL(p, guess):
    rmin, rmax = p/(1 + e), p/(1 - e)
    sol, info, ier, msg = fsolve(lambda v: [R(rmin, *v), R(rmax, *v)], guess, full_output=True, xtol=1e-13)
    return sol, ier == 1
def third_root(E, L):
    # r^4 R = (E r - kQ)^2 r^2 - (r^2 - 2 M r + Q^2)(r^2 + L^2)
    c4 = E*E - 1; c3 = -2*E*k*Q + 2*M; c2 = k*k*Q*Q - Q*Q - L*L; c1 = 2*M*L*L; c0 = -Q*Q*L*L
    rt = np.roots([c4, c3, c2, c1, c0]); rt = np.sort(rt[np.abs(rt.imag) < 1e-9].real)
    return rt
grids = json.load(open('insp_grids.json'))
fig, axs = plt.subplots(1, 2, figsize=(7.2, 3.7), constrained_layout=True)
for ax, model, col, name in ((axs[0], 'B', ORANGE, 'equation B (EM only)'), (axs[1], 'C', BLUE, 'equation C (fully coupled)')):
    g = [g for g in grids if g['Q'] == Q and g['qm'] == k and g['model'] == model][0]
    ins = Inspiral(M, Q, k, g['radii'], np.array(g['Edot']))
    o = ecc_orbit(M, Q, p0, k); guess = [o['E'], o['L']]
    (E0, L0), ok = EL(p0, guess)
    print(model, 'initial E, L', E0, L0, ok, 'roots', third_root(E0, L0), 'rmin, rmax', p0/(1 + e), p0/(1 - e))
    state = {'guess': [E0, L0]}
    def rates(p, psi):
        (E, L), ok = EL(p, state['guess']); state['guess'] = [E, L]
        r = p/(1 + e*np.cos(psi))
        Rr = max(R(r, E, L), 0.0)
        s = np.sin(psi)
        if abs(s) < 1e-6:     # turning point: use the limit via a symmetric offset
            d = 1e-4; r1 = p/(1 + e*np.cos(psi + d)); Rr1 = max(R(r1, E, L), 0.0)
            psidot = np.sqrt(Rr1)*(1 + e*np.cos(psi + d))**2/(p*e*abs(np.sin(psi + d)))
        else:
            psidot = np.sqrt(Rr)*(1 + e*np.cos(psi))**2/(p*e*abs(s))
        tdot = (E - k*Q/r)/f(r); phidot = L/r**2
        return psidot/tdot, phidot/tdot, E, L
    def rhs(t, y):
        p, psi, ph = y
        dpsi, dphi, E, L = rates(p, psi)
        return [-eps/ins.dtdr(p), dpsi, dphi]
    def sep(t, y):
        p = y[0]; (E, L), ok = EL(p, state['guess'])
        rt = third_root(E, L); rmin = p/(1 + e)
        inner = rt[rt < rmin - 1e-9]
        return (rmin - inner.max()) - 0.15 if len(inner) else 1.0
    sep.terminal = True
    def low(t, y): return y[0] - (ins.ri + 0.3)
    low.terminal = True
    sol = solve_ivp(rhs, (0, 1e6), [p0, 0.0, 0.0], events=[sep, low], max_step=1.0, rtol=1e-9, atol=1e-11, dense_output=True)
    tt = np.linspace(0, sol.t[-1], 120000); p, psi, ph = sol.sol(tt)
    r = p/(1 + e*np.cos(psi))
    ax.plot(r*np.cos(ph), r*np.sin(ph), color=col, lw=0.55)
    th = np.linspace(0, 2*np.pi, 300); rc = ins.ri
    ax.plot(rc*np.cos(th), rc*np.sin(th), ':', color=GRAY, lw=0.8)
    ax.plot(0, 0, 'o', color='#222222', ms=4)
    nrad = psi[-1]/(2*np.pi); norb = ph[-1]/(2*np.pi)
    ax.set_title(f'{name}\n{norb:.0f} orbits, $p$: {p0:.0f}M $\\to$ {p[-1]:.1f}M', fontsize=8.5)
    lim = 1.05*p0/(1 - e)
    ax.set_xlim(-lim, lim); ax.set_ylim(-lim, lim); ax.set_aspect('equal')
    ax.set_xlabel(r'$x/M$'); ax.set_ylabel(r'$y/M$')
    print(model, f'orbits {norb:.1f}, radial periods {nrad:.1f}, p_end {p[-1]:.3f}, t {sol.t[-1]:.0f}')
fig.savefig(out + '.pdf'); fig.savefig(out + '.png', dpi=150)
print('written', out)
