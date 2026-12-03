# Independent check of the paper's appendices (2026-12-02).
import sympy as sp
t,x,y,z,M,q=sp.symbols('t x y z M q',real=True); X=[t,x,y,z]
c=sp.symbols('c1:4'); r=sp.sqrt(x**2+y**2+z**2); n=[x/r,y/r,z/r]
cx=sum(c[i]*X[i+1] for i in range(3)); cn=cx/r
g0=sp.diag(-1+2*M/r,1+2*M/r,1+2*M/r,1+2*M/r); gi=sp.diag(-1-2*M/r,1-2*M/r,1-2*M/r,1-2*M/r); A0=[-q/r,0,0,0]
def trunc(e): return sp.expand(sp.series(sp.expand(e),M,0,2).removeO())
def lie(xl):
    xi=[trunc(gi[a,a]*xl[a]) for a in range(4)]
    h=sp.Matrix(4,4,lambda a,b: trunc(sum(xi[k]*sp.diff(g0[a,b],X[k])+g0[k,b]*sp.diff(xi[k],X[a])+g0[a,k]*sp.diff(xi[k],X[b]) for k in range(4))))
    dA=[trunc(sum(xi[k]*sp.diff(A0[a],X[k])+A0[k]*sp.diff(xi[k],X[a]) for k in range(4))) for a in range(4)]
    return h,dA
# column basis (vector V -> structure)
def cols(V):
    Vn=sum(V[i]*n[i] for i in range(3)); Vx=sum(V[i]*X[i+1] for i in range(3))
    Z=lambda: sp.zeros(4)
    B={}
    m=Z(); m[0,0]=Vx; B['DA']=(m,[0]*4)
    m=Z();
    for i in range(3): m[0,i+1]=m[i+1,0]=t*V[i]
    B['DC']=(m,[0]*4)
    B['DE']=(sp.Matrix(4,4,lambda a,b:0 if a*b==0 else (V[a-1]*X[b]+V[b-1]*X[a])/2),[0]*4)
    B['DF']=(sp.Matrix(4,4,lambda a,b:0 if a*b==0 else (Vx if a==b else 0)),[0]*4)
    m=Z(); m[0,0]=Vn; B['HA']=(m,[0]*4)
    B['HD']=(sp.Matrix(4,4,lambda a,b:0 if a*b==0 else Vn*n[a-1]*n[b-1]),[0]*4)
    B['HE']=(sp.Matrix(4,4,lambda a,b:0 if a*b==0 else (V[a-1]*n[b-1]+V[b-1]*n[a-1])/2),[0]*4)
    B['HF']=(sp.Matrix(4,4,lambda a,b:0 if a*b==0 else (Vn if a==b else 0)),[0]*4)
    m=Z()
    for i in range(3): m[0,i+1]=m[i+1,0]=t*V[i]/r
    B['KC']=(m,[0]*4)
    m=Z()
    for i in range(3): m[0,i+1]=m[i+1,0]=t*Vn*n[i]/r
    B['KB']=(m,[0]*4)
    B["H'"]=(Z(),[Vn,0,0,0]); B["K'C"]=(Z(),[0]+[t*V[i]/r for i in range(3)]); B["K'B"]=(Z(),[0]+[t*Vn*n[i]/r for i in range(3)])
    B['E0']=(Z(),[Vx,0,0,0]); B['EC']=(Z(),[0]+[t*V[i] for i in range(3)])
    return B
keys=list(cols([1,0,0]).keys())
U={k:sp.symbols(k.replace("'","p")+'1:4') for k in keys}
def decompose(h,dA):
    tot_h=sp.zeros(4); tot_A=[0]*4
    for k in keys:
        hh,aa=cols(U[k])[k]; tot_h+=hh; tot_A=[tot_A[i]+aa[i] for i in range(4)]
    eqs=[]
    pts=[(1,2,3,5),(2,-1,4,3),(3,1,-2,2),(-2,3,1,7),(1,1,5,4)]
    for p in pts:
        sub={x:p[0],y:p[1],z:p[2],t:p[3]}
        for a in range(4):
            for b in range(a,4):
                eqs.append(sp.nsimplify((tot_h[a,b]-h[a,b]).subs(sub)))
            eqs.append(sp.nsimplify((tot_A[a]-dA[a]).subs(sub)))
    unk=[s for k in keys for s in U[k]]
    eqs=[sp.expand(e) for e in eqs]
    sol=sp.solve(eqs,unk,dict=True)
    s=sol[0]
    return {k:[sp.simplify(s.get(v,v)) for v in U[k]] for k in keys if any(sp.simplify(s.get(v,v))!=0 for v in U[k])}

claims={'xi0':{'DA':2,'DC':1,'KB':'-2M',"H'":'q',"K'C":'q'},
 'xi2':{'DE':2,'DF':2,'HA':'-2M','HD':'4M','HF':'-2M',"H'":'q'},
 'xi3':{'DE':4,'HA':'-2M','HE':'4M','HF':'-2M',"H'":'q'}}
gens={'xi0':[t*cx,0,0,0],'xi2':[0]+[cx*X[i+1] for i in range(3)],'xi3':[0]+[r**2*c[i] for i in range(3)]}
for nm in gens:
    h,dA=lie(gens[nm]); hh=h.copy(); aa=list(dA)
    for k,v in claims[nm].items():
        coef=sp.sympify(v.replace('M','*M') if isinstance(v,str) else v) if not isinstance(v,int) else v
        if isinstance(v,str): coef=sp.sympify(v.replace('-2M','-2*M').replace('4M','4*M'))
        mh,ma=cols([coef*c[i] for i in range(3)])[k]
        hh-=mh; aa=[aa[i]-ma[i] for i in range(4)]
    res=[sp.simplify(e) for e in list(hh)+aa]
    print(nm,'residual nonzero:',[ (i,e) for i,e in enumerate(res) if e!=0][:6])
