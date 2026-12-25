"""Sec. 6: table and figure of the ISCO frequency shift, equations B and C (from isco_points.json via p49).
Writes latex/isco_table.tex (rows only) and latex/figures/isco_shift.{pdf,png}."""
import json, numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from p49_isco_extrap import isco_shift
plt.rcParams.update({'font.size': 8.5, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.edgecolor': '#888888',
                     'xtick.color': '#444444', 'ytick.color': '#444444', 'mathtext.fontset': 'cm'})
BLUE, ORANGE, GRAY = '#257de0', '#f47230', '#888888'
data = json.load(open('isco_points.json'))
sets = [(Q, qm) for Q in (0.3, 0.6, 0.9) for qm in (-0.5, 0.5, Q)]
res = {}
for Q, qm in sets:
    for model in ('B', 'C'):
        rc, out = isco_shift(1.0, Q, qm, model, deg=3, data=data, verbose=False)
        d = {dg: v for dg, *v in out}
        val = d[3][1]; err = abs(d[3][1] - d[2][1])
        res[(Q, qm, model)] = (rc, val, err)
rows = []
for Q, qm in sets:
    rc, b, eb = res[(Q, qm, 'B')]; _, c, ec = res[(Q, qm, 'C')]
    qs = f'{qm:+.1f}' if qm != Q else f'{qm:+.1f} ($=Q/M$)'
    rows.append(f'{Q:.1f} & {qs} & {rc:.4f} & {b:.4f} & {c:.4f} & {c/b:.1f}\\\\')
    print(f'Q={Q} q/m={qm}: r_c={rc:.4f}  B {b:.5f} (+-{eb:.1e})  C {c:.5f} (+-{ec:.1e})  C/B {c/b:.2f}')
open('../latex/isco_table.tex', 'w').write('\n'.join(rows) + '\n')
fig, axs = plt.subplots(1, 3, figsize=(7.0, 2.6), sharey=True, constrained_layout=True)
for ax, Q in zip(axs, (0.3, 0.6, 0.9)):
    qs = sorted({qm for (QQ, qm) in sets if QQ == Q})
    for model, col, lab in (('C', BLUE, 'equation C (fully coupled)'), ('B', ORANGE, 'equation B (EM only)')):
        y = [res[(Q, qm, model)][1] for qm in qs]
        ax.plot(qs, y, 'o-', color=col, lw=1.5, ms=5, label=lab, markeredgecolor='white', markeredgewidth=0.8)
    ax.axhline(0.2512, color=GRAY, ls=':', lw=1.0)
    ax.text(qs[0], 0.2512, ' uncharged 0.251', color='#555555', fontsize=7, va='bottom')
    ax.set_title(f'$Q/M = {Q}$', fontsize=9)
    ax.set_xlabel(r'$q/m$')
axs[0].set_ylabel(r'$\Delta\Omega_{\rm isco}/(\epsilon\,\Omega_{\rm isco})$')
axs[0].legend(fontsize=7, frameon=False, loc='upper right')
fig.savefig('../latex/figures/isco_shift.pdf'); fig.savefig('../latex/figures/isco_shift.png', dpi=150)
print('written')
