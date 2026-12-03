# Independent check of the paper's appendices (2026-12-02).
import sympy as sp, pickle
t,x,y,z=sp.symbols('t x y z',real=True); V=sp.symbols('V1:4'); X=[t,x,y,z]
r=sp.sqrt(x**2+y**2+z**2); n=[x/r,y/r,z/r]; Vn=sum(V[i]*n[i] for i in range(3))
def fit(expr_fn, basis):
    cs=sp.symbols('c0:%d'%len(basis)); eqs=[]
    pts=[(1,2,3),(2,-1,5),(3,1,-2),(-1,4,2),(5,3,1)]; vs=[(1,0,0),(0,1,0),(0,0,1),(2,-3,1)]
    for p in pts:
        for vv in vs:
            sub={x:p[0],y:p[1],z:p[2],t:7,**{V[i]:vv[i] for i in range(3)}}
            for e,bs in zip(expr_fn, zip(*basis)):
                eqs.append(sp.nsimplify(e.subs(sub))-sum(c*sp.nsimplify(b.subs(sub)) for c,b in zip(cs,bs)))
    sol=sp.solve(eqs,cs,dict=True); return [sp.nsimplify(sol[0][c]) for c in cs] if sol else None
cols=pickle.load(open('cols.pkl','rb'))
for nm,(R1a,R1b) in cols.items():
    out={}
    for part,R in [('1a',R1a),('1b',R1b)]:
        A=fit([R[0,0]],[[Vn/r**2]])
        ij=[R[i+1,j+1] for i in range(3) for j in range(3)]
        bas=[[Vn*n[i]*n[j]/r**2 for i in range(3) for j in range(3)],[(V[i]*n[j]+V[j]*n[i])/2/r**2 for i in range(3) for j in range(3)],[(1 if i==j else 0)*Vn/r**2 for i in range(3) for j in range(3)]]
        DEF=fit(ij,bas)
        i0=[R[0,i+1] for i in range(3)]
        BC=fit(i0,[[t*Vn*n[i]/r**3 for i in range(3)],[t*V[i]/r**3 for i in range(3)]])
        print(nm,part,'A',A,'B,C',BC,'D,E,F',DEF)
