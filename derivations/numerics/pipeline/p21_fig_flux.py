"""Figure for Sec. 4.9.1: dissipative part.  Top: total energy-loss rate, equation C over equation B.
Bottom: electromagnetic part only, equation C over equation B (difference due to the coupling alone)."""
import json, numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.size': 8.5, 'axes.spines.top': False, 'axes.spines.right': False,
                     'axes.edgecolor': '#888888', 'axes.labelcolor': '#222222', 'xtick.color': '#555555',
                     'ytick.color': '#555555', 'legend.frameon': False, 'mathtext.fontset': 'cm'})
d = json.load(open('flux_compare.json'))
cols = {-1.0: '#257de0', -0.5: '#f47230', 0.5: '#00b894', 1.0: '#f2a600'}
mk = {-1.0: 'o', -0.5: 's', 0.5: '^', 1.0: 'D'}
fig, axs = plt.subplots(2, 3, figsize=(7.2, 4.6), constrained_layout=True, sharex=True)
for j, Q in enumerate([0.3, 0.6, 0.9]):
    for qm in [-1.0, -0.5, 0.5, 1.0]:
        pts = sorted([x for x in d if x['Q'] == Q and x['qm'] == qm], key=lambda x: x['r0'])
        if not pts:
            continue
        rr = [x['r0'] for x in pts]
        axs[0, j].plot(rr, [x['ratio'] for x in pts], '-', marker=mk[qm], ms=3.5, color=cols[qm], lw=1.3, label=rf'$q/m={qm:+g}$')
        axs[1, j].plot(rr, [x['ECe']/x['EB'] for x in pts], '-', marker=mk[qm], ms=3.5, color=cols[qm], lw=1.3)
    axs[0, j].set_title(rf'$Q/M={Q}$', fontsize=9)
    axs[1, j].axhline(1, color='#999999', lw=0.8, ls=':')
    axs[1, j].set_xlabel(r'$r_0/M$')
axs[0, 0].set_ylabel(r'$\dot E_{\rm C}/\dot E_{\rm B}$ (total)')
axs[1, 0].set_ylabel(r'$\dot E^{\rm EM}_{\rm C}/\dot E_{\rm B}$ (EM part)')
axs[0, 2].legend(fontsize=7)
fig.savefig('../latex/figures/circ_flux_ratio.pdf'); fig.savefig('../latex/figures/circ_flux_ratio.png', dpi=150)
print('figure written')
