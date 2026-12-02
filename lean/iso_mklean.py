# 第 2 步（在 lean/ 下运行）：由 iso_cert_*.pkl 生成 ChargedBH/Isotropy.lean。
import pickle, sympy as sp, itertools, sys
def lean(e): return sp.sstr(sp.expand(e)).replace('**','^')
def wrap(parts, first):
    toks=(' + '.join(parts)).split(' ')
    lines=[]; cur=first.rstrip(' ')
    for t in toks:
        if len(cur)+1+len(t)>98: lines.append(cur); cur='      '+t
        else: cur=(cur+' '+t) if cur.strip() else cur+t
    lines.append(cur); return '\n'.join(lines)
srt_cases='\n'.join(f'  | {a}, {b}, {c} => ({x}, {y}, {z})' for a,b,c in itertools.product(range(3),repeat=3) for x,y,z in [tuple(sorted((a,b,c)))])
head=f'''module

public import Mathlib

/-!
# `ℓ = 1` 电宇称结构的完备性（`eq:harm`、`eq:block-input`、`eq:block-output`）

正文 \\S3.2 断言：一个对常矢量 `V` 线性、角向依赖是 `n` 的多项式的量，若在转动下协变，其 `ℓ = 1`
电宇称部分只有 `eq:harm` 列出的结构（标量 `V·n`；矢量 `(V·n)nᵢ`、`Vᵢ`；对称张量 `(V·n)nᵢnⱼ`、
`V_(i n_j)`、`(V·n)δᵢⱼ`）。这里把它写成各向同性张量的分类：量写成系数张量与 `V`、`n` 的缩并，
系数张量满足无穷小转动不变性（`Σ` 每个指标上 `ε_{{aim}}` 的作用为零，这是转动协变的必要条件），
在 `|n| = 1` 下结论成立。电宇称对应系数张量的阶为偶数（奇阶的各向同性张量含 `ε`，属磁宇称），所以
只列偶阶项：标量与矢量取 `n` 的一、三次和零、二次项，对称张量取一、三次项。`ℓ = 1` 张量谐函数的
角向依赖最多是 `n` 的三次式。证书由 `iso_certs.py`（消元）与 `iso_mklean.py`（写入本文件）生成。
-/

@[expose] public noncomputable section
open Finset

namespace ChargedBH.Isotropy

/-- Levi-Civita 符号。 -/
def eps (a i j : Fin 3) : ℝ :=
  if (a = 0 ∧ i = 1 ∧ j = 2) ∨ (a = 1 ∧ i = 2 ∧ j = 0) ∨ (a = 2 ∧ i = 0 ∧ j = 1) then 1
  else if (a = 0 ∧ i = 2 ∧ j = 1) ∨ (a = 2 ∧ i = 1 ∧ j = 0) ∨ (a = 1 ∧ i = 0 ∧ j = 2) then -1
  else 0

/-- 三个指标排序（用于按对称方式读取）。 -/
def srt : Fin 3 → Fin 3 → Fin 3 → Fin 3 × Fin 3 × Fin 3
{srt_cases}

/-- 在后三个指标上按对称方式读取。 -/
def rd3 (A3 : Fin 3 → Fin 3 → Fin 3 → Fin 3 → ℝ) (k l m p : Fin 3) : ℝ :=
  A3 k (srt l m p).1 (srt l m p).2.1 (srt l m p).2.2

/-- 在两个指标上按对称方式读取。 -/
def rd2 (C : Fin 3 → Fin 3 → ℝ) (l m : Fin 3) : ℝ := if l ≤ m then C l m else C m l

'''

SIMPf=lambda L: '    simp only ['+L+', Fin.sum_univ_three, Fin.isValue]\n    norm_num\n    ring'
SIMP=SIMPf('eps, rd3, srt')
wit,cert,q=pickle.load(open('iso_cert_scalar.pkl','rb'))
parts=[f'({lean(c)}) * {nm}' for c,nm in cert]+[f'({lean(q)}) * hn']
out=[f'''/-- 标量（`X₀₀`、`V₀`）：`Σ A_{{kl}}V_kn_l + Σ A3_{{klmp}}V_kn_ln_mn_p` 在 `|n| = 1` 下等于 `α V·n`。 -/
theorem harm_scalar (A : Fin 3 → Fin 3 → ℝ) (A3 : Fin 3 → Fin 3 → Fin 3 → Fin 3 → ℝ)
    (hA : ∀ a k l, ∑ m, (eps a k m * A m l + eps a l m * A k m) = 0)
    (hA3 : ∀ a k l m p, ∑ q, (eps a k q * rd3 A3 q l m p + eps a l q * rd3 A3 k q m p
      + eps a m q * rd3 A3 k l q p + eps a p q * rd3 A3 k l m q) = 0) :
    ∃ α : ℝ, ∀ V n : Fin 3 → ℝ, n 0 ^ 2 + n 1 ^ 2 + n 2 ^ 2 = 1 →
      ∑ k, ∑ l, A k l * V k * n l + ∑ k, ∑ l, ∑ m, ∑ p, rd3 A3 k l m p * V k * n l * n m * n p
        = α * ∑ k, V k * n k := by
  refine ⟨{lean(wit['al'])}, fun V n hn => ?_⟩
{wrap(parts,'  linear_combination (norm := skip) ')}
{SIMP.replace('    ','  ')}
''']
vec=pickle.load(open('iso_cert_vector.pkl','rb'))
w=vec[0][0]
cases=[]
for i in range(3):
    _,cert,q=vec[i]
    parts=[f'({lean(c)}) * {nm}' for c,nm in cert]+[f'({lean(q)}) * hn']
    cases.append(wrap(parts,'  · linear_combination (norm := skip) ')+'\n'+SIMPf('eps, rdv'))
