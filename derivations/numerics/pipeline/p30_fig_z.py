"""Figure for Sec. 4.9.2: conservative part.  Top: the invariant z^R for equation C (solid) and equation B (dashed).
Bottom: the difference z^R_C - z^R_B."""
import json, numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.size': 8.5, 'axes.spines.top': False, 'axes.spines.right': False,
                     'axes.edgecolor': '#888888', 'axes.labelcolor': '#222222', 'xtick.color': '#555555',
                     'ytick.color': '#555555', 'legend.frameon': False, 'mathtext.fontset': 'cm'})
d = json.load(open('z_compare.json'))
cols = {-1.0: '#257de0', -0.5: '#f47230', 0.5: '#00b894', 1.0: '#f2a600'}
mk = {-1.0: 'o', -0.5: 's', 0.5: '^', 1.0: 'D'}
fig, axs = plt.subplots(2, 3, figsize=(7.2, 4.6), constrained_layout=True, sharex=True)
for j, Q in enumerate([0.3, 0.6, 0.9]):
    for qm in [-1.0, -0.5, 0.5, 1.0]:
        pts = sorted([x for x in d if x['Q'] == Q and x['qm'] == qm], key=lambda x: x['r0'])
        if not pts:
            continue
        rr = [x['r0'] for x in pts]
        axs[0, j].plot(rr, [x['zC'] for x in pts], '-', marker=mk[qm], ms=3.5, color=cols[qm], lw=1.3, label=rf'$q/m={qm:+g}$')
        axs[0, j].plot(rr, [x['zB'] for x in pts], '--', marker=mk[qm], ms=3.0, mfc='white', color=cols[qm], lw=1.0)
        axs[1, j].plot(rr, [x['zC'] - x['zB'] for x in pts], '-', marker=mk[qm], ms=3.5, color=cols[qm], lw=1.3)
    axs[0, j].set_title(rf'$Q/M={Q}$', fontsize=9)
    axs[0, j].axhline(0, color='#999999', lw=0.8, ls=':')
    axs[1, j].set_xlabel(r'$r_0/M$')
axs[0, 0].set_ylabel(r'$z^R$ (solid: C, dashed: B)')
axs[1, 0].set_ylabel(r'$z^R_{\rm C}-z^R_{\rm B}$')
axs[0, 2].legend(fontsize=7)
fig.savefig('../latex/figures/circ_z_compare.pdf'); fig.savefig('../latex/figures/circ_z_compare.png', dpi=150)
print('figure written')
