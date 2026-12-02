# 第 3 步（在 lean/ 下运行）：由 eom2x_diffs.pkl 求出 T 与 R_{0jik} 对称性的组合系数，写入 eom2x_certs.pkl。
import sympy as sp, pickle, itertools, re
Sy=sp.Symbol; S3=range(3); R4=range(4)
diffs=pickle.load(open('eom2x_diffs.pkl','rb'))
# canonicalize h-type, f-type, Rm (accessors in Lean); NOT T, W
cm={}
for p,q in itertools.product(R4,repeat=2):
    for nm in ('h','j'): cm[Sy(f'{nm} {p} {q}')]=Sy(f'{nm} {min(p,q)} {max(p,q)}')
    for nm in ('f','k'): cm[Sy(f'{nm} {p} {q}')]=0 if p==q else Sy(f'{nm} {min(p,q)} {max(p,q)}')*(1 if p<q else -1)
    for r in R4:
        for nm in ('dh','dj'): cm[Sy(f'{nm} {r} {p} {q}')]=Sy(f'{nm} {r} {min(p,q)} {max(p,q)}')
        cm[Sy(f'df {r} {p} {q}')]=0 if p==q else Sy(f'df {r} {min(p,q)} {max(p,q)}')*(1 if p<q else -1)
        for s in R4: cm[Sy(f'ddh {s} {r} {p} {q}')]=Sy(f'ddh {min(s,r)} {max(s,r)} {min(p,q)} {max(p,q)}')
for i,j in itertools.product(S3,repeat=2): cm[Sy(f'Rm {i} {j}')]=Sy(f'Rm {min(i,j)} {max(i,j)}')
T=lambda *c: Sy('T %d %d %d'%c); W=lambda *c: Sy('W %d %d %d'%c)
def Tpath(u):   # list of (hypname, sign) with T(u)-T(sorted)=sum sign*(h.lhs-h.rhs)
    tgt=tuple(sorted(u)); from collections import deque
    prev={u:None}; dq=deque([u])
    while dq:
        x=dq.popleft()
        if x==tgt: break
        for nm,y in (('hT1',(x[1],x[0],x[2])),('hT2',(x[0],x[2],x[1]))):
            if y not in prev: prev[y]=(x,nm); dq.append(y)
    steps=[]; x=tgt
    while prev[x] is not None:
        px,nm=prev[x]; steps.append(f'{nm} {px[0]} {px[1]} {px[2]}'); x=px
    return steps
# W: dependent components and their expression via hyps
Wsyms=[W(*c) for c in itertools.product(S3,repeat=3)]
rels={}
for j,i,k in itertools.product(S3,repeat=3):
    rels[f'hWa {j} {i} {k}']=W(j,i,k)+W(j,k,i)
    rels[f'hWc {j} {i} {k}']=W(j,i,k)+W(i,k,j)+W(k,j,i)
sol=sp.solve(list(rels.values()),Wsyms,dict=True)[0]
def Wexpr(w):   # constants alpha_r with w - sol[w] = sum alpha_r rel_r
    target=sp.expand(w-sol[w]); al=sp.symbols(f'al0:{len(rels)}')
    e=sp.expand(target-sum(x*r for x,r in zip(al,rels.values())))
    eqs=[e.coeff(s) for s in Wsyms]
    so=sp.solve(eqs,al,dict=True)[0]
    out=[]
    for x,nm in zip(al,rels):
        v=so.get(x,x).subs({y:0 for y in al})
        if v!=0: out.append((v,nm))
    return out
certs=[]
for i in S3:
    d=sp.expand(diffs[i].xreplace(cm))
    cert=[]
    # T step
    Tsyms=sorted([s for s in d.free_symbols if str(s).startswith('T ')],key=str)
    for s in Tsyms:
        u=tuple(int(x) for x in str(s).split()[1:])
        if u==tuple(sorted(u)): continue
        c=sp.expand(d.coeff(s))
        for h in Tpath(u): cert.append((c,h))
        d=sp.expand(d - c*s + c*T(*sorted(u)))
    # W step
    for s in sorted([s for s in d.free_symbols if str(s).startswith('W ')],key=str):
        if s not in sol or sol[s]==s: continue
        c=sp.expand(d.coeff(s))
        if c==0: continue
        for al,nm in Wexpr(s): cert.append((sp.expand(c*al),nm))
        d=sp.expand(d - c*s + c*sol[s])
    assert sp.expand(d.subs(sol))==0
    print('component',i,'remaining after cert',sp.expand(d), 'cert terms',len(cert))
    certs.append(cert)
pickle.dump(certs,open('eom2x_certs.pkl','wb'))
