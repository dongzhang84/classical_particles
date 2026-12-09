"""图 3：Majumdar--Papapetrou 检验（论文 §6.3、§6.4）。
固定 R = 11 m_2（m_2 = e = 1），让大源趋于极端 e_2 -> m_2，比较：
不变量 |B_1|、|B_2|（与约定无关，必须趋于零）；朴素切分下的剩余量 Delta（光滑部分全归正则场）；
MP 适配切分下的剩余量 Delta'（在 psi_1 = 1/sqrt(H)、psi_2 = Phi/sqrt(H) 上切分）。
数据来自 derivations/p1/code/ab_numeric.py、ab_residual_scan.py、ab_rule3p.py（60 位精度）。
运行：python fig_mp_check.py → ../figures/mp_check.pdf"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../../derivations/p1/code'))
import numpy as np, mpmath as mp
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from ab_numeric import coeffs
import ab_residual_scan as naive
import ab_rule3p as adapted
mp.mp.dps = 60
plt.rcParams.update({'text.usetex': True, 'font.family': 'serif', 'font.size': 10})

R = mp.mpf(11)
ds = [mp.mpf(10)**(-k / 2) for k in range(2, 9)]       # e_2 - m_2 from 1e-1 to 1e-4
rows = []
for d in ds:
    Q = 1 + d
    B = coeffs(mp.mpf(1), mp.mpf(1), Q, R - 1, n=4)
    D = naive.residual(Q, R - 1)[0]
    Dp = adapted.residual(Q, R - 1)[0]
    rows.append([float(d), abs(float(B[1])), abs(float(B[2])), abs(float(D)), abs(float(Dp))])
    print([f'{x:.4g}' for x in rows[-1]], flush=True)
rows = np.array(rows)
np.savetxt('../figures/mp_check_data.txt', rows, header='e2-m2  |B1|  |B2|  |Delta|  |Delta_prime|   (R=11, m2=e=1)')
fig, ax = plt.subplots(figsize=(4.4, 3.2))
x = rows[:, 0]
ax.loglog(x, rows[:, 1], 'o-', color='k', ms=3.5, lw=1, label=r'$|B_1|$')
ax.loglog(x, rows[:, 2], 's--', color='k', ms=3.5, lw=1, label=r'$|B_2|$')
ax.loglog(x, rows[:, 3], '^-', color='0.45', ms=4, lw=1, label=r'$|\Delta|$ (naive split)')
ax.loglog(x, rows[:, 4], 'v--', color='0.45', ms=4, lw=1, label=r"$|\Delta'|$ (MP-adapted split)")
ax.set_xlabel(r'$(e_2-m_2)/m_2$')
ax.legend(frameon=False, fontsize=8.5, loc='lower right')
fig.tight_layout()
fig.savefig('../figures/mp_check.pdf', bbox_inches='tight')
print('saved ../figures/mp_check.pdf')
