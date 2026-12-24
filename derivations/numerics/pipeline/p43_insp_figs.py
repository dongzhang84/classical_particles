"""Ch. 5 figures.  (1) spirals of equations B and C (eps = 0.1); (2) both bodies in the centre-of-mass frame (C: the
hole circles the centre of mass on a radius ~ eps r0, which equation B ignores); (3) quadrupole waveforms h ~ (M Omega)^{2/3}
cos 2 phi along the B and C trajectories; (4) eps*N for B and C over the parameter grid."""
import json, sys, numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.optimize import brentq
from p39_inspiral import Inspiral
from p42_bo_reproduce import phase_track
from p16_circ_sources import orbit
plt.rcParams.update({'font.size': 8.5, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.edgecolor': '#888888',
                     'axes.labelcolor': '#222222', 'xtick.color': '#555555', 'ytick.color': '#555555', 'legend.frameon': False,
                     'mathtext.fontset': 'cm'})
BLUE, ORANGE, GRAY = '#257de0', '#f47230', '#888888'
D = json.load(open('insp_grids.json'))
grid = {(d['Q'], d['qm'], d['model']): d for d in D}

def track(Q, qm, model, Om_start, eps, n=6000):
    d = grid[(Q, qm, model)]
    ins = Inspiral(1.0, Q, qm, d['radii'], np.array(d['Edot']))
    r_in = brentq(lambda r: orbit(1.0, Q, r, qm)[2] - Om_start, ins.ri + 1e-6, 39.9)
    rs = np.linspace(r_in, ins.ri + 0.05, n)
    ts, ps = phase_track(ins, r_in, ins.ri + 0.05, n)
    Om = np.array([orbit(1.0, Q, r, qm)[2] for r in rs])
    return rs, ts/eps, ps/eps, Om

if __name__ == '__main__':
    Q, qm, eps = float(sys.argv[1]), float(sys.argv[2]), 0.1
    Om_start = 12.0**-1.5
    T = {m: track(Q, qm, m, Om_start, eps) for m in ('B', 'C')}
    # (1) spirals
    fig, axs = plt.subplots(1, 2, figsize=(7.0, 3.5), constrained_layout=True)
    for ax, m, col, name in ((axs[0], 'B', ORANGE, 'equation B (EM only)'), (axs[1], 'C', BLUE, 'equation C (fully coupled)')):
        rs, ts, ps, Om = T[m]
        ax.plot(rs*np.cos(ps), rs*np.sin(ps), color=col, lw=0.6)
        th = np.linspace(0, 2*np.pi, 200); ri = grid[(Q, qm, m)]['isco']
        ax.plot(ri*np.cos(th), ri*np.sin(th), ':', color=GRAY, lw=0.8)
        ax.set_aspect('equal'); ax.set_title(f'{name}: {ps[-1]/(2*np.pi):.0f} orbits', fontsize=9)
        ax.set_xlabel(r'$x/M$'); ax.set_ylabel(r'$y/M$')
    fig.savefig('../latex/figures/insp_spirals.pdf'); fig.savefig('../latex/figures/insp_spirals.png', dpi=150)
    # (2) both bodies: equation C in the centre-of-mass frame (the hole moves), equation B (the hole is fixed)
    fig, axs = plt.subplots(1, 2, figsize=(7.0, 3.5), constrained_layout=True)
    for ax, m, col in ((axs[0], 'C', BLUE), (axs[1], 'B', ORANGE)):
        rs, ts, ps, Om = T[m]
        k = int(np.searchsorted(ps, ps[-1] - 3*2*np.pi))      # last three orbits
        xp, yp = rs*np.cos(ps), rs*np.sin(ps)
        if m == 'C':
            E = np.array([orbit(1.0, Q, r, qm)[0]*(1 - 2/r + Q*Q/r/r) + qm*Q/r for r in rs])
            w = eps*E/(1 + eps*E)                            # Newtonian centre of mass: M x_BH + m E x_p = 0
            ax.plot((1 - w[k:])*xp[k:], (1 - w[k:])*yp[k:], color=col, lw=0.8, label='small body')
            ax.plot(-w[k:]*xp[k:], -w[k:]*yp[k:], color='#222222', lw=1.3, label='large black hole')
            ax.set_title('equation C: both bodies orbit the centre of mass', fontsize=8.5)
        else:
            ax.plot(xp[k:], yp[k:], color=col, lw=0.8, label='small body')
            ax.plot(0, 0, 'o', color='#222222', ms=4, label='large black hole (fixed)')
            ax.set_title('equation B: the hole is held fixed', fontsize=8.5)
        ax.plot(0, 0, '+', color=GRAY); ax.set_aspect('equal')
        ax.set_xlim(-6, 6); ax.set_ylim(-6, 6)
        ax.legend(fontsize=7, loc='lower left', bbox_to_anchor=(0.0, 1.06), ncol=2)
        ax.set_xlabel(r'$x/M$'); ax.set_ylabel(r'$y/M$')
    fig.savefig('../latex/figures/insp_com.pdf'); fig.savefig('../latex/figures/insp_com.png', dpi=150)
    # (3) quadrupole waveforms
    fig, ax = plt.subplots(figsize=(7.0, 2.4), constrained_layout=True)
    for m, col in (('C', BLUE), ('B', ORANGE)):
        rs, ts, ps, Om = T[m]
        ax.plot(ts, Om**(2/3)*np.cos(2*ps), color=col, lw=0.5, label=f'trajectory of equation {m}')
    ax.set_xlabel(r'$t/M$'); ax.set_ylabel(r'$\propto h_+$'); ax.legend(fontsize=7, loc='upper left')
    ax.set_xlim(0, min(T['B'][1][-1], T['C'][1][-1])*1.05)
    fig.savefig('../latex/figures/insp_waveform.pdf'); fig.savefig('../latex/figures/insp_waveform.png', dpi=150)
    print('figures written', {m: (T[m][2][-1]/(2*np.pi), T[m][1][-1]) for m in T})
