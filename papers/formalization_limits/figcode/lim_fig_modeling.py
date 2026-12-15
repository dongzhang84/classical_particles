"""Modeling figure: one physical sentence becomes one (much longer) mathematical statement (lim_modeling.pdf)."""
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from lim_fig_schematics_style import COL, INK, arrow

def rbox(ax, x, y, w, h, st, lw=1.2):
    f, c = COL[st]; ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.02,rounding_size=0.08', fc=f, ec=c, lw=lw))

CLAIM = '"A small charged black hole moves under the Lorentz force."'
STEPS = [('small black hole', r'a family $(g_\lambda,A_\lambda)$ of' + '\nEinstein–Maxwell solutions\n' + r'that shrinks as $\lambda\to0$', 'such a family exists,\nwith the limits (i)–(iii)'),
         ('the hole itself', r'near $z$, rescaled by $1/\lambda$,' + '\nthe solution tends to\n' + r'Reissner–Nordström $(M,q)$', 'at leading order the\nhole is an isolated\nRN hole'),
         ('its position', r'the worldline $z(\tau)$' + '\nonto which the family\nshrinks', 'position means\nwhere the family\nshrinks')]
THM = (r'$\mathbf{Theorem.}$ If $(g_\lambda,A_\lambda)$ solve the Einstein–Maxwell equations and shrink' + '\n'
       r'onto $z(\tau)$, and near $z$ tend to RN with mass $M$ and charge $q$, then' + '\n'
       r'$M\,\ddot z^{\,a}=q\,F^{a}{}_{b}\,\dot z^{\,b}$.')

def figure(fname):
    fs = 11.5; W = 15.0; XO = 4.15; XA = 9.9
    fig, ax = plt.subplots(); ax.axis('off'); fig.subplots_adjust(0, 0, 1, 1)
    hc = 0.95; rbox(ax, 0.3, -hc, W - 0.6, hc, 'B')
    ax.text(W / 2, -hc / 2, CLAIM, ha='center', va='center', fontsize=fs + 0.5, style='italic', color=INK)
    yh = -hc - 1.15
    for xx, t in [(0.15, 'physical word'), (XO, 'mathematical object'), (XA + 0.1, 'modeling assumption')]:
        ax.text(xx, yh + 0.12, t, ha='left', va='bottom', fontsize=fs - 1.5, color='#666666', style='italic')
    arrow(ax, (W / 2, -hc), (W / 2, yh + 0.68))
    hm, g = 1.75, 0.22; ys = []
    for i, (w, o, a) in enumerate(STEPS):
        y = yh - i * (hm + g) - hm; ys.append(y)
        rbox(ax, 0, y, XA - 0.25, hm, 'N', lw=0.9)
        ax.text(0.2, y + hm / 2, w, ha='left', va='center', fontsize=fs, weight='bold', color='#1155cc')
        ax.text(XO - 0.35, y + hm / 2, r'$\rightarrow$', ha='center', va='center', fontsize=fs + 1, color='#777777')
        ax.text(XO, y + hm / 2, o, ha='left', va='center', fontsize=fs, color=INK, linespacing=1.25)
        rbox(ax, XA, y, W - XA, hm, 'F', lw=0.9)
        ax.text(XA + (W - XA) / 2, y + hm / 2, a, ha='center', va='center', fontsize=fs - 0.5, color=INK, linespacing=1.25)
    ht = 2.25; yt = ys[-1] - 0.7 - ht
    arrow(ax, (W / 2, ys[-1]), (W / 2, yt + ht))
    rbox(ax, 0, yt, W, ht, 'V')
    ax.text(W / 2, yt + ht / 2, THM, ha='center', va='center', fontsize=fs, color=INK, linespacing=1.55)
    ym = (yh + ys[-1]) / 2
    for yy, t, c, note in [(-hc / 2, 'physical\nclaim', '#1155cc', ''), (ym, 'modeling', '#a61c00', 'checked against\nlimits and exact\nsolutions'),
                           (yt + ht / 2, 'mathematical\nstatement', '#38761d', 'provable,\nfor example\nin Lean')]:
        ax.text(-0.3, yy + (0.25 if note else 0), t, ha='right', va='bottom' if note else 'center', fontsize=fs, color=c, weight='bold', linespacing=1.15)
        if note: ax.text(-0.3, yy + 0.1, note, ha='right', va='top', fontsize=fs - 1.5, color=c, style='italic', linespacing=1.15)
    x0 = -3.6
    ax.set_xlim(x0, W + 0.05); ax.set_ylim(yt - 0.1, 0.1); ax.set_aspect('equal')
    fig.set_size_inches(7.4, 7.4 * (0.2 - yt) / (W + 0.05 - x0))
    fig.savefig(f'../figures/{fname}.pdf', bbox_inches='tight'); plt.close(fig)

if __name__ == '__main__':
    figure('lim_modeling')
