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

