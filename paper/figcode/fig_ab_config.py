"""图 1：Alekseev--Belinski 平衡构型示意（论文 §6.1）。图上文字为英文，用 LaTeX 排版。
左：物理图像——小的非极端带电黑洞静止在大的 RN 裸奇点外，无支杆；标出所用的不变量。
右：Weyl 坐标 (rho, z) 中的表示——小黑洞的视界是 z 轴上一段长 2 sigma_1 的棒，
大源 sigma_2^2 = m_2^2 - e_2^2 < 0，没有视界；两源中心的 Weyl 距离为 ell。
运行：python fig_ab_config.py  → ../figures/ab_config.pdf"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Circle, FancyArrowPatch
import numpy as np

# 图上文字全用英文，用 LaTeX 排版（Computer Modern），与正文公式字体一致
plt.rcParams.update({'text.usetex': True, 'font.family': 'serif', 'font.size': 10,
                     'text.latex.preamble': r'\usepackage{amsmath}'})

fig, (axL, axR) = plt.subplots(1, 2, figsize=(7.2, 3.1), gridspec_kw={'width_ratios': [1.15, 1]})

# ---------- 左：物理图像 ----------
ax = axL
ax.set_xlim(-0.5, 10.5); ax.set_ylim(-3.2, 3.2); ax.set_aspect('equal'); ax.axis('off')
# 大源：裸奇点（中心一点，周围画几个等势面示意）
xs = 2.0
for rr, a in [(2.2, .18), (1.5, .28), (0.9, .4)]:
    ax.add_patch(Circle((xs, 0), rr, fill=False, lw=.8, ls=(0, (3, 2)), color='0.45', alpha=1))
ax.plot(xs, 0, marker='*', ms=11, color='k')
ax.text(xs, -2.75, r'large source: RN naked singularity' '\n' r'($e_2>m_2$; dashed: equipotentials)' '\n' r'total mass $M_{\rm tot}$, total charge $Q_{\rm tot}$',
        ha='center', va='top', fontsize=8.5)
# 小黑洞
xb = 7.9
ax.add_patch(Circle((xb, 0), 0.55, color='k'))
ax.add_patch(Circle((xb, 0), 0.55, fill=False, lw=1.2, color='k'))
ax.text(xb, 0.95, r'small black hole', ha='center', va='bottom', fontsize=9)
ax.text(xb, -0.85, r'horizon area $A_1$, charge $e_1$,' '\n' r'surface gravity $\kappa_1$' '\n' r'$\Rightarrow$ local mass $\mu$, redshift $N$', ha='center', va='top', fontsize=8.5, linespacing=1.5)
# 两个力：引力指向大源（左），电斥力背离大源（右）
ax.annotate('', xy=(xb - 2.0, 0), xytext=(xb - 0.7, 0), arrowprops=dict(arrowstyle='->', lw=1.0))
ax.text(xb - 1.35, 0.18, r'gravity', ha='center', va='bottom', fontsize=8)
ax.annotate('', xy=(xb + 2.0, 0), xytext=(xb + 0.7, 0), arrowprops=dict(arrowstyle='->', lw=1.0))
ax.text(xb + 1.35, 0.18, r'repulsion', ha='center', va='bottom', fontsize=8)
ax.text(5.1, 2.6, r'static equilibrium, no strut', ha='center', fontsize=9)


# ---------- 右：Weyl 坐标 ----------
ax = axR
ax.set_xlim(-0.6, 3.6); ax.set_ylim(-0.6, 9.6); ax.axis('off')
ax.annotate('', xy=(0, 9.4), xytext=(0, -0.4), arrowprops=dict(arrowstyle='->', lw=0.9))
ax.annotate('', xy=(3.4, 0), xytext=(-0.2, 0), arrowprops=dict(arrowstyle='->', lw=0.9))
ax.text(0.12, 9.35, r'$z$', va='top'); ax.text(3.35, -0.12, r'$\rho$', va='top', ha='right')
# 大源（点，sigma_2^2<0）
z2 = 1.6
ax.plot(0, z2, marker='*', ms=11, color='k', clip_on=False)
ax.text(0.35, z2, r'large source: $\sigma_2^2=m_2^2-e_2^2<0$,' '\n' r'no horizon', va='center', fontsize=8.5)
# 小黑洞的棒
z1, s1 = 7.2, 0.9
ax.plot([0, 0], [z1 - s1, z1 + s1], lw=5, color='k', solid_capstyle='butt', clip_on=False)
ax.text(0.35, z1 + 0.2, r'horizon of the small hole:' '\n' r'rod of length $2\sigma_1$, $\sigma_1^2=m_1^2-e_1^2$', va='center', fontsize=8.5)
ax.plot(0, z1, marker='o', ms=3.2, color='w', zorder=5, clip_on=False)
# 距离 ell
ax.annotate('', xy=(-0.35, z1), xytext=(-0.35, z2), arrowprops=dict(arrowstyle='<->', lw=0.9))
ax.text(-0.45, 0.5 * (z1 + z2), r'$\ell$', ha='right', va='center', fontsize=11)
ax.plot([-0.45, -0.02], [z1, z1], lw=0.5, color='0.4'); ax.plot([-0.45, -0.02], [z2, z2], lw=0.5, color='0.4')


fig.tight_layout(w_pad=1.0)
for a_, lab in ((axL, '(a)'), (axR, '(b)')):
    bb = a_.get_position(); fig.text(bb.x0, 0.97, lab, fontsize=10, va='top')
fig.savefig('../figures/ab_config.pdf', bbox_inches='tight')
fig.savefig('../figures/ab_config.png', dpi=200, bbox_inches='tight')
print('saved ../figures/ab_config.pdf')
