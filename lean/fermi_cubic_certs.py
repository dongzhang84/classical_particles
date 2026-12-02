# 生成 ChargedBH/FermiCubic.lean 的 linear_combination 证书（certs.pkl）。之后运行 fermi_cubic_mklean.py。
import sympy as sp, itertools, sys
R4=range(4); S3=range(3)
eta=[-1,1,1,1]
def Sym(n): return sp.Symbol(n)
# Lean-named generic jet symbols
dg=lambda r,m,n: Sym(f'dg {r} {m} {n}')
ddg=lambda s,r,m,n: Sym(f'ddg {s} {r} {m} {n}')
dddg=lambda t,s,r,m,n: Sym(f'dddg {t} {s} {r} {m} {n}')
GL=lambda d,b,c:(dg(b,d,c)+dg(c,d,b)-dg(d,b,c))/2
GU=lambda a,b,c:eta[a]*GL(a,b,c)
dGU=lambda k,a,b,c:eta[a]*((ddg(k,b,a,c)+ddg(k,c,a,b)-ddg(k,a,b,c))/2-sum(dg(k,a,p)*GU(p,b,c) for p in R4))
Riem=lambda a,b,c,d:(ddg(b,c,a,d)+ddg(a,d,b,c)-ddg(a,c,b,d)-ddg(b,d,a,c))/2+sum(eta[e]*(GU(e,b,c)*GU(e,a,d)-GU(e,b,d)*GU(e,a,c)) for e in R4)
def dRiem(k,a,b,c,d):
    s=(dddg(k,b,c,a,d)+dddg(k,a,d,b,c)-dddg(k,a,c,b,d)-dddg(k,b,d,a,c))/2
    s+=sum(dg(k,e,f)*(GU(e,b,c)*GU(f,a,d)-GU(e,b,d)*GU(f,a,c)) for e in R4 for f in R4)
    s+=sum(eta[e]*(dGU(k,e,b,c)*GU(e,a,d)+GU(e,b,c)*dGU(k,e,a,d)-dGU(k,e,b,d)*GU(e,a,c)-GU(e,b,d)*dGU(k,e,a,c)) for e in R4)
    return s
def nab(k,a,b,c,d):
    s=dRiem(k,a,b,c,d)
    for e in R4:
        s-=GU(e,k,a)*Riem(e,b,c,d)+GU(e,k,b)*Riem(a,e,c,d)+GU(e,k,c)*Riem(a,b,e,d)+GU(e,k,d)*Riem(a,b,c,e)
    return s
a=lambda k: Sym(f'a {k}'); ad=lambda k: Sym(f'ad {k}')
E=lambda k,l: Sym(f'E {k} {l}'); Ed=lambda k,l: Sym(f'Ed {k} {l}')
W=lambda j,i,k: Sym(f'W {j} {i} {k}'); Wd=lambda j,i,k: Sym(f'Wd {j} {i} {k}')
S=lambda i,k,j,l: Sym(f'S {i} {k} {j} {l}')
T=lambda k,l,m: Sym(f'T {k} {l} {m}')
sub={}
for r in R4:
  for m in R4:
    for n in R4:
      v=0
      if r>0 and m==0 and n==0: v=-2*a(r-1)
      sub[dg(r,m,n)]=v
for s in R4:
 for r in R4:
  for m in R4:
   for n in R4:
    v=0
    if s==0 and r==0: v=0
    elif (s==0)!=(r==0):
        k=(s if r==0 else r)-1
        if m==0 and n==0: v=-2*ad(k)
    else:
        k,l=s-1,r-1
        if m==0 and n==0: v=-2*a(k)*a(l)-2*E(k,l)
        elif (m==0)!=(n==0):
            i=(n if m==0 else m)-1; v=-sp.Rational(2,3)*(W(k,i,l)+W(l,i,k))
        else: v=-sp.Rational(1,3)*(S(m-1,k,n-1,l)+S(m-1,l,n-1,k))
    sub[ddg(s,r,m,n)]=v
for t in R4:
 for s in R4:
  for r in R4:
   for m in R4:
    for n in R4:
     idx=(t,s,r); z=idx.count(0); sp_=[x-1 for x in idx if x>0]; v=None
     if z==0 and m==0 and n==0: v=-6*T(*sp_)
     elif z==1 and ((m==0)!=(n==0)):
        k,l=sp_; i=(n if m==0 else m)-1; v=-sp.Rational(2,3)*(Wd(k,i,l)+Wd(l,i,k))
     elif z==2 and m>0 and n>0: v=0
     if v is not None: sub[dddg(t,s,r,m,n)]=v
# symmetry relations (name, lean instance string, expression lhs-rhs)
rels=[]
for k in S3:
  for l in S3:
    rels.append((f'hE {k} {l}', E(k,l)-E(l,k)))
for k,l,m in itertools.product(S3,repeat=3):
    rels.append((f'hT1 {k} {l} {m}', T(k,l,m)-T(l,k,m))); rels.append((f'hT2 {k} {l} {m}', T(k,l,m)-T(k,m,l)))
for j,i,k in itertools.product(S3,repeat=3):
    rels.append((f'hWa {j} {i} {k}', Wd(j,i,k)+Wd(j,k,i))); rels.append((f'hWc {j} {i} {k}', Wd(j,i,k)+Wd(i,k,j)+Wd(k,j,i)))
for i,k,j,l in itertools.product(S3,repeat=4):
    rels.append((f'hS1 {i} {k} {j} {l}', S(i,k,j,l)+S(k,i,j,l))); rels.append((f'hS2 {i} {k} {j} {l}', S(i,k,j,l)+S(i,k,l,j)))
    rels.append((f'hS3 {i} {k} {j} {l}', S(i,k,j,l)-S(j,l,i,k))); rels.append((f'hS4 {i} {k} {j} {l}', S(i,k,j,l)+S(i,j,l,k)+S(i,l,k,j)))
mons=[sp.Integer(1)]+[a(k) for k in S3]
out={}
for i,j,k in itertools.product(S3,repeat=3):
    I,J,K=i+1,j+1,k+1
    lhs=sp.expand(((nab(K,0,I,0,J)+nab(I,0,J,0,K)+nab(J,0,K,0,I))/3).xreplace(sub))
    rhs=3*T(i,j,k)-sp.Rational(4,3)*(a(k)*E(i,j)+a(i)*E(j,k)+a(j)*E(k,i))
    res=sp.expand(lhs-rhs)
    if res==0: out[(i,j,k)]=[]; continue
    fs=res.free_symbols
    use=[r for r in rels if r[1].free_symbols & fs]
    cs=[]; expr=res
    for ri,(nm,rel) in enumerate(use):
        for mi,mo in enumerate(mons):
            c=sp.Symbol(f'c_{ri}_{mi}'); cs.append((c,nm,mo)); expr-= c*mo*rel
    expr=sp.expand(expr)
    eqs=sp.Poly(expr,*sorted(expr.free_symbols-{c for c,_,_ in cs},key=str)).coeffs()
    sol=sp.solve(eqs,[c for c,_,_ in cs],dict=True)
    assert sol, (i,j,k)
    sol=sol[0]
    cert=[]
    for c,nm,mo in cs:
        v=sol.get(c,c).subs({cc:0 for cc,_,_ in cs})
        if v!=0: cert.append((v*mo,nm))
    out[(i,j,k)]=cert
    print((i,j,k),len(cert),file=sys.stderr)
import pickle; pickle.dump(out,open('fermi_cubic_certs.pkl','wb'))
