"""Fig. 1 (setup.pdf, shared by both versions). Physical setting: physically computed field lines of two like charges, inspiral, quadrupole (two-arm)
gravitational and dipole (one-arm) electromagnetic wavefronts, forces, and a near-zone inset."""
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, ConnectionPatch
plt.rcParams.update({'text.usetex': True, 'font.family': 'serif', 'font.size': 10,
                     'text.latex.preamble': r'\usepackage{amsmath,amssymb}'})
Q, q = 1.0, 0.06                       # like charges (repulsive EM, attractive gravity dominates)
P = np.array([1.78, 0.76])              # small hole position
RB, rb = 0.42, 0.075                    # drawn radii
def E(p):
    d1 = p; d2 = p - P
    return Q * d1 / np.linalg.norm(d1)**3 + q * d2 / np.linalg.norm(d2)**3
def line(start, h=0.012, nmax=900):
    pts = [np.array(start, float)]; y = pts[0]
    f = lambda y: E(y) / np.linalg.norm(E(y))
    for _ in range(nmax):
        k1 = f(y); k2 = f(y + h/2*k1); k3 = f(y + h/2*k2); k4 = f(y + h*k3)
        y = y + h/6*(k1 + 2*k2 + 2*k3 + k4); pts.append(y)
        if np.linalg.norm(y) > 6.0 or np.linalg.norm(y - P) < rb*0.6: break
    return np.array(pts).T
fig = plt.figure(figsize=(7.2, 4.6))
ax = fig.add_axes([0.0, 0.0, 0.66, 1.0]); ax.set_aspect('equal'); ax.axis('off')
ax.set_xlim(-4.3, 4.4); ax.set_ylim(-3.9, 4.1)
FIELD = '#b9cae6'
# wavefronts: two-arm spiral (GW, quadrupole) and one-arm spiral (EM, dipole), outside the orbit,
# drawn with opacity falling off as 1/r like the wave amplitude
from matplotlib.collections import LineCollection
def fading(xs, ys, rr, color, ls='solid', a0=0.55):
    pts = np.array([xs, ys]).T.reshape(-1, 1, 2); seg = np.concatenate([pts[:-1], pts[1:]], axis=1)
    rgba = np.array([matplotlib.colors.to_rgba(color)] * len(seg)); rgba[:, 3] = a0 * 2.95 / rr[:-1]
    ax.add_collection(LineCollection(seg, colors=rgba, linewidths=1.0, linestyles=ls, zorder=2))
lg = 0.62
for arm in range(2):
    th = np.linspace(0, 6 * np.pi, 3000); r = 2.95 + lg * th / np.pi
    fading(r * np.cos(th + arm * np.pi + 0.4), r * np.sin(th + arm * np.pi + 0.4), r, '#d9534f')
th = np.linspace(0, 6 * np.pi, 3000); r = 2.95 + 2 * lg * th / (2 * np.pi) + lg / 2
xe, ye = r * np.cos(th + 1.2), r * np.sin(th + 1.2)
L = np.concatenate([[0], np.cumsum(np.hypot(np.diff(xe), np.diff(ye)))])
on = (L % 0.32) < 0.2
fading(np.where(on, xe, np.nan), np.where(on, ye, np.nan), r, '#2e8b2e', a0=0.7)
# field lines from the large charge
for a in np.linspace(0, 2 * np.pi, 20, endpoint=False):
    s = RB * 1.02 * np.array([np.cos(a), np.sin(a)])
    y = line(s); ax.plot(y[0], y[1], color=FIELD, lw=0.55, zorder=1)
for a in np.linspace(0, 2 * np.pi, 5, endpoint=False):
    s = P + rb * 1.3 * np.array([np.cos(a), np.sin(a)])
    y = line(s); ax.plot(y[0], y[1], color='#9db3d9', lw=0.55, zorder=1)
