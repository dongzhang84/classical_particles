"""Figs. 1, 3, 4, 5, 6 of lean_formalization_limits_en (schematics and counts).
Counts come from lim_nodes.json (statuses) and from the obstacle classification of the paper's Table 3."""
import json, collections
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
plt.rcParams.update({'font.family': 'sans-serif', 'font.sans-serif': ['Arial', 'Helvetica', 'DejaVu Sans'],
                     'mathtext.fontset': 'stixsans', 'font.size': 10, 'axes.spines.top': False, 'axes.spines.right': False})
COL = {'O': ('#e1d5e7', '#9673a6'), 'F': ('#f4cccc', '#a61c00'), 'G': ('#e6e6e6', '#666666'), 'E': ('#fff2cc', '#bf9000'),
       'B': ('#cfe2f3', '#1155cc'), 'V': ('#d9ead3', '#38761d'), 'N': ('#f3f3f3', '#999999')}
INK = '#222222'
def box(ax, x, y, w, h, text, st='N', fs=9.5, bold=False):
    f, c = COL[st]
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.02,rounding_size=0.06', fc=f, ec=c, lw=1.2))
    ax.text(x + w / 2, y + h / 2, text, ha='center', va='center', fontsize=fs, color=INK, weight='bold' if bold else 'normal', linespacing=1.25)
def arrow(ax, p, q, text=None, rad=0.0):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle='-|>', mutation_scale=11, color='#777777', lw=1.0, connectionstyle=f'arc3,rad={rad}'))
    if text: ax.text((p[0] + q[0]) / 2, (p[1] + q[1]) / 2 + 0.06, text, ha='center', va='bottom', fontsize=8, color='#555555', style='italic')

# ---------- Fig. 1: four questions x four kinds of evidence ----------
def fig_questions():
    Q = ['Does the conclusion follow\nfrom the inputs?', 'Are the inputs\ncorrectly calculated?',
         'Do the premises apply to\nthe physical system and regime?', 'Does the formal statement\nexpress the intended claim?']
    # 列按问题的顺序排，主要检查（实心圆）落在对角线上
    T = ['Lean\nproof', 'Independent\nrecomputation', 'Analysis,\nexact solutions,\nlimits', 'Human and\nAI review']
    # 2 = primary, 1 = partial, 0 = none
    M = [[2, 0, 0, 1], [1, 2, 0, 1], [0, 0, 2, 1], [0, 0, 1, 2]]
    fig, ax = plt.subplots(figsize=(8.0, 4.1))
    for i in range(4):
        for j in range(4):
            v = M[i][j]; x, y = j, 3 - i
            if v == 2: ax.scatter(x, y, s=300, color='#1155cc', zorder=3)
            elif v == 1: ax.scatter(x, y, s=300, facecolor='white', edgecolor='#1155cc', lw=1.6, zorder=3)
            else: ax.scatter(x, y, s=18, color='#cccccc', zorder=3)
    ax.set_xticks(range(4)); ax.set_xticklabels(T, fontsize=11.5)
    ax.set_yticks(range(4)); ax.set_yticklabels(Q[::-1], fontsize=11.5)
    ax.xaxis.tick_top(); ax.tick_params(length=0)
    for s in ax.spines.values(): s.set_visible(False)
    ax.set_xlim(-0.6, 3.6); ax.set_ylim(-0.6, 3.6)
    ax.grid(color='#eeeeee', lw=0.8); ax.set_axisbelow(True)
    ax.scatter([], [], s=90, color='#1155cc', label='main check'); ax.scatter([], [], s=90, facecolor='white', edgecolor='#1155cc', lw=1.4, label='partial check')
    ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.04), ncol=2, frameon=False, fontsize=11)
    fig.tight_layout(); fig.savefig('../figures/lim_questions.pdf'); plt.close(fig)

