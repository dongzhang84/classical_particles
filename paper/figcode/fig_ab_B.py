"""图 2：AB 平衡的不变量 B_1、B_2 随距离的变化（论文 §6.1）。
B = 精确平衡 / Bonnor 检验体平衡 = 1 + B_1 eps + B_2 eps^2 + ...，e_1 = eps e，取 m_2 = e = 1。
B_1 用闭式（论文 (ABB1)），B_2 用 60 位精度的数值展开（derivations/p1/code/ab_numeric.py）。
运行：python fig_ab_B.py → ../figures/ab_B.pdf"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../derivations/p1/code'))
import numpy as np, mpmath as mp
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, NullFormatter
from ab_numeric import coeffs
mp.mp.dps = 60
plt.rcParams.update({'text.usetex': True, 'font.family': 'serif', 'font.size': 10})

def B1(e2, R, m2=1.0, e=1.0):
    return e * m2 * R**2 * (e2**2 - m2**2) * (R - m2) / (e2 * (e2**2 - m2 * R)**3)

E2 = [1.2, 1.5, 2.0]
styles = ['-', '--', ':']
Rs = np.geomspace(10, 400, 40)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.0, 2.8))
for e2, ls in zip(E2, styles):
    b1 = np.array([B1(e2, R) for R in Rs])
    b2 = np.array([float(coeffs(mp.mpf(1), mp.mpf(1), mp.mpf(str(e2)), mp.mpf(R) - 1, n=4)[2]) for R in Rs])
    assert (b1 < 0).all() and (b2 > 0).all()     # signs used in the axis labels
    a1.plot(Rs, -b1, ls, color='k', lw=1.2, label=rf'$e_2/m_2={e2}$')
    a2.plot(Rs, b2, ls, color='k', lw=1.2, label=rf'$e_2/m_2={e2}$')
    # closed-form check of the numerics for B_1
    c = coeffs(mp.mpf(1), mp.mpf(1), mp.mpf(str(e2)), mp.mpf(11) - 1, n=4)
    assert abs(float(c[1]) - B1(e2, 11.0)) < 1e-8
for ax, lab in ((a1, r'$-B_1$'), (a2, r'$B_2$')):
    ax.set_xscale('log'); ax.set_yscale('log'); ax.set_xlabel(r'$R/m_2$'); ax.set_ylabel(lab)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: rf'${v:g}$'))
    ax.yaxis.set_minor_formatter(NullFormatter())
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: rf'${v:g}$'))
a1.legend(frameon=False, fontsize=9)
a1.set_title(r'(a) first order', fontsize=10, loc='left')
a2.set_title(r'(b) second order', fontsize=10, loc='left')
a1.set_yticks([0.4, 0.6, 1, 2, 4, 6]); a2.set_yticks([0.5, 1, 2, 5, 10, 20, 50])
fig.tight_layout()
fig.savefig('../figures/ab_B.pdf', bbox_inches='tight')
print('saved ../figures/ab_B.pdf')
