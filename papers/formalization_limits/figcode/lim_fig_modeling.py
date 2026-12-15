"""Modeling figure: one physical sentence becomes one mathematical statement (lim_modeling.pdf)."""
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from lim_fig_schematics_style import COL, INK, arrow

def rbox(ax, x, y, w, h, st, lw=1.2):
    f, c = COL[st]; ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.02,rounding_size=0.08', fc=f, ec=c, lw=lw))

CLAIM = '"A small charged black hole moves under the Lorentz force."'
STEPS = [('small black hole', r'family $(g_\lambda,A_\lambda)$,  $\lambda\to0$', 'the family exists'),
         ('the hole', r'Reissner–Nordström $(M,q)$', 'isolated at leading order'),
         ('position', r'worldline $z(\tau)$', 'where the family shrinks')]
THM = r'$\mathbf{Theorem.}$   $M\,\ddot z^{\,a}=q\,F^{a}{}_{b}\,\dot z^{\,b}$'

def figure(fname):
    fs = 10.5; W = 16.0; XA = 10.6
    fig, ax = plt.subplots(); ax.axis('off'); fig.subplots_adjust(0, 0, 1, 1)
    hc = 0.85; rbox(ax, 1.0, -hc, W - 2.0, hc, 'B')
    ax.text(W / 2, -hc / 2, CLAIM, ha='center', va='center', fontsize=fs + 0.5, style='italic', color=INK)
    hm, g = 0.78, 0.18; y0 = -hc - 0.65; ys = []
    arrow(ax, (W / 2, -hc), (W / 2, y0))
    ax.text(XA + (W - XA) / 2, y0 + 0.08, 'assumption', ha='center', va='bottom', fontsize=fs - 1.5, color='#a61c00', style='italic')
    for i, (w, o, a) in enumerate(STEPS):
        y = y0 - i * (hm + g) - hm; ys.append(y)
        rbox(ax, 0, y, XA - 0.3, hm, 'N', lw=0.9)
        ax.text(0.25, y + hm / 2, w, ha='left', va='center', fontsize=fs, weight='bold', color='#1155cc')
        ax.text(4.1, y + hm / 2, r'$\rightarrow$', ha='center', va='center', fontsize=fs + 1, color='#777777')
        ax.text(4.7, y + hm / 2, o, ha='left', va='center', fontsize=fs, color=INK)
        rbox(ax, XA, y, W - XA, hm, 'F', lw=0.9)
        ax.text(XA + (W - XA) / 2, y + hm / 2, a, ha='center', va='center', fontsize=fs - 0.5, color=INK)
    ht = 0.9; yt = ys[-1] - 0.65 - ht
    arrow(ax, (W / 2, ys[-1]), (W / 2, yt + ht))
    rbox(ax, 3.5, yt, W - 7.0, ht, 'V')
    ax.text(W / 2, yt + ht / 2, THM, ha='center', va='center', fontsize=fs + 0.5, color=INK)
    for yy, t, c in [(-hc / 2, 'physics', '#1155cc'), ((y0 + ys[-1]) / 2, 'modeling', '#a61c00'), (yt + ht / 2, 'mathematics', '#38761d')]:
        ax.text(-0.35, yy, t, ha='right', va='center', fontsize=fs, color=c, weight='bold')
    ax.set_xlim(-3.0, W + 0.05); ax.set_ylim(yt - 0.1, 0.1); ax.set_aspect('equal')
    fig.set_size_inches(7.0, 7.0 * (0.2 - yt) / (W + 3.05))
    fig.savefig(f'../figures/{fname}.pdf', bbox_inches='tight'); plt.close(fig)

if __name__ == '__main__':
    figure('lim_modeling')
