"""Fig. 1 (setup.pdf, shared by both versions), 3D feel: the orbital plane seen obliquely with perspective; shaded black-hole spheres;
computed field lines of two like charges in the plane; GW (red) and EM (green, dashed) wavefronts; labels on the figure."""
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, Ellipse, ConnectionPatch
from matplotlib.collections import LineCollection
plt.rcParams.update({'text.usetex': True, 'font.family': 'serif', 'font.size': 10,
                     'text.latex.preamble': r'\usepackage{amsmath,amssymb}'})
Q, q = 1.0, 0.06; P = np.array([1.78, 0.76]); R0 = np.linalg.norm(P)
TILT, PERS = 0.42, 0.07
def pr(x, y):
    x, y = np.asarray(x, float), np.asarray(y, float); s = 1.0 / (1.0 + PERS * y)
    return x * s, TILT * y * s
def E(p):
    d2 = p - P
    return Q * p / np.linalg.norm(p)**3 + q * d2 / np.linalg.norm(d2)**3
def line(start, h=0.012, nmax=1200, rmax=5.2):
    pts = [np.array(start, float)]; y = pts[0]; f = lambda y: E(y) / np.linalg.norm(E(y))
    for _ in range(nmax):
        k1 = f(y); k2 = f(y + h/2*k1); k3 = f(y + h/2*k2); k4 = f(y + h*k3)
        y = y + h/6*(k1 + 2*k2 + 2*k3 + k4); pts.append(y)
        if np.linalg.norm(y) > rmax or np.linalg.norm(y - P) < 0.05: break
    return np.array(pts).T
fig = plt.figure(figsize=(7.3, 4.5))
ax = fig.add_axes([0.0, 0.12, 0.64, 0.88]); ax.set_aspect('equal'); ax.axis('off')
ax.set_xlim(-4.6, 4.6); ax.set_ylim(-2.35, 2.95)
def plot2(x, y, **kw):
    X, Y = pr(x, y); ax.plot(X, Y, **kw)
def fade(x, y, color, a_of, lw=1.0, z=2):
    X, Y = pr(x, y); pts = np.array([X, Y]).T.reshape(-1, 1, 2); seg = np.concatenate([pts[:-1], pts[1:]], axis=1)
    c = np.array([matplotlib.colors.to_rgba(color)] * len(seg)); c[:, 3] = a_of[:-1]
    ax.add_collection(LineCollection(seg, colors=c, linewidths=lw, zorder=z))
# the plane: faint polar grid for depth
for r in [1, 2, 3, 4, 5]:
    t = np.linspace(0, 2*np.pi, 300); plot2(r*np.cos(t), r*np.sin(t), color='#e4e4e4', lw=0.6, zorder=0)
for a in np.linspace(0, np.pi, 6, endpoint=False):
    plot2([-5*np.cos(a), 5*np.cos(a)], [-5*np.sin(a), 5*np.sin(a)], color='#ececec', lw=0.6, zorder=0)
# wavefronts
lg = 0.62
for arm in range(2):
    th = np.linspace(0, 6*np.pi, 3000); r = 2.95 + lg*th/np.pi
    fade(r*np.cos(th + arm*np.pi + 0.4), r*np.sin(th + arm*np.pi + 0.4), '#d9534f', 0.6*2.95/r)
th = np.linspace(0, 6*np.pi, 4000); r = 2.95 + 2*lg*th/(2*np.pi) + lg/2
xe, ye = r*np.cos(th + 1.2), r*np.sin(th + 1.2)
L = np.concatenate([[0], np.cumsum(np.hypot(np.diff(xe), np.diff(ye)))]); on = (L % 0.3) < 0.18
fade(np.where(on, xe, np.nan), np.where(on, ye, np.nan), '#2e8b2e', 0.75*2.95/r, lw=1.1)
# field lines
for a in np.linspace(0, 2*np.pi, 20, endpoint=False):
    y = line(0.45*np.array([np.cos(a), np.sin(a)])); plot2(y[0], y[1], color='#b4c6e6', lw=0.6, zorder=1)
for a in np.linspace(0, 2*np.pi, 5, endpoint=False):
    y = line(P + 0.1*np.array([np.cos(a), np.sin(a)])); plot2(y[0], y[1], color='#9db3d9', lw=0.6, zorder=1)
