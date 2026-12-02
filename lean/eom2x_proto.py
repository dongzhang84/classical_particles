# 第 1 步（在 lean/ 下运行）：按 ChargedBH/Eom2.lean 的定义在 J2 中展开 Lorentz 力方程，结果写入 eom2x_proto_res.pkl。
"""Prototype mirroring the planned Lean definitions: everything in J2 = R[lam]/(lam^3)."""
import sympy as sp, itertools, pickle, sys, time
t0=time.time()
R4=range(4); S3=range(3)
Sy=sp.Symbol
class J:
    __slots__=('c',)
    def __init__(s,c0=0,c1=0,c2=0): s.c=(sp.sympify(c0),sp.sympify(c1),sp.sympify(c2))
    def __add__(s,o): o=o if isinstance(o,J) else J(o); return J(*(a+b for a,b in zip(s.c,o.c)))
    __radd__=__add__
    def __neg__(s): return J(*(-a for a in s.c))
    def __sub__(s,o): return s+(-(o if isinstance(o,J) else J(o)))
    def __rsub__(s,o): return J(o)-s
    def __mul__(s,o):
        if not isinstance(o,J): return J(*(o*a for a in s.c))
        a,b=s.c,o.c
        return J(a[0]*b[0], a[0]*b[1]+a[1]*b[0], a[0]*b[2]+a[1]*b[1]+a[2]*b[0])
    __rmul__=__mul__
    def ex(s): return J(*(sp.expand(a) for a in s.c))
def sm(f,rng=R4):
    r=J()
    for x in rng: r=r+f(x)
    return r
lam=J(0,1,0)
eta=[-1,1,1,1]
# ---- symbols (Lean names)
a=lambda k: Sy(f'a {k}'); ad=lambda k: Sy(f'ad {k}'); E=lambda k: Sy(f'E {k}')
Rm=lambda i,j: Sy(f'Rm {i} {j}'); W=lambda j,i,k: Sy(f'W {j} {i} {k}'); Wd=lambda j,i,k: Sy(f'Wd {j} {i} {k}')
S=lambda i,k,j,l: Sy(f'S {i} {k} {j} {l}'); T=lambda k,l,m: Sy(f'T {k} {l} {m}')
D3=lambda t,s,r,m,n: Sy(f'D {t} {s} {r} {m} {n}')
dE=lambda i,k: Sy(f'dE {i} {k}'); ddE=lambda i,k,l: Sy(f'ddE {i} {k} {l}')
Fs=lambda i,j: Sy(f'Fs {i} {j}'); dFs=lambda i,j,k: Sy(f'dFs {i} {j} {k}'); ddFs=lambda i,j,k,l: Sy(f'ddFs {i} {j} {k} {l}')
h0=lambda m,n: Sy(f'h {m} {n}'); dh=lambda r,m,n: Sy(f'dh {r} {m} {n}'); ddh=lambda s,r,m,n: Sy(f'ddh {s} {r} {m} {n}')
j0=lambda m,n: Sy(f'j {m} {n}'); dj=lambda r,m,n: Sy(f'dj {r} {m} {n}')
f0=lambda m,n: Sy(f'f {m} {n}'); df=lambda r,m,n: Sy(f'df {r} {m} {n}')
k0=lambda m,n: Sy(f'k {m} {n}')
Z1=lambda i: Sy(f'Z1 {i}'); Z1d=lambda i: Sy(f'Z1d {i}'); Z1dd=lambda i: Sy(f'Z1dd {i}')
Z2=lambda i: Sy(f'Z2 {i}'); Z2d=lambda i: Sy(f'Z2d {i}'); Z2dd=lambda i: Sy(f'Z2dd {i}')
qM=Sy('qM')
# ---- Fermi background jets at x=0 (same as FermiCubic, D for the rest)
def jdg(r,m,n): return -2*a(r-1) if (r!=0 and m==0 and n==0) else 0
def jddg(s,r,m,n):
    if s==0 and r==0: return 0
    if s==0: return -2*ad(r-1) if (m==0 and n==0) else 0
    if r==0: return -2*ad(s-1) if (m==0 and n==0) else 0
    k,l=s-1,r-1
    if m==0 and n==0: return -2*a(k)*a(l)-2*Rm(k,l)
    if m==0: return -sp.Rational(2,3)*(W(k,n-1,l)+W(l,n-1,k))
    if n==0: return -sp.Rational(2,3)*(W(k,m-1,l)+W(l,m-1,k))
    return -sp.Rational(1,3)*(S(m-1,k,n-1,l)+S(m-1,l,n-1,k))