# ---------- Fig. 3: statuses and obstacles ----------
def fig_counts():
    N = json.load(open('lim_nodes.json')); c = collections.Counter(x['status'] for x in N)
    S = [('Lean theorem', 'V'), ('Independent recomputation\nor check', 'B'), ('Argument in the paper', 'E'),
         ('Literature input', 'G'), ('Assumption', 'F'), ('Starting definition\nor convention', 'O')]
    Ob = [('Finite but large calculation', 18), ('Literature input', 9), ('Known analysis or geometry\nnot formalized here', 8),
          ('Physical synthesis or\ninterpretation', 8), ('Definition or convention', 5), ('Model assumption or\nassignment rule', 5),
          ('Numerical calculation or limit', 5), ('Symmetry argument on\nspaces of fields', 3), ('Approximation without\nremainder estimate', 1)]
    assert sum(v for _, v in Ob) == 62 and sum(c.values()) == 97
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.4, 3.9), gridspec_kw={'width_ratios': [1, 1.15], 'wspace': 0.95})
    y = range(len(S))[::-1]
    for yy, (name, k) in zip(y, S):
        f, e = COL[k]; a1.barh(yy, c[k], color=f, edgecolor=e, lw=1.1, height=0.62)
        a1.text(c[k] + 0.8, yy, str(c[k]), va='center', fontsize=9, color=INK)
    a1.set_yticks(list(y)); a1.set_yticklabels([s for s, _ in S], fontsize=9); a1.set_xlim(0, 42)
    a1.set_title('(a) All 97 nodes by evidence status', fontsize=10, loc='left'); a1.tick_params(axis='y', length=0)
    a1.set_xlabel('nodes', fontsize=9)
    y2 = range(len(Ob))[::-1]
    for yy, (name, v) in zip(y2, Ob):
        a2.barh(yy, v, color='#cfe2f3', edgecolor='#1155cc', lw=1.1, height=0.62)
        a2.text(v + 0.4, yy, str(v), va='center', fontsize=9, color=INK)
    a2.set_yticks(list(y2)); a2.set_yticklabels([s for s, _ in Ob], fontsize=8.6); a2.set_xlim(0, 21)
    a2.set_title('(b) The 62 non-Lean nodes by principal obstacle', fontsize=10, loc='left'); a2.tick_params(axis='y', length=0)
    a2.set_xlabel('nodes', fontsize=9)
    fig.savefig('../figures/lim_counts.pdf', bbox_inches='tight'); plt.close(fig)

# ---------- Fig. 4: conditional-theorem pipeline ----------
def fig_pipeline():
    fig, ax = plt.subplots(figsize=(7.6, 4.4)); ax.set_xlim(0, 11); ax.set_ylim(0, 6.2); ax.axis('off')
    box(ax, 0.1, 4.6, 2.4, 1.2, 'Field equations,\nconventions, ansatz\n(specification)', 'O', 8.8)
    box(ax, 3.2, 5.05, 2.3, 0.8, 'Our program\n(SymPy)', 'N', 9)
    box(ax, 3.2, 3.85, 2.3, 0.8, 'Blind recomputation\n(Maxima, exact)', 'B', 9)
    box(ax, 6.2, 4.3, 1.9, 1.1, 'Coefficient matrix\n(135 entries)', 'B', 9)
    box(ax, 6.2, 2.55, 1.9, 1.0, 'CAS certificate\n(null vectors)', 'N', 8.8)
    box(ax, 8.8, 3.35, 2.1, 1.35, 'Lean theorem\nwith the matrix\nas a premise', 'V', 9)
    box(ax, 8.8, 1.75, 2.1, 0.95, '#print axioms;\nCI on every push'.replace(';', ','), 'V', 8.8)
    arrow(ax, (2.5, 5.45), (3.2, 5.45)); arrow(ax, (2.5, 4.9), (3.2, 4.25))
    arrow(ax, (5.5, 5.45), (6.2, 5.1)); arrow(ax, (5.5, 4.25), (6.2, 4.6))
    ax.text(5.86, 4.78, 'agree', fontsize=8, color='#1155cc', ha='center', style='italic')
    arrow(ax, (7.15, 4.3), (7.15, 3.55)); arrow(ax, (8.1, 4.85), (8.8, 4.3)); arrow(ax, (8.1, 3.05), (8.8, 3.7)); arrow(ax, (9.85, 3.35), (9.85, 2.7))
    ax.text(0.1, 1.35, 'Checked', fontsize=9.5, weight='bold', color='#38761d')
    ax.text(0.1, 1.0, 'two implementations agree entry by entry\nevery step from the matrix to the master relation\nonly the standard axioms are used', fontsize=8.6, va='top', color=INK, linespacing=1.5)
    ax.text(6.0, 1.35, 'Not checked', fontsize=9.5, weight='bold', color='#a61c00')
    ax.text(6.0, 1.0, 'that the specification is the intended physics\nthat the solution family exists\nthat the one-sector reduction is complete', fontsize=8.6, va='top', color=INK, linespacing=1.5)
    fig.savefig('../figures/lim_pipeline.pdf', bbox_inches='tight'); plt.close(fig)

