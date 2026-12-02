# 第 4 步（在 lean/ 下运行）：由 eom2x_head.lean.txt、eom2x_certs.pkl、eom2x_tail.lean.txt 生成 ChargedBH/Eom2.lean。
import pickle, sympy as sp, re, sys
certs=pickle.load(open('eom2x_certs.pkl','rb'))
fields={'a','ad','Rm','W','Wd','T','S','D','E','dE','ddE','Fs','dFs','ddFs','h','dh','ddh','j','dj','f','df','k'}
trs={'Z1','Z1d','Z1dd','Z2','Z2d','Z2dd'}
def lean(e):
    s=sp.sstr(e).replace('**','^')
    def rep(m):
        nm=m.group(1); args=m.group(2)
        if nm in trs: return f'tr.{nm} {args}'
        if nm in fields: return f'P.{nm} {args}'
        return m.group(0)
    # symbols look like "name 0 1"
    s=re.sub(r'\b([A-Za-z][A-Za-z0-9]*)((?: \d)+)\b', lambda m: rep(re.match(r'([A-Za-z][A-Za-z0-9]*) (.*)',m.group(0))), s)
    return s
def wrap(parts, first='    linear_combination '):
    lines=[]; cur=first
    for k,p in enumerate(parts):
        piece=(p if k==0 else ' + '+p)
        if len(cur)+len(piece)>98: lines.append(cur.rstrip()); cur='      '+piece.lstrip()
        else: cur+=piece
    lines.append(cur); return '\n'.join(lines)
simp='    simp [resid, Xdd, Xd, X, Gam, Gi, Dm, G, dG, Fup, Ft, Fb, sq, norm, taylor, s4, s3, lam,\n      hS, dhS, ddhS, jS, djS, fA, dfA, kA, sym2, asym2, sym3, jdg, jddg, jdddg, sp, eta, rhs,\n      Kop, Pop, NZZ, NZh, Nhh, Fin.sum_univ_three, ha]'
which=sys.argv[1:] and [int(x) for x in sys.argv[1:]] or [0,1,2]
thm='''set_option maxHeartbeats 0 in
-- 三个分量逐一展开截断代数中的全部求和，耗时较长。
/-- `eq:eom2x`–`eq:Nhh`：Lorentz 力方程沿 `x = λZ⁽¹⁾ + λ²Z⁽²⁾` 展开的 `λ²` 系数（`T` 形式）。
前提：零阶方程 `aₖ = (q/M)Eₖ`（`qM = q/M`），`T` 对称，`R_{0jik}` 满足 Riemann 对称性。 -/
theorem eom2x (P : Fields) (tr : Traj) (qM : ℝ) (ha : ∀ k, P.a k = qM * P.E k)
    (hT1 : ∀ k l m, P.T k l m = P.T l k m) (hT2 : ∀ k l m, P.T k l m = P.T k m l)
    (hWa : ∀ j i k, P.W j i k = -P.W j k i) (hWc : ∀ j i k, P.W j i k + P.W i k j + P.W k j i = 0)
    (i : Fin 3) : (resid P tr qM i).c2 = tr.Z2dd i - rhs P tr qM i := by
  fin_cases i
'''
cases=[]
for i in range(3):
    if i not in which: cases.append('  · sorry'); continue
    parts=[f'({lean(c)}) * {nm}' for c,nm in certs[i]]
    cases.append('  · '+simp.strip()+'\n'+wrap(parts))
head=open('eom2x_head.lean.txt').read().rstrip('\n')+'\n\n'
tail=open('eom2x_tail.lean.txt').read().rstrip('\n')+'\n'
open('ChargedBH/Eom2.lean','w').write(head+thm+'\n'.join(cases)+'\n'+tail+'\nend ChargedBH.Eom2\n')
