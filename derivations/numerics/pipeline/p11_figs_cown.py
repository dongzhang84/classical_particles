"""Figures 3 and 4 of Sec. 3.7 from the scan results (scan_Q*.json, p10_scan.py).
Fig. 3: convergence of the mode sum at M = 1, Q = 0.6, b = 7 (routes A and B).
Fig. 4: C_own from the mode sum vs the closed form (3.19) over b for Q/M = 0.3, 0.6, 0.9."""
import json, numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from p7_route_a import regularize
plt.rcParams.update({'font.size': 8.5, 'axes.spines.top': False, 'axes.spines.right': False,
                     'axes.edgecolor': '#888888', 'axes.labelcolor': '#222222', 'xtick.color': '#555555',
                     'ytick.color': '#555555', 'legend.frameon': False, 'mathtext.fontset': 'cm'})
blue, orange, aqua = '#257de0', '#f47230', '#00b894'
data = {Q: json.load(open(f'scan_Q{Q}.json')) for Q in ['0.3', '0.6', '0.9']}
# ---------------- Fig. 3 ----------------
rec = [p for p in data['0.6']['points'] if abs(p['b'] - 7) < 1e-9][0]
fig, axs = plt.subplots(1, 2, figsize=(7.2, 2.9), constrained_layout=True)
for rows, name, mk, col in [(rec['rowsA'], 'A: closed-form gauge', 'o', blue), (rec['rowsB'], 'B: Lorenz gauge', 's', orange)]:
    ls = np.array([r_['l'] for r_ in rows])
    for key, lab, ls_ in [('dN', r"$\delta N'$", '-'), ('dP', r"$\delta\Phi'$", '--')]:
        v = np.array([r_[key] for r_ in rows])
        Bp = regularize(v, ls)[1]
        sel = ls >= 2
        axs[0].loglog(ls[sel], np.abs(v[sel] - Bp), ls_, marker=mk, ms=2.8, color=col, lw=1.1,
                      label=f'{name}, {lab}', mfc='white' if key == 'dP' else col)
lr = np.arange(2, 31)
axs[0].loglog(lr, 6e-3/lr**2, ':', color='#888888', lw=1)
axs[0].text(2.3, 6e-3/2.3**2*0.35, r'$\propto\ell^{-2}$', fontsize=8, color='#666666')
axs[0].set_xlabel(r'$\ell$'); axs[0].set_ylabel(r'$|X_\ell-B|$')
axs[0].set_title('(a) regularized mode contributions', fontsize=8.5)
axs[0].legend(fontsize=6.5, loc='lower left')
from matplotlib.ticker import FixedLocator, FixedFormatter, NullFormatter
axs[0].xaxis.set_major_locator(FixedLocator([2, 5, 10, 20, 30])); axs[0].xaxis.set_major_formatter(FixedFormatter(['2', '5', '10', '20', '30']))
axs[0].xaxis.set_minor_formatter(NullFormatter()); axs[0].set_ylim(1e-9, 5e-3)
Ls = np.arange(14, 31)
axs[1].semilogy(Ls, np.abs(np.array(rec['partialA'])/rec['target'] - 1), 'o-', color=blue, ms=3, lw=1.1, label='A: closed-form gauge')
axs[1].semilogy(Ls, np.abs(np.array(rec['partialB'])/rec['target'] - 1), 's-', color=orange, ms=3, lw=1.1, mfc='white', label='B: Lorenz gauge')
axs[1].set_xlabel(r'highest mode $L$ used'); axs[1].set_ylabel(r'$|C_{\rm own}/C_{\rm own}^{(3.19)}-1|$')
axs[1].set_title(r'(b) $C_{\rm own}$ vs truncation (tail fitted)', fontsize=8.5)
axs[1].legend(fontsize=7)
fig.savefig('../latex/figures/static_modesum_convergence.pdf'); fig.savefig('../latex/figures/static_modesum_convergence.png', dpi=150)
# ---------------- Fig. 4 ----------------
def Cexact(Q, b, M=1.0):
    q = (M*b - Q*Q)/(Q*b*np.sqrt(1 - 2*M/b + Q*Q/b**2))
    return -M**2*b**2*q*(M*M - Q*Q)/(Q*(M*b - Q*Q)**3)
cols = {'0.3': blue, '0.6': orange, '0.9': aqua}
fig, axs = plt.subplots(2, 1, figsize=(6.0, 4.6), constrained_layout=True, sharex=True, gridspec_kw={'height_ratios': [2, 1]})
for Qs, d in data.items():
    Q = float(Qs); rp = 1 + np.sqrt(1 - Q*Q)
    bb = np.linspace(max(2.2, rp + 0.4), 15, 300)
    axs[0].plot(bb, [-Cexact(Q, x) for x in bb], color=cols[Qs], lw=1.4, label=rf'$Q/M={Qs}$, eq. (3.19)')
    pts = d['points']
    axs[0].plot([p['b'] for p in pts], [-p['CA'] for p in pts], 'o', color=cols[Qs], ms=5, mfc='white', mew=1.3)
    axs[0].plot([p['b'] for p in pts], [-p['CB'] for p in pts], 'x', color=cols[Qs], ms=5, mew=1.3)
    axs[1].semilogy([p['b'] for p in pts], [abs(p['CA']/p['target'] - 1) for p in pts], 'o-', color=cols[Qs], ms=4, mfc='white', lw=1)
    axs[1].semilogy([p['b'] for p in pts], [abs(p['CB']/p['target'] - 1) for p in pts], 'x--', color=cols[Qs], ms=4, lw=1)
axs[0].set_yscale('log')
axs[0].set_ylabel(r'$-C_{\rm own}$ (per unit $q$, $m$ from Bonnor)')
axs[0].plot([], [], 'o', color='#555555', mfc='white', label='mode sum, A (closed-form gauge)')
axs[0].plot([], [], 'x', color='#555555', label='mode sum, B (Lorenz gauge)')
axs[0].legend(fontsize=7)
axs[1].set_xlabel(r'particle position $b/M$'); axs[1].set_ylabel('relative difference')
fig.savefig('../latex/figures/static_cown_scan.pdf'); fig.savefig('../latex/figures/static_cown_scan.png', dpi=150)
print('figures written')