# ---------- Fig. 5: jets and the truncated algebra ----------
def fig_jets():
    fig, ax = plt.subplots(figsize=(7.6, 3.4)); ax.set_xlim(0, 11.6); ax.set_ylim(0, 3.9); ax.axis('off')
    box(ax, 0.05, 1.35, 2.4, 1.9, 'Jets at a point of $\\gamma$\n$g,\\ \\partial g,\\ \\partial^2 g,\\ \\partial^3 g_{00}$\n$F,\\ \\partial F,\\ h,\\ j,\\ f,\\ k$\n(arrays of reals)', 'N', 9)
    box(ax, 3.0, 1.35, 2.4, 1.9, 'Taylor polynomials\nalong the orbit\n$x^i=\\lambda Z^{(1)i}+\\lambda^2 Z^{(2)i}$', 'N', 9)
    box(ax, 5.95, 1.35, 2.2, 1.9, '$J_2=\\mathbb{R}[\\lambda]/(\\lambda^3)$\n\ninverse metric\nand normalization\nproved correct', 'V', 9)
    arrow(ax, (2.45, 2.3), (3.0, 2.3)); arrow(ax, (5.4, 2.3), (5.95, 2.3))
    for yy, t in [(3.1, 'order $\\lambda^0$:\nzeroth-order force'), (2.3, 'order $\\lambda^1$:\nfirst-order equation'), (1.5, 'order $\\lambda^2$:\nexplicit second order')]:
        box(ax, 8.75, yy - 0.33, 2.8, 0.66, t, 'V', 8.6); arrow(ax, (8.15, 2.3), (8.75, yy))
    ax.text(0.05, 0.85, 'Premises: zeroth-order equation, algebraic symmetries of the curvature, symmetry of the cubic coefficient $T$.', fontsize=8.6, color=INK)
    ax.text(0.05, 0.4, 'Not in Lean: that the jets come from smooth solutions, and that the body follows this equation.', fontsize=8.6, color='#a61c00')
    fig.savefig('../figures/lim_jets.pdf', bbox_inches='tight'); plt.close(fig)

# ---------- Fig. 6: nested layers ----------
def fig_layers():
    fig, ax = plt.subplots(figsize=(7.6, 4.4)); ax.set_xlim(0, 12.4); ax.set_ylim(0, 6.6); ax.axis('off')
    ax.add_patch(FancyBboxPatch((0.1, 0.1), 12.2, 6.4, boxstyle='round,pad=0.02,rounding_size=0.25', fc='#fbf7fd', ec='#9673a6', lw=1.4))
    ax.add_patch(FancyBboxPatch((0.45, 0.45), 8.1, 5.15, boxstyle='round,pad=0.02,rounding_size=0.25', fc='#fffbea', ec='#bf9000', lw=1.4))
    ax.add_patch(FancyBboxPatch((0.8, 0.8), 3.7, 3.85, boxstyle='round,pad=0.02,rounding_size=0.25', fc='#eef6ea', ec='#38761d', lw=1.4))
    ax.text(0.35, 6.05, 'Physical argument: modeling, conventions, interpretation', fontsize=10, weight='bold', color='#6d4a7e')
    ax.text(0.7, 5.15, 'Mathematics, including analysis', fontsize=10, weight='bold', color='#8a6800')
    ax.text(1.05, 4.2, 'Finite algebra', fontsize=10, weight='bold', color='#2d5e18')
    for k, t in enumerate(['in Lean: 35 nodes', 'large, not in Lean: 18', '(independently', ' recomputed)']):
        ax.text(1.05, 3.6 - 0.45 * k, t, fontsize=9.2 if k < 2 else 8.4, color=INK if k < 2 else '#555555')
    ax.text(1.05, 1.15, 'mechanical to check,\nlimited by engineering', fontsize=8.4, color='#555555', style='italic')
    for k, t in enumerate(['known analysis or geometry: 8', 'symmetry on field spaces: 3', 'numerics and limits: 5', 'approximation: 1']):
        ax.text(4.85, 4.2 - 0.5 * k, t, fontsize=9.2, color=INK)
    ax.text(4.85, 1.15, 'needs libraries\nor new proofs', fontsize=8.4, color='#555555', style='italic')
    for k, t in enumerate(['definitions: 5', 'assumptions: 5', 'synthesis and', 'interpretation: 8']):
        ax.text(8.9, 5.15 - 0.45 * k, t, fontsize=9.2, color=INK)
    ax.text(8.9, 2.95, 'fit to the physical\nsystem judged by\nconsequences', fontsize=8.4, color='#555555', style='italic')
    ax.text(8.9, 1.15, 'literature inputs: 9\n(counted separately)', fontsize=9.2, color=INK)
    fig.savefig('../figures/lim_layers.pdf', bbox_inches='tight'); plt.close(fig)

for f in (fig_questions, fig_counts, fig_pipeline, fig_jets, fig_layers): f()
print('done')
