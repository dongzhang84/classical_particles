"""Mass constancy at the order needed for second-order motion.

The l = 0 part of the (0i) row of the near-zone linearized equations is the
linearized mass-flux identity: on the flat leading operator, the r^-2 coefficient of n^i E_0i
averaged over the sphere is g1 + k1, the t-coefficient of the 1/r part of h_ij, which is
2 dM_ADM/dt (see mass_flux_identity.py). This script computes the
l = 0 (0i) source built from products of two first-order near-zone fields (uniform
E, B, acceleration a = qE/M, with all gauge parameters of level4_l1 kept) and
finds it zero at every power of r, so dM/dt = 0.  The l = 0 E_00 source is printed
for reference; it is static and is the subject of the l = 0 response in Appendix B.
"""
import sys; sys.path.insert(0, '.')
import sympy as sp, trunc as T
from trunc import nn
import level4_Q as L
from level4_l1 import build
T.set_limits(1,0,2)
h2,A2=L.field2('EBG')
g,A=build(h2,A2)
Ein,Mx=T.einstein_maxwell(g,A)
for key in [(0,0,2),(1,0,2)]:
    for rp in range(-4,2):
        s0=T.sphere_avg(sum(nn[i]*T.radial_part(Ein[0][i+1].get(key,0),rp) for i in range(3)))
        s00=T.sphere_avg(T.radial_part(Ein[0][0].get(key,0),rp))
        if s0!=0 or s00!=0: print(key,'R^%d'%rp,' l0 of n.E_0i:',sp.factor(s0),'  l0 of E_00:',sp.factor(s00))
print('done')
