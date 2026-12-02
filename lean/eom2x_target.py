import sympy as sp, pickle, itertools, sys
sys.path.insert(0,'.')
exec(open('proto.py').read().split('# ---- Fermi background jets')[0].split('t0=time.time()')[1] if False else '')
Sy=sp.Symbol; S3=range(3)
a=lambda k: Sy(f'a {k}'); ad=lambda k: Sy(f'ad {k}'); E=lambda k: Sy(f'E {k}')
Rm=lambda i,j: Sy(f'Rm {i} {j}'); W=lambda j,i,k: Sy(f'W {j} {i} {k}'); Wd=lambda j,i,k: Sy(f'Wd {j} {i} {k}')
T=lambda k,l,m: Sy(f'T {k} {l} {m}')
dE=lambda i,k: Sy(f'dE {i} {k}'); ddE=lambda i,k,l: Sy(f'ddE {i} {k} {l}')
Fs=lambda i,j: Sy(f'Fs {i} {j}'); dFs=lambda i,j,k: Sy(f'dFs {i} {j} {k}')
h=lambda m,n: Sy(f'h {m} {n}'); dh=lambda r,m,n: Sy(f'dh {r} {m} {n}'); ddh=lambda s,r,m,n: Sy(f'ddh {s} {r} {m} {n}')
j=lambda m,n: Sy(f'j {m} {n}'); dj=lambda r,m,n: Sy(f'dj {r} {m} {n}')
f=lambda m,n: Sy(f'f {m} {n}'); df=lambda r,m,n: Sy(f'df {r} {m} {n}'); kk=lambda m,n: Sy(f'k {m} {n}')
Z=lambda i: Sy(f'Z1 {i}'); Zd=lambda i: Sy(f'Z1d {i}')
Z2=lambda i: Sy(f'Z2 {i}'); Z2d=lambda i: Sy(f'Z2d {i}'); Z2dd=lambda i: Sy(f'Z2dd {i}')
qM=Sy('qM')
s3=lambda fn: sum(fn(x) for x in S3)
# operators (spatial i; 4D index of spatial i is i+1)
def K(i,Zv,Zdv): return -s3(lambda jj: Rm(i,jj)*Zv(jj)) + qM*(s3(lambda kq: dE(i,kq)*Zv(kq)) + s3(lambda jj: Fs(i,jj)*Zdv(jj)))
def P(i,hv,dhv,fv): return qM*fv(i+1,0) - a(i)*hv(0,0)/2 - dhv(0,i+1,0) + dhv(i+1,0,0)/2
aZ=s3(lambda x: a(x)*Z(x)); adZ=s3(lambda x: ad(x)*Z(x)); aZd=s3(lambda x: a(x)*Zd(x))
def rhs(i):
    I=i+1
    EMdev=qM*(s3(lambda kq: dE(i,kq)*Z(kq)) + s3(lambda jj: Fs(i,jj)*Zd(jj)))
    NZZ=(2*s3(lambda kq: s3(lambda jj: W(kq,i,jj)*Z(kq)*Zd(jj)))
         + sp.Rational(2,3)*s3(lambda jj: s3(lambda kq: Wd(jj,i,kq)*Z(jj)*Z(kq)))
         - sp.Rational(3,2)*s3(lambda jj: s3(lambda kq: T(i,jj,kq)*Z(jj)*Z(kq)))
         + a(i)/2*s3(lambda jj: s3(lambda kq: Rm(jj,kq)*Z(jj)*Z(kq)))
         + Zd(i)*(adZ+aZd) - a(i)/2*s3(lambda jj: Zd(jj)**2)
         + qM*(s3(lambda kq: s3(lambda l: ddE(i,kq,l)*Z(kq)*Z(l)))/2 + s3(lambda jj: s3(lambda kq: dFs(i,jj,kq)*Z(kq)*Zd(jj))))
         + aZ*EMdev)
    NZh=(s3(lambda jj: Z(jj)*(qM*df(jj+1,I,0) + ddh(I,jj+1,0,0)/2 - ddh(0,jj+1,I,0)))
         + qM*s3(lambda jj: f(I,jj+1)*Zd(jj))
         - s3(lambda jj: Zd(jj)*(dh(jj+1,0,I) - dh(I,0,jj+1) + dh(0,I,jj+1)))
         - Zd(i)*dh(0,0,0)/2
         - s3(lambda kq: h(I,kq+1)*K(kq,Z,Zd))
         - h(0,0)/2*EMdev
         + a(i)*aZ*h(0,0)/2 - a(i)*s3(lambda jj: Z(jj)*dh(jj+1,0,0))/2
         + (adZ+aZd)*h(0,I) - a(i)*s3(lambda jj: Zd(jj)*h(0,jj+1)) + qM*aZ*f(I,0))
    Nhh=(-s3(lambda kq: h(I,kq+1)*P(kq,h,dh,f)) - h(0,I)*dh(0,0,0)/2 - a(i)*h(0,0)**2/8 - qM*h(0,0)*f(I,0)/2)
    return K(i,Z2,Z2d) + P(i,j,dj,kk) + NZZ + NZh + Nhh
res=pickle.load(open('proto_res.pkl','rb'))
asub={a(k): qM*E(k) for k in S3}; asub.update({ad(k): Sy(f'ad {k}') for k in S3})
out=[]
for i in S3:
    d=sp.expand((res[i][2] - (Z2dd(i) - rhs(i))).subs(asub))
    syms=sorted({str(x).split()[0] for x in d.free_symbols})
    print('component',i,'diff terms',len(sp.Add.make_args(d)) if d!=0 else 0, 'symbol families', syms)
    out.append(d)
    print('   c0:',sp.expand(res[i][0].subs(asub)), '  c1 terms:', len(sp.Add.make_args(sp.expand(res[i][1].subs(asub)))))
pickle.dump(out,open('diffs.pkl','wb'))