out.append(f'''/-- 矢量（`X_{{i0}}`、`Vᵢ`）：`Σ C0_{{ik}}V_k + Σ C2_{{iklm}}V_kn_ln_m` 在 `|n| = 1` 下等于
`β(V·n)nᵢ + γVᵢ`。 -/
theorem harm_vector (C0 : Fin 3 → Fin 3 → ℝ) (C2 : Fin 3 → Fin 3 → Fin 3 → Fin 3 → ℝ)
    (hC0 : ∀ a i k, ∑ q, (eps a i q * C0 q k + eps a k q * C0 i q) = 0)
    (hC2 : ∀ a i k l m, ∑ q, (eps a i q * rdv C2 q k l m + eps a k q * rdv C2 i q l m
      + eps a l q * rdv C2 i k q m + eps a m q * rdv C2 i k l q) = 0) :
    ∃ β γ : ℝ, ∀ V n : Fin 3 → ℝ, n 0 ^ 2 + n 1 ^ 2 + n 2 ^ 2 = 1 → ∀ i,
      ∑ k, C0 i k * V k + ∑ k, ∑ l, ∑ m, rdv C2 i k l m * V k * n l * n m
        = β * (∑ k, V k * n k) * n i + γ * V i := by
  refine ⟨{lean(w['be'])}, {lean(w['ga'])}, fun V n hn i => ?_⟩
  fin_cases i
'''+'\n'.join(cases)+'\n')
ten=pickle.load(open('iso_cert_tensor.pkl','rb'))
w=ten[(0,0)][0]
cases=[]
for i,j in itertools.product(range(3),repeat=2):
    _,cert,q=ten[(i,j)]
    parts=[f'({lean(c)}) * {nm}' for c,nm in cert]+[f'({lean(q)}) * hn']
    cases.append(wrap(parts,'  · linear_combination (norm := skip) ')+'\n'+SIMPf('eps, rdD1, rdD3, srt'))
out.append(f'''set_option maxHeartbeats 4000000 in
-- 九个分量逐一展开四重求和。
/-- 对称张量（`X_{{ij}}`）：`Σ D1_{{ijkl}}V_kn_l + Σ D3_{{ijklmp}}V_kn_ln_mn_p`（对 `ij` 对称，`D3` 对 `lmp`
对称）在 `|n| = 1` 下等于 `d(V·n)nᵢnⱼ + e(Vᵢnⱼ + Vⱼnᵢ) + f(V·n)δᵢⱼ`。 -/
theorem harm_tensor (D1 : Fin 3 → Fin 3 → Fin 3 → Fin 3 → ℝ)
    (D3 : Fin 3 → Fin 3 → Fin 3 → Fin 3 → Fin 3 → Fin 3 → ℝ)
    (hD1 : ∀ a i j k l, ∑ q, (eps a i q * rdD1 D1 q j k l + eps a j q * rdD1 D1 i q k l
      + eps a k q * rdD1 D1 i j q l + eps a l q * rdD1 D1 i j k q) = 0)
    (hD3 : ∀ a i j k l m p, ∑ q, (eps a i q * rdD3 D3 q j k l m p + eps a j q * rdD3 D3 i q k l m p
      + eps a k q * rdD3 D3 i j q l m p + eps a l q * rdD3 D3 i j k q m p
      + eps a m q * rdD3 D3 i j k l q p + eps a p q * rdD3 D3 i j k l m q) = 0) :
    ∃ d e f : ℝ, ∀ V n : Fin 3 → ℝ, n 0 ^ 2 + n 1 ^ 2 + n 2 ^ 2 = 1 → ∀ i j,
      ∑ k, ∑ l, rdD1 D1 i j k l * V k * n l
          + ∑ k, ∑ l, ∑ m, ∑ p, rdD3 D3 i j k l m p * V k * n l * n m * n p
        = d * (∑ k, V k * n k) * n i * n j + e * (V i * n j + V j * n i)
          + f * (∑ k, V k * n k) * (if i = j then 1 else 0) := by
  refine ⟨{lean(w['d'])},
    {lean(w['e'])},
    {lean(w['f'])}, fun V n hn i j => ?_⟩
  fin_cases i <;> fin_cases j
'''+'\n'.join(cases)+'\n')
extra='''/-- 在两个后指标上按对称方式读取（矢量块的 `C2`）。 -/
def rdv (C2 : Fin 3 → Fin 3 → Fin 3 → Fin 3 → ℝ) (i k l m : Fin 3) : ℝ :=
  if l ≤ m then C2 i k l m else C2 i k m l

/-- 在 `ij` 上按对称方式读取（张量块的 `D1`）。 -/
def rdD1 (D1 : Fin 3 → Fin 3 → Fin 3 → Fin 3 → ℝ) (i j k l : Fin 3) : ℝ :=
  if i ≤ j then D1 i j k l else D1 j i k l

/-- 在 `ij` 与 `lmp` 上按对称方式读取（张量块的 `D3`）。 -/
def rdD3 (D3 : Fin 3 → Fin 3 → Fin 3 → Fin 3 → Fin 3 → Fin 3 → ℝ) (i j k l m p : Fin 3) : ℝ :=
  if i ≤ j then D3 i j k (srt l m p).1 (srt l m p).2.1 (srt l m p).2.2
  else D3 j i k (srt l m p).1 (srt l m p).2.1 (srt l m p).2.2

'''
open('ChargedBH/Isotropy.lean','w').write(head+extra+'\n'.join(out)+'\nend ChargedBH.Isotropy\n')
