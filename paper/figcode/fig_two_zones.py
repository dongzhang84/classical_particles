"""概念图：远区与近区，以及两者在重叠区的对应（论文 §2.2、§2.4）。
(a) 远区：背景时空中的世界线 gamma，物体是半径 ~ lambda 的细管；在时刻 t_0 附近放大。
(b) 近区：坐标 tbar = (t - t_0)/lambda, xbar = x/lambda；零阶是 RN 黑洞 (M, q)，
    外面是一阶的均匀外场 E 与加速度 a；大 rbar 处与远区匹配。
下方：重叠区 lambda << r << 1，即 1 << rbar << 1/lambda；同一个系数 g^[ij] 在远区是第 j 阶、乘 r^{i-j}，
在近区是第 i 阶、乘 rbar^{i-j}。
运行：python fig_two_zones.py → ../figures/two_zones.pdf"""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, FancyArrowPatch, ConnectionPatch
plt.rcParams.update({'text.usetex': True, 'font.family': 'serif', 'font.size': 10,
                     'text.latex.preamble': r'\usepackage{amsmath}'})

fig = plt.figure(figsize=(7.2, 4.0))
axA = fig.add_axes([0.02, 0.30, 0.42, 0.66])
axB = fig.add_axes([0.54, 0.30, 0.44, 0.66])
axC = fig.add_axes([0.02, 0.0, 0.96, 0.24])
for a in (axA, axB, axC):
    a.axis('off')

# ---------- (a) far zone ----------
ax = axA
ax.set_xlim(-2.2, 2.6); ax.set_ylim(-0.3, 4.9); ax.set_aspect('equal')
ts = np.linspace(0, 3.8, 200)
xs = 0.9 + 0.35 * np.sin(0.9 * ts) + 0.15 * ts
ax.plot(xs, ts, color='k', lw=1.3)
ax.fill_betweenx(ts, xs - 0.07, xs + 0.07, color='0.6', lw=0)
ax.text(xs[-1] + 0.12, ts[-1] - 0.1, r'$\gamma$', fontsize=11)
ax.annotate('', xy=(-1.9, 3.9), xytext=(-1.9, -0.2), arrowprops=dict(arrowstyle='->', lw=0.8))
ax.text(-1.78, 3.9, r'$t$', va='top')
ax.annotate('', xy=(2.5, -0.2), xytext=(-1.9, -0.2), arrowprops=dict(arrowstyle='->', lw=0.8))
ax.text(2.45, -0.12, r'$x^i$', ha='right', va='bottom')
k = 95; x0, t0 = xs[k], ts[k]
box = Rectangle((x0 - 0.45, t0 - 0.45), 0.9, 0.9, fill=False, lw=0.9, ls='--')
ax.add_patch(box)
ax.text(x0 + 0.55, t0, r'$t_0$', va='center', fontsize=9)
ax.text(-1.75, 4.75, r'far zone: fixed $(t,x^i)$, $\lambda\to0$', fontsize=9, va='top')
ax.text(-1.75, 4.35, r'background $(g,A)$ $+$ perturbations', fontsize=9, va='top')
ax.text(-1.75, 0.35, r'body: size $\sim\lambda$', fontsize=9)
ax.annotate('', xy=(xs[25] - 0.09, ts[25]), xytext=(0.35, 0.45), arrowprops=dict(arrowstyle='->', lw=0.6))
fig.text(0.02, 0.97, '(a)', va='top')

# ---------- (b) near zone ----------
ax = axB
ax.set_xlim(-3, 3); ax.set_ylim(-3.4, 3.4); ax.set_aspect('equal')
ax.add_patch(Circle((0, 0), 0.55, color='k'))
for rr in (1.1, 1.7, 2.3):
    ax.add_patch(Circle((0, 0), rr, fill=False, lw=0.6, ls=(0, (2, 2)), color='0.55'))
ax.text(0, -0.75, r'RN $(M,q)$', ha='center', va='top', fontsize=9, bbox=dict(fc='w', ec='none', pad=0.6))
for y in (-2.0, -1.5, 1.5, 2.0):
    ax.annotate('', xy=(3.0, y), xytext=(2.1, y), arrowprops=dict(arrowstyle='->', lw=0.8, color='0.3'))
ax.text(2.55, 2.25, r'$\boldsymbol E,\ \boldsymbol a$', ha='center', fontsize=9)
ax.text(-2.95, 3.35, r'near zone: fixed $(\bar t,\bar x^i)$, $\lambda\to0$', fontsize=9, va='top')
ax.text(-2.95, -3.35, r'$\bar t=(t-t_0)/\lambda,\ \ \bar x^i=x^i/\lambda$', fontsize=9)
ax.annotate('', xy=(-2.25, 0.0), xytext=(-0.6, 0.0), arrowprops=dict(arrowstyle='->', lw=0.7))
ax.text(-1.45, 0.1, r'$\bar r$', ha='center', va='bottom', fontsize=9)
fig.text(0.54, 0.97, '(b)', va='top')
# magnification connector
con = ConnectionPatch(xyA=(x0 + 0.45, t0 + 0.45), coordsA=axA.transData,
                      xyB=(-2.4, 2.4), coordsB=axB.transData, lw=0.6, ls='--', color='0.4')
fig.add_artist(con)
con = ConnectionPatch(xyA=(x0 + 0.45, t0 - 0.45), coordsA=axA.transData,
                      xyB=(-2.4, -2.4), coordsB=axB.transData, lw=0.6, ls='--', color='0.4')
fig.add_artist(con)

# ---------- overlap ----------
ax = axC
ax.set_xlim(0, 1); ax.set_ylim(0, 1)
ax.text(0.5, 0.82, r'overlap: $\lambda\ll r\ll1$, i.e.\ $1\ll\bar r\ll1/\lambda$', ha='center', fontsize=10)
ax.text(0.5, 0.48, r'$g=\displaystyle\sum_{i,j}\alpha^i\beta^j g^{[ij]},\qquad \alpha=r=\lambda\bar r,\quad \beta=\lambda/r=1/\bar r$',
        ha='center', fontsize=10)
ax.text(0.5, 0.12, r'the same coefficient $g^{[ij]}$: far zone order $n=j$, times $r^{\,i-j}$\quad$\Longleftrightarrow$\quad near zone order $m=i$, times $\bar r^{\,i-j}$',
        ha='center', fontsize=10)

fig.savefig('../figures/two_zones.pdf', bbox_inches='tight')
print('saved ../figures/two_zones.pdf')
