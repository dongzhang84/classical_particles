"""Workflow figure for Sec. 5.3 of lean_formalization_limits (lim_workflow.pdf)."""
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
from lim_fig_schematics_style import COL, INK, box, arrow

CHECKS = [('Finite algebra', 'Lean proof,\ncertificates for\nlarge identities', 'V'),
          ('Large calculations', 'Blind\nrecomputation', 'B'),
          ('Numerical values', 'High precision or\ninterval\narithmetic', 'B'),
          ('Analysis, literature', 'Review by\npeople', 'E'),
          ('Definitions,\nassumptions', 'Recorded as\npremises', 'F')]
RED = '#a61c00'
def S(n, t): return rf'$\mathbf{{{n}}}$   ' + t
def checkbox(ax, x, y, w, h, src, meth, st, fs=8.8):
    f, c = COL[st]
    ax.add_patch(matplotlib.patches.FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.02,rounding_size=0.06', fc=f, ec=c, lw=1.2))
    ax.text(x + w / 2, y + h - 0.12, src, ha='center', va='top', fontsize=fs - 0.4, color='#444444', style='italic', linespacing=1.1)
    ax.text(x + w / 2, y + 0.45, meth, ha='center', va='center', fontsize=fs, color=INK, linespacing=1.15)
def loop(ax, pts):
    for (a, b) in zip(pts[:-2], pts[1:-1]): ax.plot([a[0], b[0]], [a[1], b[1]], color=RED, lw=1.1, ls='--')
    ax.add_patch(FancyArrowPatch(pts[-2], pts[-1], arrowstyle='-|>', mutation_scale=11, color=RED, lw=1.1, ls='--'))

def cand_vertical(fname, report_parts=False):
    fig, ax = plt.subplots(figsize=(7.6, 8.6 if report_parts else 7.8)); ax.axis('off')
    cx, bw, bh = 5.0, 6.2, 0.62; y = 0
    box(ax, cx - 1.5, y, 3.0, bh, 'Physics paper', 'N', fs=11, bold=True)
    y1 = y - 1.1; box(ax, cx - bw / 2, y1, bw, bh, S(1, 'Divide into claims with explicit dependencies'), 'O', fs=10.5); arrow(ax, (cx, y), (cx, y1 + bh))
    y2 = y1 - 1.0; box(ax, cx - bw / 2, y2, bw, bh, S(2, 'Label each node by its kind of content'), 'N', fs=10.5); arrow(ax, (cx, y1), (cx, y2 + bh))
    y3 = y2 - 1.0; box(ax, cx - bw / 2, y3, bw, bh, S(3, 'Send each node to the check that suits it'), 'N', fs=10.5); arrow(ax, (cx, y2), (cx, y3 + bh))
    n = len(CHECKS); cw, chh = 1.84, 1.55; gap = (10 - n * cw) / (n - 1); ych = y3 - 0.85 - chh
    xs = [i * (cw + gap) for i in range(n)]
    for x, (src, meth, st) in zip(xs, CHECKS):
        checkbox(ax, x, ych, cw, chh, src, meth, st); arrow(ax, (cx + (x + cw / 2 - cx) * 0.6, y3), (x + cw / 2, ych + chh))
    y4 = ych - 1.15; box(ax, cx - bw / 2, y4, bw, bh, S(4, 'Check the edges, by Lean where possible'), 'N', fs=10.5)
    for x in xs: arrow(ax, (x + cw / 2, ych), (cx + (x + cw / 2 - cx) * 0.6, y4 + bh))
    y5 = y4 - 1.0; box(ax, cx - bw / 2, y5, bw, bh, S(5, 'Trace every disagreement to its cause'), 'N', fs=10.5); arrow(ax, (cx, y4), (cx, y5 + bh))
    xl = 10.55
    loop(ax, [(cx + bw / 2, y5 + bh / 2), (xl, y5 + bh / 2), (xl, y1 + bh / 2), (cx + bw / 2, y1 + bh / 2)])
    ax.text(xl + 0.18, (y5 + y1) / 2 + bh / 2, 'a hidden choice becomes a new node', rotation=90, ha='left', va='center', fontsize=9, color=RED, style='italic')
    y6 = y5 - 1.0
    if not report_parts:
        box(ax, cx - bw / 2, y6 - 0.25, bw, bh + 0.25, S(6, 'Report: dependency graph, formal statements,\nrecomputations, premises that no check covers'), 'V', fs=10)
        arrow(ax, (cx, y5), (cx, y6 + bh)); bottom = y6 - 0.25
    else:
        box(ax, cx - bw / 2, y6, bw, bh, S(6, 'Report in four linked parts'), 'N', fs=10.5); arrow(ax, (cx, y5), (cx, y6 + bh))
        P = [('Dependency graph,\none status per node', 'V'), ('Formal statements,\npremises, axiom audit', 'V'),
             ('Specifications and\nreports of the\nrecomputations', 'V'), ('Premises that\nno check covers', 'F')]
        pw = 2.35; pg = (10 - 4 * pw) / 3; py = y6 - 0.75 - 1.05
        for i, (t, st) in enumerate(P):
            x = i * (pw + pg); box(ax, x, py, pw, 1.05, t, st, fs=8.9); arrow(ax, (cx + (x + pw / 2 - cx) * 0.6, y6), (x + pw / 2, py + 1.05))
        bottom = py
    ax.set_xlim(-0.1, 11.0); ax.set_ylim(bottom - 0.2, bh + 0.1); ax.set_aspect('equal')
    fig.savefig(f'../figures/{fname}.pdf', bbox_inches='tight'); plt.close(fig)

def cand_horizontal(fname):
    fig, ax = plt.subplots(figsize=(7.6, 4.4)); ax.axis('off')
    bw, bh, yc = 2.2, 1.5, 0.0
    def sb(x, n, t, st='N', y=yc, h=bh):
        box(ax, x, y - h / 2, bw, h, t, st, fs=9.2); ax.text(x + 0.16, y + h / 2 - 0.2, str(n), fontsize=10, weight='bold', color=INK, va='top')
    sb(0, 1, '\nDivide into\nclaims with\ndependencies', 'O'); sb(2.7, 2, '\nLabel each\nnode by kind\nof content'); arrow(ax, (bw, yc), (2.7, yc))
    cx0, cw, chh, g = 5.5, 3.5, 0.95, 0.3
    ys = [yc + (2 - i) * (chh + g) for i in range(5)]
    ax.text(cx0 + cw / 2, ys[0] + chh / 2 + 0.25, S(3, 'Send each node to its check'), ha='center', va='bottom', fontsize=9.5, color=INK)
    for y, (src, meth, st) in zip(ys, CHECKS):
        f, c = COL[st]
        ax.add_patch(matplotlib.patches.FancyBboxPatch((cx0, y - chh / 2), cw, chh, boxstyle='round,pad=0.02,rounding_size=0.06', fc=f, ec=c, lw=1.2))
        ax.text(cx0 + 0.12, y, src.replace('\n', ' '), ha='left', va='center', fontsize=8.2, color='#444444', style='italic')
        ax.text(cx0 + cw - 0.12, y, meth.replace(',\n', ',\n').replace('\ninterval\n', ' interval\n').replace('\n', '\n') if False else meth.replace('certificates for\nlarge identities', 'certificates').replace('\ninterval\narithmetic', '\ninterval arithmetic'), ha='right', va='center', fontsize=8.2, color=INK, linespacing=1.1)
        arrow(ax, (2.7 + bw, yc), (cx0, y)); arrow(ax, (cx0 + cw, y), (9.6, yc))
    sb(9.6, 4, '\nCheck the\nedges'); sb(12.4, 5, '\nTrace each\ndisagreement', y=yc + 1.3)
    sb(12.4, 6, '\nReport, with\nthe premises\nno check covers', 'V', y=yc - 1.5, h=1.7)
    arrow(ax, (9.6 + bw, yc + 0.3), (12.4, yc + 1.3)); arrow(ax, (12.4 + bw / 2, yc + 1.3 - bh / 2), (12.4 + bw / 2, yc - 1.5 + 0.85))
    loop(ax, [(12.4 + bw / 2, yc + 1.3 + bh / 2), (12.4 + bw / 2, 3.95), (bw / 2, 3.95), (bw / 2, yc + bh / 2)])
    ax.text(7.3, 4.05, 'a hidden choice becomes a new node', ha='center', va='bottom', fontsize=9, color=RED, style='italic')
    ax.set_xlim(-0.1, 14.7); ax.set_ylim(-3.0, 4.6); ax.set_aspect('equal')
    fig.savefig(f'../figures/{fname}.pdf', bbox_inches='tight'); plt.close(fig)

if __name__ == '__main__':
    cand_vertical('lim_workflow', report_parts=True)
