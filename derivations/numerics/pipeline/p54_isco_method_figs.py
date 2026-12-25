"""Sec. 6.2 figures: (1) isco_conv: j-mode convergence of the O(e) parts (conservative -> constant B,
dissipative -> exponential decay), Schwarzschild r0 = 6.3M and Q/M = 0.6, q/m = 0.5 (eq. C) at r0 = r_c + 0.2M;
(2) isco_extrap: S(r0) and its polynomial extrapolation to the test ISCO r_c."""
import json, sys, numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.optimize import brentq
from p45_isco_formula import coeffs
import p28_redshift_total as P
plt.rcParams.update({'font.size': 8.5, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.edgecolor': '#888888',
                     'xtick.color': '#444444', 'ytick.color': '#444444', 'mathtext.fontset': 'cm'})
BLUE, ORANGE, GRAY, GREEN, PURPLE = '#257de0', '#f47230', '#888888', '#2a9d5c', '#8a5cc2'
what = sys.argv[1:] or ['conv', 'extrap']

if 'conv' in what:
    fig, axs = plt.subplots(1, 2, figsize=(7.0, 2.8), sharey=True, constrained_layout=True)
    for ax, fn, title in ((axs[0], 'ecc_modes_C_Q0.0_r6.3_q0.0.json', r'Schwarzschild, $r_0=6.3M$'),
                          (axs[1], 'ecc_modes_C_Q0.6_r5.6094_q0.5.json', r'$Q/M=0.6$, $q/m=0.5$, eq. C, $r_0=r_c+0.2M$')):
        d = json.load(open(fn))
        for key, p, col, ls, lab in (('Fr', 1, BLUE, '-', r'$F^r_c$ (conservative)'), ('Fph', 2, GREEN, '-', r'$F_{\phi,s}$ (conservative)'),
                                     ('Fr', 2, ORANGE, '--', r'$F^r_s$ (dissipative)'), ('Fph', 1, PURPLE, '--', r'$F_{\phi,c}$ (dissipative)')):
            v = {int(j): 0.5*(x['+'] + x['-']) for j, x in d[key][p].items()}
            jm = max(v)
            R, B, coef = P.regularize(v, jm, jm - 14, 3)
            if ls == '--':
                B = 0.0          # dissipative parts are not regularized (B = 0)
            js = np.arange(2, jm + 1)
            y = np.array([abs(v[j] - B) for j in js])
            ax.semilogy(js, np.maximum(y, 1e-17), ls, color=col, lw=1.5, label=lab)
        ax.set_title(title, fontsize=8.5)
        ax.set_xlabel(r'$j$')
    axs[0].set_ylabel(r'$|F_j-B|$')
    axs[0].legend(fontsize=7, frameon=False, loc='center right', bbox_to_anchor=(1.0, 0.55))
    fig.savefig('../latex/figures/isco_conv.pdf'); fig.savefig('../latex/figures/isco_conv.png', dpi=150)
    print('conv written')

if 'extrap' in what:
    data = json.load(open('isco_points.json'))
    def pts(Q, qm, model, rmax=None):
        sel = {d['r0']: d for d in data if d['Q'] == Q and d['qm'] == qm and d['model'] == model and (rmax is None or d['r0'] <= rmax)}
        r = np.array(sorted(sel)); return r, np.array([sel[x]['S'] for x in r])
    fig, axs = plt.subplots(1, 2, figsize=(7.0, 2.8), constrained_layout=True)
    # (a) Schwarzschild
    ax = axs[0]
    r, S = pts(0.0, 0.0, 'C', 8.0); rc = 6.0
    x = r - rc
    xs = np.linspace(0, x.max(), 200)
    for dg, col, ls in ((2, GRAY, ':'), (3, BLUE, '-')):
        c = np.polyfit(x, S, dg); ax.plot(xs, 1e3*np.polyval(c, xs), ls, color=col, lw=1.2, label=f'degree {dg} fit')
    ax.plot(x, 1e3*S, 'o', color=BLUE, ms=4.5, markeredgecolor='white', markeredgewidth=0.6, label='computed')
    ax.axvline(0, color=GRAY, lw=0.8)
    ax.set_xlabel(r'$(r_0-r_c)/M$'); ax.set_ylabel(r'$10^3\,S$')
    ax.set_title(r'Schwarzschild ($r_c=6M$)', fontsize=8.5)
    ax.legend(fontsize=7, frameon=False, loc='lower right')
    # (b) charged, B and C
    ax = axs[1]
    Q, qm = 0.6, 0.5
    rc = brentq(lambda y: coeffs(1.0, Q, qm, y)['wr2'], 4.0, 8.0)
    for model, col, lab in (('C', BLUE, 'equation C'), ('B', ORANGE, 'equation B')):
        r, S = pts(Q, qm, model); x = r - rc; xs = np.linspace(0, x.max(), 200)
        c = np.polyfit(x, S, 3)
        ax.plot(xs, 1e3*np.polyval(c, xs), '-', color=col, lw=1.2)
        ax.plot(x, 1e3*S, 'o', color=col, ms=4.5, markeredgecolor='white', markeredgewidth=0.6, label=lab)
    ax.axvline(0, color=GRAY, lw=0.8); ax.axhline(0, color=GRAY, lw=0.5, ls=':')
    ax.set_xlabel(r'$(r_0-r_c)/M$'); ax.set_ylabel(r'$10^3\,S$')
    ax.set_title(rf'$Q/M={Q}$, $q/m={qm}$ ($r_c={rc:.4f}M$)', fontsize=8.5)
    ax.legend(fontsize=7, frameon=False, loc='lower right')
    fig.savefig('../latex/figures/isco_extrap.pdf'); fig.savefig('../latex/figures/isco_extrap.png', dpi=150)
    print('extrap written')
