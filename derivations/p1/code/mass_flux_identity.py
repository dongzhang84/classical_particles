"""Flat linearized identity used in mass_flux_l0.py and in Sec. 5.3 of the paper.

Most general l = 0, time-odd near-zone ansatz on the flat leading operator:
  h00 = t*alpha(r),  h0i = n_i*beta(r),  hij = t*(gamma(r) d_ij + kappa(r) n_i n_j),
with gamma = g1/r + g2 and kappa = k1/r + k2.  The script prints r^2 G_0r and
finds r*k2 + g1 + k1: it does not involve alpha or beta, only the spatial metric.
The k2 term is a t*r^0 piece of h_ij, not of the t/r form of a mass rate, and is
absent under the near-zone asymptotics used here.  The script then computes the
ADM mass of the spatial metric g1/r d_ij + k1/r n_i n_j and finds (g1 + k1)/2, so
the t-coefficient obeys g1 + k1 = 2 dM_ADM/dt, i.e. r^2 G_0r = 2 dM/dt.
"""
import sympy as sp
t,x,y,z=sp.symbols('t x y z',real=True); X=[t,x,y,z]
r=sp.sqrt(x**2+y**2+z**2); n=[x/r,y/r,z/r]
mu=sp.Symbol('mu'); a1,a2,b0,b1,b2,g1,g2,k1,k2=sp.symbols('a1 a2 b0 b1 b2 g1 g2 k1 k2')
alpha=2*mu/r+a1+a2*r; beta=b0+b1/r+b2*r; gam=g1/r+g2; kap=k1/r+k2
eta=sp.diag(-1,1,1,1)
h=sp.zeros(4)
h[0,0]=t*alpha
for i in range(3):
    h[0,i+1]=h[i+1,0]=n[i]*beta
    for j in range(3): h[i+1,j+1]=t*(gam*(1 if i==j else 0)+kap*n[i]*n[j])
d=lambda f,m: sp.diff(f,X[m])
up=lambda a: eta[a,a]
# linearized Ricci: R_ab = 1/2(d_c d_a h^c_b + d_c d_b h^c_a - box h_ab - d_a d_b h)
htr=sum(up(c)*h[c,c] for c in range(4))
def R(a,b):
    s=0
    for c in range(4):
        s+=d(d(up(c)*h[c,b],a),c)+d(d(up(c)*h[c,a],b),c)-up(c)*d(d(h[a,b],c),c)
    return (s-d(d(htr,a),b))/2
Rs=sum(up(c)*R(c,c) for c in range(4))
G0=[sp.simplify(R(0,i+1)) for i in range(3)]   # eta_0i=0, so G_0i=R_0i
G0r=sp.simplify(sum(G0[i]*n[i] for i in range(3)))
# evaluate on the z axis (spherical symmetry) -> r^2 G_0r
val=sp.simplify((G0r*r**2).subs({x:0,y:0}).subs(z,sp.Symbol('R',positive=True)))
print('r^2 G_0r =',sp.expand(val))

# ADM mass of the spatial metric h_ij = g1/r d_ij + k1/r n_i n_j:
# M = (1/16 pi) oint (d_j h_ij - d_i h_jj) dS_i, evaluated on a sphere of radius R.
xs=[x,y,z]
hij=[[g1/r*(1 if i==j else 0)+k1/r*n[i]*n[j] for j in range(3)] for i in range(3)]
htr=sum(hij[i][i] for i in range(3))
flux=sum(n[i]*(sum(sp.diff(hij[i][j],xs[j]) for j in range(3))-sp.diff(htr,xs[i])) for i in range(3))
Rr=sp.Symbol('R',positive=True)
fz=sp.simplify((flux*r**2).subs({x:0,y:0}).subs(z,Rr))   # spherically symmetric
print('ADM mass =', sp.simplify(4*sp.pi*fz/(16*sp.pi)))