def jdddg(t,s,r,m,n):
    nz=[x for x in (t,s,r) if x!=0]; z=3-len(nz)
    if z==0 and m==0 and n==0: return -6*T(t-1,s-1,r-1)
    if z==1 and (m==0)!=(n==0):
        k,l=nz; i=(n if m==0 else m)-1
        return -sp.Rational(2,3)*(Wd(k-1,i,l-1)+Wd(l-1,i,k-1))
    if z==2 and m!=0 and n!=0: return 0
    return D3(t,s,r,m,n)
# background field F_{mu nu}(x): F_{i0}=E_i+dE x+1/2 ddE xx ; F_ij = Fs + dFs x + 1/2 ddFs xx
X=[J(0,Z1(i),Z2(i)) for i in S3]
Xd=[J(1,0,0)]+[J(0,Z1d(i),Z2d(i)) for i in S3]
Xdd=[J(0,Z1dd(i),Z2dd(i)) for i in S3]
def taylor(v0, d1, d2):   # v0 + sum_k d1(k) x^k + 1/2 sum_kl d2(k,l) x^k x^l
    r=J(v0)
    for k in S3: r=r+d1(k)*X[k]
    for k in S3:
        for l in S3: r=r+sp.Rational(1,2)*d2(k,l)*(X[k]*X[l])
    return r
def g_at(m,n): return taylor(eta[m] if m==n else 0, lambda k: jdg(k+1,m,n), lambda k,l: jddg(k+1,l+1,m,n))
def dg_at(r,m,n): return taylor(jdg(r,m,n), lambda k: jddg(k+1,r,m,n), lambda k,l: jdddg(k+1,l+1,r,m,n))
def h_at(m,n): return taylor(h0(m,n), lambda k: dh(k+1,m,n), lambda k,l: ddh(k+1,l+1,m,n))
def dh_at(r,m,n): return taylor(dh(r,m,n), lambda k: ddh(k+1,r,m,n), lambda k,l: 0)
def F_at(m,n):
    if m==0 and n==0: return J()
    if n==0: i=m-1; return taylor(E(i), lambda k: dE(i,k), lambda k,l: ddE(i,k,l))
    if m==0: i=n-1; return -taylor(E(i), lambda k: dE(i,k), lambda k,l: ddE(i,k,l))
    return taylor(Fs(m-1,n-1), lambda k: dFs(m-1,n-1,k), lambda k,l: ddFs(m-1,n-1,k,l))
def f_at(m,n): return taylor(f0(m,n), lambda k: df(k+1,m,n), lambda k,l: 0)
G=[[ (g_at(m,n)+lam*h_at(m,n)+lam*lam*J(j0(m,n))).ex() for n in R4] for m in R4]
dG=[[[ (dg_at(r,m,n)+lam*dh_at(r,m,n)+lam*lam*J(dj(r,m,n))).ex() for n in R4] for m in R4] for r in R4]
Ft=[[ (F_at(m,n)+lam*f_at(m,n)+lam*lam*J(k0(m,n))).ex() for n in R4] for m in R4]
Dm=[[ G[m][n]-(eta[m] if m==n else 0) for n in R4] for m in R4]
EDE=[[ (eta[m]*Dm[m][n]*eta[n]).ex() for n in R4] for m in R4]
Gi=[[ ((eta[m] if m==n else 0) - EDE[m][n] + sm(lambda p: EDE[m][p]*Dm[p][n]*eta[n])).ex() for n in R4] for m in R4]
def Gam(m,b,c): return (sm(lambda s_: Gi[m][s_]*(dG[b][s_][c]+dG[c][s_][b]-dG[s_][b][c]))*sp.Rational(1,2)).ex()
GM=[[[Gam(m,b,c) for c in R4] for b in R4] for m in R4]
print('christoffels', time.time()-t0, file=sys.stderr)
norm=(-sm(lambda al: sm(lambda be: G[al][be]*Xd[al]*Xd[be]))).ex()
dn=norm-J(1)
sq=(J(1)+sp.Rational(1,2)*dn-sp.Rational(1,8)*(dn*dn)).ex()
Fup=[[ sm(lambda s_: Gi[m][s_]*Ft[s_][n]).ex() for n in R4] for m in R4]
res=[]
for i in S3:
    I=i+1
    acc=-sm(lambda al: sm(lambda be: GM[I][al][be]*Xd[al]*Xd[be])) + sm(lambda al: sm(lambda be: GM[0][al][be]*Xd[al]*Xd[be]))*Xd[I]
    lor=qM*sq*(sm(lambda n: Fup[I][n]*Xd[n]) - sm(lambda n: Fup[0][n]*Xd[n])*Xd[I])
    r=(Xdd[i]-acc-lor).ex()
    res.append(r.c)
    print('component',i,[len(sp.Add.make_args(c)) for c in r.c], time.time()-t0, file=sys.stderr)
pickle.dump(res,open('eom2x_proto_res.pkl','wb'))