# holes
ax.add_patch(Circle((0, 0), RB * 1.25, color='#bbbbbb', alpha=0.35, lw=0, zorder=4))
ax.add_patch(Circle((0, 0), RB, color='black', zorder=5))
ax.add_patch(Circle(P, rb, color='black', zorder=7))
# inspiral (counterclockwise), passing through P
ang0 = np.arctan2(P[1], P[0]); R0 = np.linalg.norm(P)
t = np.linspace(-1.25 * np.pi, 0.35 * np.pi, 600); rr = R0 * (1 - 0.05 * t)
xo, yo = rr * np.cos(ang0 + t), rr * np.sin(ang0 + t)
pts = np.array([xo, yo]).T.reshape(-1, 1, 2); seg = np.concatenate([pts[:-1], pts[1:]], axis=1)
cw = np.array([matplotlib.colors.to_rgba('#333333')] * len(seg)); cw[:, 3] = np.linspace(0.08, 1.0, len(seg))
ax.add_collection(LineCollection(seg, colors=cw, linewidths=1.3, zorder=3))
ax.add_patch(FancyArrowPatch((xo[-3], yo[-3]), (xo[-1], yo[-1]), arrowstyle='-|>', mutation_scale=10, color='#333333', zorder=3))
# forces at the small hole
u = -P / R0; v = np.array([-u[1], u[0]]) * -1
ax.add_patch(FancyArrowPatch(P, P + 0.7 * u, arrowstyle='-|>', mutation_scale=11, color='black', lw=1.6, zorder=8))
ax.add_patch(FancyArrowPatch(P, P - 0.45 * np.array([-P[1], P[0]]) / R0, arrowstyle='-|>', mutation_scale=10, color='#7b3f9e', lw=1.6, zorder=8))
# near-zone circle
ax.add_patch(Circle(P, 0.3, fill=False, ec='#c58b00', lw=1.0, ls=(0, (3, 2)), zorder=6))
# labels
ax.text(0, -0.78, r'large charged black hole', ha='center', fontsize=9, zorder=9, bbox=dict(fc='white', ec='none', pad=1))
ax.annotate(r'small charged black hole', xy=(P[0] + 0.05, P[1] + 0.07), xytext=(2.2, 2.55), fontsize=9, zorder=9,
            bbox=dict(fc='white', ec='none', pad=1), arrowprops=dict(arrowstyle='-', color='black', lw=0.6, shrinkB=3))
# inset: near zone
ia = fig.add_axes([0.665, 0.33, 0.33, 0.52]); ia.set_aspect('equal'); ia.axis('off'); ia.set_xlim(-1.6, 1.6); ia.set_ylim(-1.6, 1.6)
ia.add_patch(Circle((0, 0), 1.55, fc='#fffaf0', ec='#c58b00', lw=1.0, ls=(0, (3, 2))))
ang = np.arctan2(P[1], P[0]); e1 = np.array([np.cos(ang), np.sin(ang)]); e2 = np.array([-e1[1], e1[0]])
for off in np.linspace(-1.15, 1.15, 7):
    half = np.sqrt(max(1.5**2 - off**2, 0)) * 0.9
    a0 = off * e2 - half * e1; a1 = off * e2 + half * e1
    ia.annotate('', xy=a1, xytext=a0, arrowprops=dict(arrowstyle='-|>', color='#9db3d9', lw=0.6, mutation_scale=7))
ia.add_patch(FancyArrowPatch((0, 0), -0.95 * e1, arrowstyle='-|>', mutation_scale=11, color='black', lw=1.4, zorder=7))
ia.text(-1.0 * e1[0] - 0.05, -1.0 * e1[1] - 0.2, r'$\boldsymbol a$', fontsize=9, ha='right', zorder=8)
ia.text(1.2 * e1[0] + 0.05, 1.2 * e1[1] + 0.12, r'$\boldsymbol E$', fontsize=9, color='#3d6aa8', zorder=8)
ia.add_patch(Circle((0, 0), 0.5, color='black', zorder=5))
ia.text(0, -0.8, r'RN black hole $(M,q)$', ha='center', fontsize=8.5, zorder=6, bbox=dict(fc='#fffaf0', ec='none', pad=0.5))
ia.text(0, -1.82, r'near zone (rescaled by $1/\lambda$):'+'\n'+r'RN in a uniform field, accelerating', ha='center', fontsize=8.5, color='#9a6d00')
for (xa, ya) in [(0, 1.55), (0, -1.55)]:
    con = ConnectionPatch(xyA=(xa, ya), coordsA=ia.transData, xyB=(P[0], P[1] + (0.3 if ya > 0 else -0.3)), coordsB=ax.transData, color='#c58b00', lw=0.6, ls=':')
    fig.add_artist(con)
# legend block (bottom right)
lx = 0.675
items = [('black', r'gravity $+$ Lorentz force (test body)'), ('#7b3f9e', r'self-force: gravitational, electromagnetic, coupled'),
         ('#d9534f', r'gravitational waves (quadrupole, two-armed)'), ('#3c9a3c', r'electromagnetic waves (dipole)'),
         ('#444444', r'worldline $\gamma+\lambda Z^{(1)}+\lambda^2Z^{(2)}$'), ('#9cb3d8', r'electric field lines of both charges')]
for k, (c, t_) in enumerate(items):
    yk = 0.235 - 0.046 * k
    fig.add_artist(matplotlib.lines.Line2D([lx, lx + 0.03], [yk, yk], color=c, lw=1.8, transform=fig.transFigure))
    fig.text(lx + 0.04, yk, t_, fontsize=8.4, va='center')
fig.savefig('../figures/setup.pdf', bbox_inches='tight')
import subprocess; subprocess.run(['pdfcrop', '--margins', '4', '../figures/setup.pdf', '../figures/setup.pdf'], check=True, capture_output=True); print('ok')
