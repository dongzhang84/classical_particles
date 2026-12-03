# Independent check of the paper's appendices (2026-12-02).
import sympy as sp
t,x,y,z,M,q,e=sp.symbols('t x y z M q epsilon',real=True); X=[t,x,y,z]
V=sp.symbols('V1:4'); r=sp.sqrt(x**2+y**2+z**2); n=[x/r,y/r,z/r]; Vn=sum(V[i]*n[i] for i in range(3)); Vx=sum(V[i]*X[i+1] for i in range(3))
eta=sp.diag(-1,1,1,1)
b=sp.eye(4)*2/r
def lin(expr): # coefficient of e^1 keeping M^0 and M^1
    d=sp.diff(expr,e).subs(e,0)
    return sp.expand(d.subs(M,0)+M*sp.diff(d,M).subs(M,0))
def maxwell(h,a):
    d=M*b+e*h
    gi=eta-eta*d*eta+eta*d*eta*d*eta
    tr1=(eta*d).trace(); tr2=(eta*d*eta*d).trace()
    sg=1+tr1/2+tr1**2/8-tr2/4
    A=[-q/r+e*a[0]]+[e*a[i] for i in range(1,4)]
    F=sp.Matrix(4,4,lambda m,nn: sp.diff(A[nn],X[m])-sp.diff(A[m],X[nn]))
    Fu=gi*F*gi
    return [sum(sp.diff(sg*Fu[m,nn],X[nn]) for nn in range(4)) for m in range(4)]
pt={x:1,y:2,z:3,t:5,V[0]:2,V[1]:-1,V[2]:3}
rr=sp.sqrt(14); vn=sp.Rational(2-2+9)/rr; nn=[1/rr,2/rr,3/rr]; VV=[2,-1,3]
hDA=sp.zeros(4); hDA[0,0]=Vx
hDC=sp.zeros(4)
for i in range(3): hDC[0,i+1]=hDC[i+1,0]=t*V[i]
hDE=sp.Matrix(4,4,lambda a,bb: 0 if a==0 or bb==0 else (V[a-1]*X[bb]+V[bb-1]*X[a])/2)
hDF=sp.Matrix(4,4,lambda a,bb: 0 if a==0 or bb==0 else (Vx if a==bb else 0))
cases={'E0':(sp.zeros(4),[Vx,0,0,0]),'EC':(sp.zeros(4),[0,t*V[0],t*V[1],t*V[2]]),'DA':(hDA,[0]*4),'DC':(hDC,[0]*4),'DE':(hDE,[0]*4),'DF':(hDF,[0]*4),
 "H'":(sp.zeros(4),[Vn,0,0,0]),"K'C":(sp.zeros(4),[0]+[t*V[i]/r for i in range(3)]),"K'B":(sp.zeros(4),[0]+[t*Vn*n[i]/r for i in range(3)])}
al,be=sp.symbols('al be')
for nm,(h,a) in cases.items():
    m=[lin(mi) for mi in maxwell(h,a)]
    mv=[sp.nsimplify(sp.simplify(mi.subs(pt))) for mi in m]
    m0=sp.simplify(mv[0]/(vn/rr**2))
    sol=sp.solve([mv[i+1]-(al*5*vn*nn[i]+be*5*VV[i])/rr**3 for i in range(2)],[al,be])
    res=sp.simplify(mv[3]-(sol[al]*5*vn*nn[2]+sol[be]*5*VV[2])/rr**3)
    print(f"{nm:4s} M^0/(V.n/r^2)={m0}   M^i: tVn n_i/r^3 coef={sp.simplify(sol[al])}, tV_i/r^3 coef={sp.simplify(sol[be])}, resid={res}")
