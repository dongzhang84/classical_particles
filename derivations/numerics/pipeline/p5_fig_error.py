"""Figure for Sec. 3.7: accuracy of the mode-by-mode solution (M = 1, Q = 0.6, b = 7).
Left: relative difference from the closed form vs r, l = 2..5, R = 200b (double precision).
Right: relative difference at r = 9 vs the outer starting radius R, with the estimate
(M/R)(b/R)^(2l+1) (r/b)^(2l+1) (dashed); flattening at ~1e-14 is the double-precision floor."""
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
def err(sm, x):
    g, rf = sm.fields(x), sm.reference(x)
    return max(abs(g[k]/rf[k] - 1) for k in g)
fig, axs = plt.subplots(1, 2, figsize=(7.2, 3.0), constrained_layout=True)
rs = [2.0, 2.5, 3, 4, 5, 6, 6.5, 7.5, 8, 9, 11, 13, 16, 20, 26, 32]
for lv in [2, 3, 4, 5]:
    sm = StaticMode(M, Q, b, lv, Rfac=200)
    axs[0].semilogy(rs, [err(sm, x) for x in rs], 'o-', color=col[lv], lw=1.4, ms=3, label=rf'$\ell={lv}$')
axs[0].axvline(b, color='#999999', lw=0.8, ls='--')
axs[0].set_ylim(1e-17, 1e-9)
axs[0].set_xlabel(r'$r/M$'); axs[0].set_ylabel('relative difference')
axs[0].set_title(r'(a) vs radius, $R=200b$', fontsize=8.5)
axs[0].legend(fontsize=7.5, ncol=2, loc='upper left')
Rf = [3, 4, 6, 8, 12, 16, 24, 32, 48, 64]
rr = 9.0
for lv in [2, 3, 4]:
    e = [err(StaticMode(M, Q, b, lv, Rfac=R), rr) for R in Rf]
    axs[1].loglog(Rf, e, 'o-', color=col[lv], lw=1.4, ms=3.5, label=rf'$\ell={lv}$')
    est = [(M/(R*b))*(1/R)**(2*lv + 1)*(rr/b)**(2*lv + 1) for R in Rf]
    axs[1].loglog(Rf, est, '--', color=col[lv], lw=1.0, alpha=0.8)
axs[1].axhspan(1e-17, 1e-14, color='#f0f0f0', lw=0)
axs[1].text(20, 3e-17, 'double-precision floor', fontsize=8, color='#777777')
axs[1].set_ylim(1e-17, 1e-1)
axs[1].set_xlabel(r'outer starting radius $R/b$'); axs[1].set_ylabel(r'relative difference at $r=9M$')
axs[1].set_title(r'(b) vs $R$; dashed: $\frac{M}{R}\left(\frac{b}{R}\right)^{2\ell+1}\left(\frac{r}{b}\right)^{2\ell+1}$', fontsize=8.5)
axs[1].legend(fontsize=7.5, loc='upper right')
from matplotlib.ticker import FixedLocator, NullFormatter, FixedFormatter
axs[1].xaxis.set_major_locator(FixedLocator([3, 6, 12, 24, 48]))
axs[1].xaxis.set_major_formatter(FixedFormatter(['3', '6', '12', '24', '48']))
axs[1].xaxis.set_minor_formatter(NullFormatter())
fig.savefig('../latex/figures/static_modes_error.pdf'); fig.savefig('../latex/figures/static_modes_error.png', dpi=150)
print('done')
