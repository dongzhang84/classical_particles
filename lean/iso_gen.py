"""Certificates for the isotropic-structure theorems (sector, eq:harm).
A sector: unknown tensor(s) read canonically, invariance equations under infinitesimal rotations,
a contraction T(V,n), and target structures.  Produces witness expressions and linear_combination
certificates (in terms of invariance-hypothesis instances and hn : |n|^2 = 1)."""
import sympy as sp, itertools
from fractions import Fraction as Fr
S3=range(3)
def eps(a,i,j):
    if (a,i,j) in ((0,1,2),(1,2,0),(2,0,1)): return 1
    if (a,i,j) in ((0,2,1),(2,1,0),(1,0,2)): return -1
    return 0
V=[sp.Symbol(f'V {k}') for k in S3]; n=[sp.Symbol(f'n {k}') for k in S3]
def eliminate(eqs, unknowns):
    """eqs: list of dict unknown->Fr. Returns pivot rows: unknown -> (dict free_unknown->Fr coefficient c (row: u + sum c f = sum lam E), dict eqindex->Fr lam)."""
    rows=[(dict(e),{r:Fr(1)}) for r,e in enumerate(eqs) if e]
    piv={}
    order={u:i for i,u in enumerate(unknowns)}
    for u in unknowns:
        k=next((i for i,(c,_) in enumerate(rows) if c.get(u,0)!=0), None)
        if k is None: continue
        c,l=rows.pop(k); f=c[u]
        c={x:v/f for x,v in c.items()}; l={x:v/f for x,v in l.items()}
        newrows=[]
        for (c2,l2) in rows:
            g=c2.get(u,0)
            if g!=0:
                c2=dict(c2); l2=dict(l2)
                for x,v in c.items():
                    c2[x]=c2.get(x,0)-g*v
                    if c2[x]==0: del c2[x]
                for x,v in l.items():
                    l2[x]=l2.get(x,0)-g*v
                    if l2[x]==0: del l2[x]
            if c2: newrows.append((c2,l2))
        rows=newrows
        # back-substitute into existing pivots
        for p,(cp,lp) in list(piv.items()):
            g=cp.get(u,0)
            if g!=0:
                cp=dict(cp); lp=dict(lp)
                for x,v in c.items():
                    cp[x]=cp.get(x,0)-g*v
                    if cp[x]==0: del cp[x]
                for x,v in l.items():
                    lp[x]=lp.get(x,0)-g*v
                    if lp[x]==0: del lp[x]
                piv[p]=(cp,lp)
        piv[u]=(c,l)
    return piv
def certify(unknowns, eqs, eqnames, T, structures, structnames):
    """unknowns: list of sympy symbols; eqs: list of sympy linear exprs (=0); eqnames: lean instance strings.
    T: sympy expr linear in unknowns. structures: list of sympy exprs in V,n.
    Returns (witness dict structname->expr in unknowns, cert list [(coeff, name)], r for hn)."""
    eqd=[]
    for e in eqs:
        e=sp.expand(e); d={}
        for u in unknowns:
            c=e.coeff(u)
            if c!=0: d[u]=Fr(int(sp.fraction(c)[0]),int(sp.fraction(c)[1]))
        eqd.append(d)
    piv=eliminate(eqd, unknowns)
    T=sp.expand(T); m={u:T.coeff(u) for u in unknowns}
    free=[u for u in unknowns if u not in piv]
    cert={}
    Tfree=sp.Integer(0)
    for u in unknowns:
        if u in piv:
            c,l=piv[u]
            for r,lam in l.items():
                cert[r]=cert.get(r,0)+m[u]*sp.Rational(lam.numerator,lam.denominator)
            for f,cv in c.items():
                if f==u: continue
                Tfree-= m[u]*sp.Rational(cv.numerator,cv.denominator)*f
        else:
            Tfree+=m[u]*u
    Tfree=sp.expand(Tfree)
    # find witnesses: Tfree == sum w_s structure_s  mod |n|^2=1
    ws=sp.symbols(f'w0:{len(structures)}')
    red=lambda e: sp.expand(sp.expand(e).subs(n[0]**2, 1-n[1]**2-n[2]**2))
    def red_full(e):
        e=sp.expand(e)
        p=sp.Poly(e, n[0])
        out=0
        for (k,),c in p.terms():
            out+= c*( n[0]*(1-n[1]**2-n[2]**2)**((k-1)//2) if k%2 else (1-n[1]**2-n[2]**2)**(k//2))
        return sp.expand(out)
    diff=red_full(Tfree - sum(w*s for w,s in zip(ws,structures)))
    sol=sp.solve(sp.Poly(diff,*V,*n).coeffs(), ws, dict=True)
    assert sol, 'no witness'
    sol=sol[0]
    wit={nm: sp.expand(sol.get(w,0)) for nm,w in zip(structnames,ws)}
    resid=sp.expand(Tfree - sum(wit[nm]*s for nm,s in zip(structnames,structures)))
    nn=n[0]**2+n[1]**2+n[2]**2-1
    q,r=sp.div(resid, nn, n[0])
    assert sp.expand(r)==0 or red_full(resid)==0
    q,r=sp.reduced(resid,[nn],*n[::-1],*V)
    assert r==0, r
    certl=[(sp.expand(v),eqnames[k]) for k,v in cert.items() if sp.expand(v)!=0]
    return wit, certl, sp.expand(q[0])
