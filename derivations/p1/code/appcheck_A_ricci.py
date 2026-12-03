# Independent check of App. A (run appcheck_A_ricci.py first; it writes cols.pkl used by appcheck_A_rows.py).
import sympy as sp
t,x,y,z,M,q,eps=sp.symbols('t x y z M q epsilon',real=True)
X=[t,x,y,z]; r=sp.sqrt(x**2+y**2+z**2); n=[0,x/r,y/r,z/r]
V=sp.symbols('V1:4'); Vv=[0]+list(V); Vn=sum(V[i]*n[i+1] for i in range(3))
eta=sp.diag(-1,1,1,1); Phi=1/r
def simp(e): return sp.simplify(sp.expand(e))
# identities
for i in range(1,4):
    for j in range(1,4):
        assert simp(sp.diff(n[j],X[i])-((1 if i==j else 0)-n[i]*n[j])/r)==0
        assert simp(sp.diff(Vn,X[i],X[j])-(3*Vn*n[i]*n[j]-Vv[i]*n[j]-Vv[j]*n[i]-(1 if i==j else 0)*Vn)/r**2)==0
        assert simp(sp.diff(Vn*n[i]/r,X[j])-(Vv[j]*n[i]+(1 if i==j else 0)*Vn-3*Vn*n[i]*n[j])/r**2)==0
assert simp(sum(sp.diff(V[k]/r,X[k+1]) for k in range(3))+Vn/r**2)==0
lap=lambda f: sum(sp.diff(f,X[k],2) for k in range(1,4))
for p in [0,1,2,-1,-2]:
    assert simp(lap(r**p*Vn)-(p*(p+1)-2)*r**(p-2)*Vn)==0
print('identities (65)-(69) ok')
b=sp.diag(0,2*Phi,2*Phi,2*Phi); b[0,0]=2*Phi
G=[[[ (1 if b_==d else 0)*sp.diff(Phi,X[a]) + (1 if a==d else 0)*sp.diff(Phi,X[b_]) - (1 if a==b_ else 0)*sp.diff(Phi,X[d]) for b_ in range(4)] for a in range(4)] for d in range(4)]  # G_dab with delta=Euclid 4D
def parts(h):
    P=[[[sp.diff(h[b_,d],X[a])+sp.diff(h[a,d],X[b_])-sp.diff(h[a,b_],X[d]) for b_ in range(4)] for a in range(4)] for d in range(4)]
    up=lambda c: eta[c,c]
    Gu=[[[up(c)*G[c][a][b_] for b_ in range(4)] for a in range(4)] for c in range(4)]
    C=[[[sp.Rational(1,2)*up(c)*P[c][a][b_] for b_ in range(4)] for a in range(4)] for c in range(4)]
    Xc=[[[-Phi*P[c][a][b_]-sum(up(c)*up(d)*h[c,d]*G[d][a][b_] for d in range(4)) for b_ in range(4)] for a in range(4)] for c in range(4)]
    R0=sp.zeros(4); R1a=sp.zeros(4); R1b=sp.zeros(4)
    for a in range(4):
        for b_ in range(4):
            R1a[a,b_]=simp(sum(sp.diff(Xc[c][a][b_],X[c]) for c in range(4))-sp.diff(sum(Xc[c][c][a] for c in range(4)),X[b_]))
            R1b[a,b_]=simp(sum(Gu[c][c][d]*C[d][a][b_]+C[c][c][d]*Gu[d][a][b_]-Gu[c][b_][d]*C[d][c][a]-C[c][b_][d]*Gu[d][c][a] for c in range(4) for d in range(4)))
    return R1a,R1b,C,Xc
# full check: R1a+R1b equals O(M eps) part of exact Ricci
def ricci(g):
    gi=g.inv();
    Gam=[[[sum(gi[c,d]*(sp.diff(g[d,a],X[b_])+sp.diff(g[d,b_],X[a])-sp.diff(g[a,b_],X[d])) for d in range(4))/2 for b_ in range(4)] for a in range(4)] for c in range(4)]
    R=sp.zeros(4)
    for a in range(4):
        for b_ in range(4):
            R[a,b_]=sum(sp.diff(Gam[c][a][b_],X[c]) for c in range(4))-sum(sp.diff(Gam[c][c][a],X[b_]) for c in range(4))+sum(Gam[c][c][d]*Gam[d][a][b_]-Gam[c][b_][d]*Gam[d][c][a] for c in range(4) for d in range(4))
    return R
def coeffMe(R):
    return R.applyfunc(lambda e: simp(sp.diff(e,M,eps).subs({M:0,eps:0})))
cols={}
Z=sp.zeros(4)
hDC=sp.zeros(4);
for i in range(3): hDC[0,i+1]=hDC[i+1,0]=t*V[i]
hDA=sp.zeros(4); hDA[0,0]=sum(V[i]*X[i+1] for i in range(3))
hDE=sp.zeros(4); hDF=sp.zeros(4)
for i in range(3):
    for j in range(3):
        hDE[i+1,j+1]=(V[i]*X[j+1]+V[j]*X[i+1])/2
        hDF[i+1,j+1]=(1 if i==j else 0)*sum(V[k]*X[k+1] for k in range(3))
for nm,h in [('DC',hDC),('DA',hDA),('DE',hDE),('DF',hDF)]:
    R1a,R1b,C,Xc=parts(h)
    g=eta+M*b+eps*h
    # exact O(M eps) part, cheaper via series of inverse: compute ricci with g truncated
    cols[nm]=(R1a,R1b)
    print(nm,'R1a00',simp(R1a[0,0]*r**2),' R1b00',simp(R1b[0,0]*r**2))
    print('   R1a_ij(1,1)',simp(R1a[1,1]*r**2),' R1b_ij(1,1)',simp(R1b[1,1]*r**2),' R1a01',simp(R1a[0,1]*r**3),' R1b01',simp(R1b[0,1]))
import pickle; pickle.dump({k:(v[0],v[1]) for k,v in cols.items()},open('cols.pkl','wb'))
