# 第 1 步（在 lean/ 下运行）：三块（标量、矢量、对称张量）的消元与证书，写入 iso_cert_*.pkl。
import sympy as sp, itertools, pickle, sys
from iso_gen import *
srt=lambda *t: tuple(sorted(t))
A=lambda k,l: sp.Symbol(f'A {k} {l}')
A3=lambda k,x,y,z: sp.Symbol(f'A3 {k} {x} {y} {z}')
rd3=lambda k,l,m,p: A3(k,*srt(l,m,p))
unk=[A(k,l) for k in S3 for l in S3]+sorted({A3(k,*srt(l,m,p)) for k in S3 for l in S3 for m in S3 for p in S3},key=str)
eqs=[];names=[]
for a,k,l in itertools.product(S3,repeat=3):
    eqs.append(sum(eps(a,k,m)*A(m,l)+eps(a,l,m)*A(k,m) for m in S3)); names.append(f'hA {a} {k} {l}')
for a,k,l,m,p in itertools.product(S3,repeat=5):
    eqs.append(sum(eps(a,k,q)*rd3(q,l,m,p)+eps(a,l,q)*rd3(k,q,m,p)+eps(a,m,q)*rd3(k,l,q,p)+eps(a,p,q)*rd3(k,l,m,q) for q in S3)); names.append(f'hA3 {a} {k} {l} {m} {p}')
T=sum(A(k,l)*V[k]*n[l] for k in S3 for l in S3)+sum(rd3(k,l,m,p)*V[k]*n[l]*n[m]*n[p] for k,l,m,p in itertools.product(S3,repeat=4))
Vn=sum(V[k]*n[k] for k in S3)
wit,cert,q=certify(unk,eqs,names,T,[Vn],['al'])
print('witness',wit); print('cert terms',len(cert)); print('hn coeff terms',len(sp.Add.make_args(q)))
pickle.dump((wit,cert,q),open('iso_cert_scalar.pkl','wb'))
import sympy as sp, itertools, pickle, sys
srt=lambda *t: tuple(sorted(t)); s2=lambda a,b: (min(a,b),max(a,b))
# ---------- vector: Y_i = C0_ik V_k + C2_iklm V_k n_l n_m  (C2 symmetric in l m)
C0=lambda i,k: sp.Symbol(f'C0 {i} {k}'); C2=lambda i,k,l,m: sp.Symbol('C2 %d %d %d %d'%(i,k,*s2(l,m)))
unk=[C0(i,k) for i in S3 for k in S3]+sorted({C2(i,k,l,m) for i,k,l,m in itertools.product(S3,repeat=4)},key=str)
eqs=[];names=[]
for a,i,k in itertools.product(S3,repeat=3):
    eqs.append(sum(eps(a,i,q)*C0(q,k)+eps(a,k,q)*C0(i,q) for q in S3)); names.append(f'hC0 {a} {i} {k}')
for a,i,k,l,m in itertools.product(S3,repeat=5):
    eqs.append(sum(eps(a,i,q)*C2(q,k,l,m)+eps(a,k,q)*C2(i,q,l,m)+eps(a,l,q)*C2(i,k,q,m)+eps(a,m,q)*C2(i,k,l,q) for q in S3)); names.append(f'hC2 {a} {i} {k} {l} {m}')
Vn=sum(V[k]*n[k] for k in S3)
vec={}
for i in S3:
    T=sum(C0(i,k)*V[k] for k in S3)+sum(C2(i,k,l,m)*V[k]*n[l]*n[m] for k,l,m in itertools.product(S3,repeat=3))
    vec[i]=certify(unk,eqs,names,T,[Vn*n[i],V[i]],['be','ga'])
    print('vector',i,vec[i][0],len(vec[i][1]))
pickle.dump(vec,open('iso_cert_vector.pkl','wb'))
# ---------- tensor: X_ij = D1_ijkl V_k n_l + D3_ijklmp V_k n_l n_m n_p  (sym in ij; D3 sym in lmp)
D1=lambda i,j,k,l: sp.Symbol('D1 %d %d %d %d'%(*s2(i,j),k,l)); D3=lambda i,j,k,l,m,p: sp.Symbol('D3 %d %d %d %d %d %d'%(*s2(i,j),k,*srt(l,m,p)))
unk=sorted({D1(*t) for t in itertools.product(S3,repeat=4)},key=str)+sorted({D3(*t) for t in itertools.product(S3,repeat=6)},key=str)
eqs=[];names=[]
for a,i,j,k,l in itertools.product(S3,repeat=5):
    eqs.append(sum(eps(a,i,q)*D1(q,j,k,l)+eps(a,j,q)*D1(i,q,k,l)+eps(a,k,q)*D1(i,j,q,l)+eps(a,l,q)*D1(i,j,k,q) for q in S3)); names.append(f'hD1 {a} {i} {j} {k} {l}')
for a,i,j,k,l,m,p in itertools.product(S3,repeat=7):
    eqs.append(sum(eps(a,i,q)*D3(q,j,k,l,m,p)+eps(a,j,q)*D3(i,q,k,l,m,p)+eps(a,k,q)*D3(i,j,q,l,m,p)+eps(a,l,q)*D3(i,j,k,q,m,p)+eps(a,m,q)*D3(i,j,k,l,q,p)+eps(a,p,q)*D3(i,j,k,l,m,q) for q in S3)); names.append(f'hD3 {a} {i} {j} {k} {l} {m} {p}')
print('tensor unknowns',len(unk),'eqs',len(eqs),flush=True)
ten={}
for i,j in itertools.product(S3,repeat=2):
    T=sum(D1(i,j,k,l)*V[k]*n[l] for k,l in itertools.product(S3,repeat=2))+sum(D3(i,j,k,l,m,p)*V[k]*n[l]*n[m]*n[p] for k,l,m,p in itertools.product(S3,repeat=4))
    ten[(i,j)]=certify(unk,eqs,names,T,[Vn*n[i]*n[j],V[i]*n[j]+V[j]*n[i],Vn*(1 if i==j else 0)],['d','e','f'])
    print('tensor',i,j,ten[(i,j)][0],len(ten[(i,j)][1]),flush=True)
pickle.dump(ten,open('iso_cert_tensor.pkl','wb'))
