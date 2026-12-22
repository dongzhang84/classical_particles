"""Figure for Sec. 3.7: radial profiles of the l = 2..5 RW-gauge fields h_tt, K, a_t of the static
configuration (M = 1, Q = 0.6, b = 7, m = 1).  Lines: numerical solution of the master equations
(double-precision version static_fast.py); circles: l-components of the BGR closed form."""
import numpy as np, warnings
warnings.filterwarnings('ignore')
from static_fast import StaticMode
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.size': 8.5, 'axes.spines.top': False, 'axes.spines.right': False,
                     'axes.edgecolor': '#888888', 'axes.labelcolor': '#222222', 'xtick.color': '#555555',
                     'ytick.color': '#555555', 'legend.frameon': False, 'mathtext.fontset': 'cm'})
col = {2: '#257de0', 3: '#f47230', 4: '#00b894', 5: '#f2a600'}
M, Q, b = 1, '0.6', 7
modes = {lv: StaticMode(M, Q, b, lv) for lv in [2, 3, 4, 5]}
rp = modes[2].rp
rin = np.linspace(rp + 0.01, b - 1e-6, 160); rout = np.linspace(b + 1e-6, 22, 200)
rref = [2.2, 3, 4, 5, 6, 8, 9.5, 12, 15, 19]
names = [('Htt', r'$h_{tt}^{(\ell)}(r)$'), ('K', r'$K^{(\ell)}(r)$'), ('at', r'$a_t^{(\ell)}(r)$')]
fig, axs = plt.subplots(1, 3, figsize=(7.2, 2.7), constrained_layout=True)
maxerr = 0
for lv, sm in modes.items():
    fin = [sm.fields(x) for x in rin]; fout = [sm.fields(x) for x in rout]
    refs = [(x, sm.reference(x)) for x in rref]
    for ax, (key, lab) in zip(axs, names):
        ax.plot(rin, [v[key] for v in fin], color=col[lv], lw=1.6)
        ax.plot(rout, [v[key] for v in fout], color=col[lv], lw=1.6, label=rf'$\ell={lv}$')
        ax.plot([x for x, _ in refs], [v[key] for _, v in refs], 'o', ms=3.8, mfc='white', mec=col[lv], mew=1.3, zorder=3)
        for x, v in refs:
            g = sm.fields(x)[key]; maxerr = max(maxerr, abs(g/v[key] - 1))
for ax, (key, lab) in zip(axs, names):
    ax.axvline(b, color='#999999', lw=0.8, ls='--')
    ax.axvspan(0, rp, color='#eeeeee', lw=0)
    ax.set_xlim(1.0, 22); ax.set_xlabel(r'$r/M$'); ax.set_title(lab, fontsize=9.5)
    yl = ax.get_ylim()
    ax.text(b + 0.3, yl[0] + 0.92*(yl[1] - yl[0]), r'$r=b$', fontsize=7.5, color='#555555')
axs[0].text(1.05, axs[0].get_ylim()[0] + 0.5*(axs[0].get_ylim()[1] - axs[0].get_ylim()[0]), r'$r<r_+$', fontsize=7.5, color='#777777', rotation=90)
axs[1].legend(loc='center right', fontsize=7.5, handlelength=1.4)
fig.savefig('../latex/figures/static_modes.pdf'); fig.savefig('../latex/figures/static_modes.png', dpi=150)
print('max relative difference at the circles:', f'{maxerr:.1e}')