# orbit, fading into the past
t = np.linspace(-1.25*np.pi, 0.3*np.pi, 700); rr = R0*(1 - 0.05*t); ang0 = np.arctan2(P[1], P[0])
xo, yo = rr*np.cos(ang0 + t), rr*np.sin(ang0 + t)
fade(xo, yo, '#333333', np.linspace(0.08, 1.0, len(xo)), lw=1.4, z=3)
X, Y = pr(xo[-3:], yo[-3:]); ax.add_patch(FancyArrowPatch((X[0], Y[0]), (X[-1], Y[-1]), arrowstyle='-|>', mutation_scale=10, color='#333333', zorder=3))
# shaded spheres (black holes) with a faint glow
def sphere(cx, cy, rad, z=6):
    X, Y = pr(cx, cy); s = 1.0/(1.0 + PERS*cy); R = rad*s
    ax.add_patch(Ellipse((X, Y - 0.55*R), 2.2*R, 0.5*R, color='black', alpha=0.12, zorder=z-1, lw=0))
    n = 200; g = np.linspace(-1, 1, n); GX, GY = np.meshgrid(g, g); RR = np.hypot(GX, GY)
    lx, ly = -0.45, 0.55; nz = np.sqrt(np.clip(1 - RR**2, 0, 1)); shade = np.clip(lx*GX + ly*GY + 0.7*nz, 0, 1)
    img = np.zeros((n, n, 4)); v = 0.04 + 0.30*shade**3
    img[..., 0] = v; img[..., 1] = v; img[..., 2] = v*1.08; img[..., 3] = (RR <= 1).astype(float)
    ax.imshow(img, extent=(X - R, X + R, Y - R, Y + R), origin='lower', zorder=z, interpolation='bilinear')
    ax.add_patch(Circle((X, Y), R*1.18, color='#9aa7bd', alpha=0.25, lw=0, zorder=z-1))
    return X, Y, R
sphere(0, 0, 0.62)
Xb, Yb, Rb = sphere(P[0], P[1], 0.13, z=8)
# forces at the small hole (in-plane vectors, projected)
u = -P/R0; v = np.array([-P[1], P[0]])/R0
def arrow_plane(vec, L, color, z=9):
    X1, Y1 = pr(P[0] + L*vec[0], P[1] + L*vec[1])
    ax.add_patch(FancyArrowPatch((Xb, Yb), (X1, Y1), arrowstyle='-|>', mutation_scale=11, color=color, lw=1.6, zorder=z))
    return X1, Y1
fx, fy = arrow_plane(u, 0.75, 'black'); sx, sy = arrow_plane(-v, 0.5, '#7b3f9e')
# near-zone ring (a circle in the plane)
t = np.linspace(0, 2*np.pi, 200); plot2(P[0] + 0.3*np.cos(t), P[1] + 0.3*np.sin(t), color='#c58b00', lw=1.0, ls=(0, (3, 2)), zorder=7)
WB = dict(fc='white', ec='none', pad=1.0, alpha=0.85)
def lab(txt, xy, xyt, color='black', ha='left', fs=9):
    ax.annotate(txt, xy=xy, xytext=xyt, fontsize=fs, color=color, ha=ha, va='center', zorder=12, bbox=WB,
                arrowprops=dict(arrowstyle='-', color=color, lw=0.6, shrinkA=0, shrinkB=2))
lab(r'large charged black hole', pr(0, -0.55), (0.0, -1.2), ha='center')
lab(r'small charged black hole', (Xb + 0.06, Yb + 0.06), (2.15, 1.25), ha='center')
lab(r'test-body force: gravity $+\;q\boldsymbol E$', (fx, fy), (0.2, 1.75), ha='center')
lab(r'self-force', (sx, sy), (2.4, -0.35), color='#7b3f9e', ha='left')
gx, gy = pr(3.4*np.cos(0.4 + 0.15), 3.4*np.sin(0.4 + 0.15)); lab(r'gravitational waves', (gx, gy), (3.0, 2.3), color='#c0392b', ha='center')
ex, ey = pr(-3.9, -1.0); lab(r'electromagnetic waves', (ex, ey), (-3.0, -2.05), color='#2e7d2e', ha='center')
wx, wy = pr(xo[150], yo[150]); lab(r'worldline $\gamma+\lambda Z^{(1)}+\lambda^2Z^{(2)}$', (wx, wy), (-2.9, 1.35), color='#333333', ha='center')
# inset: near zone
ia = fig.add_axes([0.665, 0.22, 0.32, 0.76]); ia.set_aspect('equal'); ia.axis('off'); ia.set_xlim(-1.6, 1.6); ia.set_ylim(-2.25, 1.6)
ia.add_patch(Circle((0, 0), 1.55, fc='#fffaf0', ec='#c58b00', lw=1.0, ls=(0, (3, 2))))
ang = np.arctan2(P[1], P[0]); e1 = np.array(pr(np.cos(ang), np.sin(ang))); e1 = e1/np.linalg.norm(e1); e2 = np.array([-e1[1], e1[0]])
for off in np.linspace(-1.15, 1.15, 7):
    half = np.sqrt(max(1.5**2 - off**2, 0))*0.9; a0 = off*e2 - half*e1; a1 = off*e2 + half*e1
    ia.annotate('', xy=a1, xytext=a0, arrowprops=dict(arrowstyle='-|>', color='#9db3d9', lw=0.6, mutation_scale=7))
