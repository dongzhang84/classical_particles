"""Fig. 1: the physical setting. A small charged black hole moves near a large charged black hole,
one example of an electrovacuum background. Writes ../figures/setup.pdf (shared by both versions)."""
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch
plt.rcParams.update({'text.usetex': True, 'font.family': 'serif', 'font.size': 10,
                     'text.latex.preamble': r'\usepackage{amsmath,amssymb}'})
fig, ax = plt.subplots(figsize=(7.0, 3.9)); ax.set_aspect('equal'); ax.axis('off')
ax.set_xlim(-3.3, 7.6); ax.set_ylim(-3.3, 3.2)
WB = dict(fc='white', ec='none', pad=1.2)
BLUE, GREY, GOLD, RED, GREEN, PURP = '#8faad3', '#555555', '#c58b00', '#a61c00', '#38761d', '#7b3f9e'
# large hole and radial electric field
for th in np.linspace(0, 2 * np.pi, 12, endpoint=False):
    ax.annotate('', xy=(1.75 * np.cos(th), 1.75 * np.sin(th)), xytext=(0.7 * np.cos(th), 0.7 * np.sin(th)),
                arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=0.7, mutation_scale=7))
ax.add_patch(Circle((0, 0), 0.6, color='black', zorder=5))
ax.text(0, -2.78, r'large charged black hole', ha='center', fontsize=9)
ax.text(0, -3.1, r'(background field $\boldsymbol E$)', ha='center', fontsize=9, color='#3d6aa8')
# inspiral worldline (counterclockwise, slowly shrinking)
t = np.linspace(-0.2, 2 * np.pi - 0.6, 500); rr = 3.15 - 0.09 * (t + 0.2)
x, y = rr * np.cos(t), 0.78 * rr * np.sin(t)
ax.plot(x, y, color=GREY, lw=1.0, ls=(0, (4, 2.5)), zorder=3)
ax.add_patch(FancyArrowPatch((x[-2], y[-2]), (x[-1], y[-1]), arrowstyle='-|>', mutation_scale=10, color=GREY, lw=1.0))
ax.text(-3.25, 2.95, r'worldline $\gamma+\lambda Z^{(1)}+\lambda^2 Z^{(2)}$', fontsize=9, color=GREY)
# small hole
xb, yb = x[45], y[45]
ax.add_patch(Circle((xb, yb), 0.5, fill=False, ec=GOLD, lw=1.0, ls=(0, (3, 2)), zorder=6))
ax.add_patch(Circle((xb, yb), 0.13, color='black', zorder=7))
ax.text(xb + 0.05, yb - 0.75, r'near zone', fontsize=8.5, color='#9a6d00', ha='center', bbox=WB, zorder=9)
ax.text(xb + 0.2, yb - 1.35, r'small charged black hole', fontsize=9, ha='center', bbox=WB, zorder=9)
ax.text(xb + 0.2, yb - 1.7, r'mass $\lambda M$, charge $\lambda q$', fontsize=9, ha='center', bbox=WB, zorder=9)
# radiation: gravitational (upper right), electromagnetic (lower right)
for k, rad in enumerate([0.75, 1.0, 1.25]):
    al = 0.95 - 0.25 * k
    s = np.linspace(np.deg2rad(15), np.deg2rad(75), 50)
    ax.plot(xb + rad * np.cos(s), yb + rad * np.sin(s), color=RED, lw=1.1, alpha=al)
    s = np.linspace(np.deg2rad(-75), np.deg2rad(-15), 50)
    ax.plot(xb + rad * np.cos(s), yb + rad * np.sin(s), color=GREEN, lw=1.1, alpha=al)
ax.text(xb - 0.1, yb + 1.5, r'gravitational waves', fontsize=8.5, color=RED)
ax.text(xb + 1.4, yb - 1.05, r'electromagnetic waves', fontsize=8.5, color=GREEN)
# forces
d = np.array([-xb, -yb]); d = d / np.linalg.norm(d)
ax.add_patch(FancyArrowPatch((xb, yb), (xb + 0.85 * d[0], yb + 0.85 * d[1]), arrowstyle='-|>', mutation_scale=11, color='#222222', lw=1.5, zorder=8))
ax.text(xb - 0.2, yb + 0.42, r'gravity $+$ Lorentz force', fontsize=8.5, ha='right', va='bottom', bbox=WB, zorder=9)
tv = np.array([-d[1], d[0]])
ax.add_patch(FancyArrowPatch((xb, yb), (xb + 0.7 * tv[0], yb + 0.7 * tv[1]), arrowstyle='-|>', mutation_scale=11, color=PURP, lw=1.5, zorder=8))
X0 = 5.35
ax.text(X0, 1.85, r'\textbf{self-force}', fontsize=9.5, color=PURP)
for k, s_ in enumerate([r'gravitational, $\propto M^2$', r'electromagnetic, $\propto q^2$', r'their coupling, $\propto qM$']):
    ax.text(X0, 1.5 - 0.32 * k, s_, fontsize=8.5, color=PURP)
ax.add_patch(FancyArrowPatch((X0 - 0.05, 1.0), (xb + 0.7 * tv[0] + 0.05, yb + 0.7 * tv[1] + 0.05), arrowstyle='-', color=PURP, lw=0.6, ls=':', zorder=4))
fig.savefig('../figures/setup.pdf', bbox_inches='tight'); print('ok', round(xb, 2), round(yb, 2))