n = 200; g = np.linspace(-1, 1, n); GX, GY = np.meshgrid(g, g); RR = np.hypot(GX, GY)
nz = np.sqrt(np.clip(1 - RR**2, 0, 1)); shade = np.clip(-0.45*GX + 0.55*GY + 0.7*nz, 0, 1); img = np.zeros((n, n, 4)); vv = 0.04 + 0.30*shade**3
img[..., 0] = vv; img[..., 1] = vv; img[..., 2] = vv*1.08; img[..., 3] = (RR <= 1).astype(float)
ia.imshow(img, extent=(-0.5, 0.5, -0.5, 0.5), origin='lower', zorder=5)
ia.add_patch(FancyArrowPatch((0, 0), -0.95*e1, arrowstyle='-|>', mutation_scale=11, color='black', lw=1.4, zorder=7))
ia.text(-1.02*e1[0] - 0.05, -1.02*e1[1] - 0.2, r'$\boldsymbol a$', fontsize=9.5, ha='right', zorder=8)
ia.text(1.22*e1[0], 1.22*e1[1] + 0.12, r'$\boldsymbol E$', fontsize=9.5, color='#3d6aa8', zorder=8)
ia.text(0, -0.8, r'RN black hole $(M,q)$', ha='center', fontsize=8.8, zorder=8, bbox=dict(fc='#fffaf0', ec='none', pad=0.5))
ia.text(0, -2.0, r'near zone (rescaled by $1/\lambda$):'+'\n'+r'RN in a uniform field, accelerating', ha='center', fontsize=8.8, color='#9a6d00')
for ya in (1.55, -1.55):
    fig.add_artist(ConnectionPatch(xyA=(0, ya), coordsA=ia.transData, xyB=(Xb, Yb + (0.13 if ya > 0 else -0.13)), coordsB=ax.transData, color='#c58b00', lw=0.6, ls=':'))
# legend (line styles as drawn in the figure)
lg_ = fig.add_axes([0.03, 0.03, 0.95, 0.15]); lg_.axis('off'); lg_.set_xlim(0, 1); lg_.set_ylim(0, 1)
rows = [('arrow', 'black', r'gravity $+$ Lorentz force (test body)'),
        ('arrow', '#7b3f9e', r'self-force: gravitational, electromagnetic, coupled'),
        ('solid', '#333333', r'worldline $\gamma+\lambda Z^{(1)}+\lambda^2Z^{(2)}$'),
        ('solid', '#d9534f', r'gravitational waves (quadrupole, two-armed)'),
        ('dashed', '#2e8b2e', r'electromagnetic waves (dipole)'),
        ('solid', '#9db3d9', r'electric field lines of both charges')]
for k, (kind, c, t_) in enumerate(rows):
    x0 = 0.0 if k < 3 else 0.5; yk = 0.85 - 0.33 * (k % 3)
    if kind == 'arrow':
        lg_.add_patch(FancyArrowPatch((x0, yk), (x0 + 0.045, yk), arrowstyle='-|>', mutation_scale=9, color=c, lw=1.5))
    else:
        lg_.plot([x0, x0 + 0.045], [yk, yk], color=c, lw=1.6, ls=(0, (3, 1.8)) if kind == 'dashed' else '-')
    lg_.text(x0 + 0.06, yk, t_, fontsize=8.2, va='center')
fig.savefig('../figures/setup.pdf', bbox_inches='tight')
import subprocess; subprocess.run(['pdfcrop', '--margins', '4', '../figures/setup.pdf', '../figures/setup.pdf'], check=True, capture_output=True); print('ok')
