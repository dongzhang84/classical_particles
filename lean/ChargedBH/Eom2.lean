module

public import ChargedBH.FermiCubic
public import ChargedBH.Jet2

/-!
# 二阶运动方程的显式形式（`eq:eom2x`–`eq:Nhh`）

检验体在坐标时下的 Lorentz 力方程
`ẍⁱ = -Γⁱ_{αβ}ẋ^αẋ^β + Γ⁰_{αβ}ẋ^αẋ^βẋⁱ + (q/M)√(-G_{αβ}ẋ^αẋ^β)(F^i_νẋ^ν - F^0_νẋ^νẋⁱ)`，
度规 `G = g + λh + λ²j`，场强 `F + λf + λ²k`，沿 `xⁱ = λZ⁽¹⁾ⁱ + λ²Z⁽²⁾ⁱ` 展开到 `λ²`。全部计算在
`ℝ[λ]/(λ³)`（`J2`）中进行：逆度规取 `η - ηDη + ηDηDη`（`D = G - η`），归一化因子取
`1 + u/2 - u²/8`，二者分别满足 `J2.inv_one_add`、`J2.sqrt_one_add`。各场在轨道上的值由其 jet 的
Taylor 多项式给出：背景取加速 Fermi 坐标（`FermiCubic.jdg`、`jddg`、`jdddg`，其中 Fermi 形式不确定的
三阶分量为任意数组 `D`），背景场 `F_{i0} = Eᵢ + ∂ₖF_{i0}xᵏ + ½∂ₖ∂ₗF_{i0}xᵏxˡ`、
`F_{ij} = Fs + dFs·x + ½ddFs·xx`。扰动 `h`、`j`、`f`、`k` 及其导数是任意数组，按指标对称（`h`、`j`）
或反对称（`f`、`k`）的方式读取。前提只有零阶方程 `a = (q/M)E`、`T` 的对称性和 `R_{0jik}` 的
Riemann 对称性。逐分量的 `linear_combination` 系数由 SymPy 生成（`eom2x_certs.py`）。
-/

@[expose] public noncomputable section
open Finset

namespace ChargedBH.Eom2

open FermiCubic (sp eta jdg jddg jdddg)

/-- 四个 `J2` 之和。 -/
def s4 (f : Fin 4 → J2) : J2 := f 0 + f 1 + f 2 + f 3
/-- 三个 `J2` 之和。 -/
def s3 (f : Fin 3 → J2) : J2 := f 0 + f 1 + f 2
/-- `λ`。 -/
def lam : J2 := ⟨0, 1, 0⟩

/-- 按对称张量读取：只用 `μ ≤ ν` 的分量。 -/
def sym2 (h : Fin 4 → Fin 4 → ℝ) (m n : Fin 4) : ℝ := if m ≤ n then h m n else h n m
/-- 按反对称张量读取。 -/
def asym2 (f : Fin 4 → Fin 4 → ℝ) (m n : Fin 4) : ℝ :=
  if m < n then f m n else if n < m then -f n m else 0
/-- 按对称矩阵读取（三维）。 -/
def sym3 (R : Fin 3 → Fin 3 → ℝ) (i j : Fin 3) : ℝ := if i ≤ j then R i j else R j i

/-- 轨道：`Z⁽¹⁾`、`Z⁽²⁾` 及其一、二阶时间导数（在所考虑的时刻）。 -/
structure Traj where
  Z1 : Fin 3 → ℝ
  Z1d : Fin 3 → ℝ
  Z1dd : Fin 3 → ℝ
  Z2 : Fin 3 → ℝ
  Z2d : Fin 3 → ℝ
  Z2dd : Fin 3 → ℝ

/-- `xⁱ = λZ⁽¹⁾ⁱ + λ²Z⁽²⁾ⁱ`。 -/
def X (tr : Traj) (i : Fin 3) : J2 := ⟨0, tr.Z1 i, tr.Z2 i⟩
/-- `ẋ^μ`，`ẋ⁰ = 1`。 -/
def Xd (tr : Traj) (μ : Fin 4) : J2 := if μ = 0 then 1 else ⟨0, tr.Z1d (sp μ), tr.Z2d (sp μ)⟩
/-- `ẍⁱ`。 -/
def Xdd (tr : Traj) (i : Fin 3) : J2 := ⟨0, tr.Z1dd i, tr.Z2dd i⟩

/-- 一个场在轨道上的值：`v₀ + d₁ₖxᵏ + ½d₂ₖₗxᵏxˡ`。 -/
def taylor (tr : Traj) (v0 : ℝ) (d1 : Fin 3 → ℝ) (d2 : Fin 3 → Fin 3 → ℝ) : J2 :=
  J2.const v0 + s3 (fun k => J2.smul (d1 k) (X tr k))
    + s3 (fun k => s3 (fun l => J2.smul (d2 k l / 2) (X tr k * X tr l)))

/-- 背景与扰动的全部 jet。 -/
structure Fields where
  a : Fin 3 → ℝ
  ad : Fin 3 → ℝ
  Rm : Fin 3 → Fin 3 → ℝ
  W : Fin 3 → Fin 3 → Fin 3 → ℝ
  Wd : Fin 3 → Fin 3 → Fin 3 → ℝ
  T : Fin 3 → Fin 3 → Fin 3 → ℝ
  S : Fin 3 → Fin 3 → Fin 3 → Fin 3 → ℝ
  D : Fin 4 → Fin 4 → Fin 4 → Fin 4 → Fin 4 → ℝ
  E : Fin 3 → ℝ
  dE : Fin 3 → Fin 3 → ℝ
  ddE : Fin 3 → Fin 3 → Fin 3 → ℝ
  Fs : Fin 3 → Fin 3 → ℝ
  dFs : Fin 3 → Fin 3 → Fin 3 → ℝ
  ddFs : Fin 3 → Fin 3 → Fin 3 → Fin 3 → ℝ
  h : Fin 4 → Fin 4 → ℝ
  dh : Fin 4 → Fin 4 → Fin 4 → ℝ
  ddh : Fin 4 → Fin 4 → Fin 4 → Fin 4 → ℝ
  j : Fin 4 → Fin 4 → ℝ
  dj : Fin 4 → Fin 4 → Fin 4 → ℝ
  f : Fin 4 → Fin 4 → ℝ
  df : Fin 4 → Fin 4 → Fin 4 → ℝ
  k : Fin 4 → Fin 4 → ℝ

variable (P : Fields) (tr : Traj)

/-- 读取后的扰动：`h_{μν}`、`∂_ρh_{μν}`、`∂_σ∂_ρh_{μν}`（各对指标对称）等。 -/
def hS (m n : Fin 4) : ℝ := sym2 P.h m n
def dhS (r m n : Fin 4) : ℝ := sym2 (P.dh r) m n
def ddhS (s r m n : Fin 4) : ℝ := if s ≤ r then sym2 (P.ddh s r) m n else sym2 (P.ddh r s) m n
def jS (m n : Fin 4) : ℝ := sym2 P.j m n
def djS (r m n : Fin 4) : ℝ := sym2 (P.dj r) m n
def fA (m n : Fin 4) : ℝ := asym2 P.f m n
def dfA (r m n : Fin 4) : ℝ := asym2 (P.df r) m n
def kA (m n : Fin 4) : ℝ := asym2 P.k m n

/-- 度规 `G_{μν} = g + λh + λ²j` 在轨道上。 -/
def G (m n : Fin 4) : J2 :=
  taylor tr (if m = n then eta m else 0) (fun k => jdg P.a k.succ m n)
      (fun k l => jddg P.a P.ad (sym3 P.Rm) P.W P.S k.succ l.succ m n)
    + lam * taylor tr (hS P m n) (fun k => dhS P k.succ m n) (fun k l => ddhS P k.succ l.succ m n)
    + lam * lam * J2.const (jS P m n)

/-- `∂_r G_{μν}` 在轨道上。 -/
def dG (r m n : Fin 4) : J2 :=
  taylor tr (jdg P.a r m n) (fun k => jddg P.a P.ad (sym3 P.Rm) P.W P.S k.succ r m n)
      (fun k l => jdddg P.Wd P.T P.D k.succ l.succ r m n)
    + lam * taylor tr (dhS P r m n) (fun k => ddhS P k.succ r m n) (fun _ _ => 0)
    + lam * lam * J2.const (djS P r m n)

/-- 背景场强在轨道上。 -/
def Fb (m n : Fin 4) : J2 :=
  if m = 0 ∧ n = 0 then 0
  else if n = 0 then taylor tr (P.E (sp m)) (P.dE (sp m)) (P.ddE (sp m))
  else if m = 0 then -taylor tr (P.E (sp n)) (P.dE (sp n)) (P.ddE (sp n))
  else taylor tr (P.Fs (sp m) (sp n)) (P.dFs (sp m) (sp n)) (P.ddFs (sp m) (sp n))

/-- 场强 `F + λf + λ²k` 在轨道上。 -/
def Ft (m n : Fin 4) : J2 :=
  Fb P tr m n + lam * taylor tr (fA P m n) (fun k => dfA P k.succ m n) (fun _ _ => 0)
    + lam * lam * J2.const (kA P m n)

/-- `D = G - η`。 -/
def Dm (m n : Fin 4) : J2 := G P tr m n - J2.const (if m = n then eta m else 0)

/-- 逆度规 `η - ηDη + ηDηDη`。 -/
def Gi (m n : Fin 4) : J2 :=
  J2.const (if m = n then eta m else 0) - J2.smul (eta m * eta n) (Dm P tr m n)
    + s4 (fun p => J2.smul (eta m * eta p * eta n) (Dm P tr m p * Dm P tr p n))

/-- `Γ^m_{bc} = ½G^{ms}(∂_bG_{sc} + ∂_cG_{sb} - ∂_sG_{bc})`。 -/
def Gam (m b c : Fin 4) : J2 :=
  J2.smul (1 / 2) (s4 (fun s => Gi P tr m s * (dG P tr b s c + dG P tr c s b - dG P tr s b c)))

/-- `-G_{αβ}ẋ^αẋ^β`。 -/
def norm : J2 := -s4 (fun al => s4 (fun be => G P tr al be * Xd tr al * Xd tr be))

/-- 归一化因子 `1 + u/2 - u²/8`，`u = norm - 1`。 -/
def sq : J2 :=
  1 + J2.smul (1 / 2) (norm P tr - 1) - J2.smul (1 / 8) ((norm P tr - 1) * (norm P tr - 1))

/-- `F^m_n = G^{ms}F_{sn}`。 -/
def Fup (m n : Fin 4) : J2 := s4 (fun s => Gi P tr m s * Ft P tr s n)

/-- Lorentz 力方程的残差 `ẍⁱ - (力)ⁱ`（空间分量 `i`）。 -/
def resid (qM : ℝ) (i : Fin 3) : J2 :=
  Xdd tr i
    - (-s4 (fun al => s4 (fun be => Gam P tr i.succ al be * Xd tr al * Xd tr be))
        + s4 (fun al => s4 (fun be => Gam P tr 0 al be * Xd tr al * Xd tr be)) * Xd tr i.succ)
    - J2.smul qM (sq P tr * (s4 (fun n => Fup P tr i.succ n * Xd tr n)
        - s4 (fun n => Fup P tr 0 n * Xd tr n) * Xd tr i.succ))

/-! ## 正文的式子 `eq:LP`–`eq:Nhh`（`T` 形式） -/

/-- `𝒦ᵢ[Z] = -R_{0i0j}Zʲ + (q/M)(Zᵏ∂ₖF_{i0} + F_{ij}Żʲ)`。 -/
def Kop (qM : ℝ) (Z Zd : Fin 3 → ℝ) (i : Fin 3) : ℝ :=
  -∑ j, sym3 P.Rm i j * Z j + qM * (∑ k, P.dE i k * Z k + ∑ j, P.Fs i j * Zd j)

/-- `𝒫ᵢ[h, f] = (q/M)f_{i0} - ½aᵢh₀₀ - h_{i0,0} + ½h_{00,i}`。 -/
def Pop (qM : ℝ) (hh : Fin 4 → Fin 4 → ℝ) (dhh : Fin 4 → Fin 4 → Fin 4 → ℝ)
    (ff : Fin 4 → Fin 4 → ℝ) (i : Fin 3) : ℝ :=
  qM * ff i.succ 0 - P.a i * hh 0 0 / 2 - dhh 0 i.succ 0 + dhh i.succ 0 0 / 2

/-- `𝒩^{ZZ}ᵢ`，其中 `g₀₀` 三阶项写成 `-(3/2)T_{ijk}ZʲZᵏ`（`eq:g00cubic` 把它化为正文的 `∇R` 形式）。 -/
def NZZ (qM : ℝ) (i : Fin 3) : ℝ :=
  let Z := tr.Z1; let Zd := tr.Z1d
  2 * ∑ k, ∑ j, P.W k i j * Z k * Zd j + 2 / 3 * ∑ j, ∑ k, P.Wd j i k * Z j * Z k
    - 3 / 2 * ∑ j, ∑ k, P.T i j k * Z j * Z k
    + P.a i / 2 * ∑ j, ∑ k, sym3 P.Rm j k * Z j * Z k
    + Zd i * (∑ j, P.ad j * Z j + ∑ j, P.a j * Zd j) - P.a i / 2 * ∑ j, Zd j ^ 2
    + qM * ((∑ k, ∑ l, P.ddE i k l * Z k * Z l) / 2 + ∑ j, ∑ k, P.dFs i j k * Z k * Zd j)
    + (∑ j, P.a j * Z j) * qM * (∑ k, P.dE i k * Z k + ∑ j, P.Fs i j * Zd j)

/-- `𝒩^{Zh}ᵢ`。 -/
def NZh (qM : ℝ) (i : Fin 3) : ℝ :=
  let Z := tr.Z1; let Zd := tr.Z1d
  ∑ j, Z j * (qM * dfA P j.succ i.succ 0 + ddhS P i.succ j.succ 0 0 / 2 - ddhS P 0 j.succ i.succ 0)
    + qM * ∑ j, fA P i.succ j.succ * Zd j
    - ∑ j, Zd j * (dhS P j.succ 0 i.succ - dhS P i.succ 0 j.succ + dhS P 0 i.succ j.succ)
    - Zd i * dhS P 0 0 0 / 2
    - ∑ k, hS P i.succ k.succ * Kop P qM Z Zd k
    - hS P 0 0 / 2 * qM * (∑ k, P.dE i k * Z k + ∑ j, P.Fs i j * Zd j)
    + P.a i * (∑ j, P.a j * Z j) * hS P 0 0 / 2 - P.a i * (∑ j, Z j * dhS P j.succ 0 0) / 2
    + (∑ j, P.ad j * Z j + ∑ j, P.a j * Zd j) * hS P 0 i.succ
    - P.a i * ∑ j, Zd j * hS P 0 j.succ + qM * (∑ j, P.a j * Z j) * fA P i.succ 0

/-- `𝒩^{hh}ᵢ`。 -/
def Nhh (qM : ℝ) (i : Fin 3) : ℝ :=
  -∑ k, hS P i.succ k.succ * Pop P qM (hS P) (dhS P) (fA P) k
    - hS P 0 i.succ * dhS P 0 0 0 / 2 - P.a i * hS P 0 0 ^ 2 / 8 - qM * hS P 0 0 * fA P i.succ 0 / 2

/-- `eq:eom2x` 的右边（`T` 形式）。 -/
def rhs (qM : ℝ) (i : Fin 3) : ℝ :=
  Kop P qM tr.Z2 tr.Z2d i + Pop P qM (jS P) (djS P) (kA P) i + NZZ P tr qM i + NZh P tr qM i
    + Nhh P qM i

set_option maxHeartbeats 0 in
-- 三个分量逐一展开截断代数中的全部求和，耗时较长。
/-- `eq:eom2x`–`eq:Nhh`：Lorentz 力方程沿 `x = λZ⁽¹⁾ + λ²Z⁽²⁾` 展开的 `λ²` 系数（`T` 形式）。
前提：零阶方程 `aₖ = (q/M)Eₖ`（`qM = q/M`），`T` 对称，`R_{0jik}` 满足 Riemann 对称性。 -/
theorem eom2x (P : Fields) (tr : Traj) (qM : ℝ) (ha : ∀ k, P.a k = qM * P.E k)
    (hT1 : ∀ k l m, P.T k l m = P.T l k m) (hT2 : ∀ k l m, P.T k l m = P.T k m l)
    (hWa : ∀ j i k, P.W j i k = -P.W j k i) (hWc : ∀ j i k, P.W j i k + P.W i k j + P.W k j i = 0)
    (i : Fin 3) : (resid P tr qM i).c2 = tr.Z2dd i - rhs P tr qM i := by
  fin_cases i
  · simp [resid, Xdd, Xd, X, Gam, Gi, Dm, G, dG, Fup, Ft, Fb, sq, norm, taylor, s4, s3, lam,
      hS, dhS, ddhS, jS, djS, fA, dfA, kA, sym2, asym2, sym3, jdg, jddg, jdddg, sp, eta, rhs,
      Kop, Pop, NZZ, NZh, Nhh, Fin.sum_univ_three, ha]
    linear_combination (-3*tr.Z1 1*tr.Z1 2/2) * hT2 0 2 1 + (3*tr.Z1 0*tr.Z1 1/2) * hT2 0 1 0
      + (3*tr.Z1 0*tr.Z1 1/2) * hT1 1 0 0 + (3*tr.Z1 1^2/2) * hT1 1 0 1
      + (3*tr.Z1 1^2/2) * hT2 1 1 0 + (3*tr.Z1 1*tr.Z1 2/2) * hT1 1 0 2
      + (3*tr.Z1 1*tr.Z1 2/2) * hT2 1 2 0 + (3*tr.Z1 0*tr.Z1 2/2) * hT2 0 2 0
      + (3*tr.Z1 0*tr.Z1 2/2) * hT1 2 0 0 + (3*tr.Z1 1*tr.Z1 2/2) * hT1 1 0 2
      + (3*tr.Z1 1*tr.Z1 2/2) * hT2 1 2 0 + (3*tr.Z1 1*tr.Z1 2/2) * hT1 2 1 0
      + (3*tr.Z1 2^2/2) * hT1 2 0 2 + (3*tr.Z1 2^2/2) * hT2 2 2 0 + (tr.Z1 0*tr.Z1d 0) * hWa 0 0 0
      + (4*tr.Z1 0*tr.Z1d 1/3) * hWa 0 0 1 + (4*tr.Z1 0*tr.Z1d 2/3) * hWa 0 0 2
      + (tr.Z1 1*tr.Z1d 1/3) * hWa 0 1 1 + (2*tr.Z1 2*tr.Z1d 1/3) * hWa 0 1 2
      + (-2*tr.Z1 2*tr.Z1d 1/3) * hWc 0 2 1 + (2*tr.Z1 2*tr.Z1d 1/3) * hWa 1 0 2
      + (2*tr.Z1 1*tr.Z1d 2/3) * hWc 0 2 1 + (-2*tr.Z1 1*tr.Z1d 2/3) * hWa 1 0 2
      + (tr.Z1 2*tr.Z1d 2/3) * hWa 0 2 2 + (2*tr.Z1 0*tr.Z1d 1/3 - 2*tr.Z1 1*tr.Z1d 0) * hWa 0 0 1
      + (-2*tr.Z1 0*tr.Z1d 1/3 + 2*tr.Z1 1*tr.Z1d 0) * hWc 0 0 1
      + (-tr.Z1 1*tr.Z1d 1/3) * hWa 0 1 1 + (2*tr.Z1 1*tr.Z1d 1/3) * hWc 0 1 1
      + (4*tr.Z1 1*tr.Z1d 2/3 - 2*tr.Z1 2*tr.Z1d 1/3) * hWa 1 0 2
      + (2*tr.Z1 0*tr.Z1d 2/3 - 2*tr.Z1 2*tr.Z1d 0) * hWa 0 0 2
      + (-2*tr.Z1 0*tr.Z1d 2/3 + 2*tr.Z1 2*tr.Z1d 0) * hWc 0 0 2
      + (2*tr.Z1 1*tr.Z1d 2/3 - 4*tr.Z1 2*tr.Z1d 1/3) * hWa 0 1 2
      + (-2*tr.Z1 1*tr.Z1d 2/3 + 4*tr.Z1 2*tr.Z1d 1/3) * hWc 0 1 2
      + (-2*tr.Z1 1*tr.Z1d 2/3 + 4*tr.Z1 2*tr.Z1d 1/3) * hWc 0 2 1
      + (2*tr.Z1 1*tr.Z1d 2/3 - 4*tr.Z1 2*tr.Z1d 1/3) * hWa 1 0 2
      + (-tr.Z1 2*tr.Z1d 2/3) * hWa 0 2 2 + (2*tr.Z1 2*tr.Z1d 2/3) * hWc 0 2 2
  · simp [resid, Xdd, Xd, X, Gam, Gi, Dm, G, dG, Fup, Ft, Fb, sq, norm, taylor, s4, s3, lam,
      hS, dhS, ddhS, jS, djS, fA, dfA, kA, sym2, asym2, sym3, jdg, jddg, jdddg, sp, eta, rhs,
      Kop, Pop, NZZ, NZh, Nhh, Fin.sum_univ_three, ha]
    linear_combination (3*tr.Z1 0*tr.Z1 2/2) * hT2 0 2 1 + (-3*tr.Z1 0^2/2) * hT2 0 1 0
      + (-3*tr.Z1 0^2/2) * hT1 1 0 0 + (-3*tr.Z1 0*tr.Z1 2/2) * hT1 1 0 2
      + (-3*tr.Z1 0*tr.Z1 1/2) * hT1 1 0 1 + (-3*tr.Z1 0*tr.Z1 1/2) * hT2 1 1 0
      + (-3*tr.Z1 0*tr.Z1 2/2) * hT1 1 0 2 + (-3*tr.Z1 0*tr.Z1 2/2) * hT2 1 2 0
      + (3*tr.Z1 0*tr.Z1 2/2) * hT2 0 2 1 + (3*tr.Z1 0*tr.Z1 2/2) * hT1 2 0 1
      + (3*tr.Z1 1*tr.Z1 2/2) * hT2 1 2 1 + (3*tr.Z1 1*tr.Z1 2/2) * hT1 2 1 1
      + (3*tr.Z1 2^2/2) * hT1 2 1 2 + (3*tr.Z1 2^2/2) * hT2 2 2 1
      + (2*tr.Z1 0*tr.Z1d 0/3) * hWa 0 0 1 + (tr.Z1 0*tr.Z1d 1 - tr.Z1 1*tr.Z1d 0/3) * hWa 0 1 1
      + (4*tr.Z1 0*tr.Z1d 2/3 - 2*tr.Z1 2*tr.Z1d 0/3) * hWa 0 1 2
      + (-4*tr.Z1 0*tr.Z1d 2/3 + 2*tr.Z1 2*tr.Z1d 0/3) * hWc 0 2 1
      + (4*tr.Z1 0*tr.Z1d 2/3 - 2*tr.Z1 2*tr.Z1d 0/3) * hWa 1 0 2
      + (2*tr.Z1 0*tr.Z1d 2/3) * hWc 0 2 1 + (-2*tr.Z1 0*tr.Z1d 2/3) * hWa 1 0 2
      + (-2*tr.Z1 0*tr.Z1d 0/3) * hWa 0 0 1 + (2*tr.Z1 0*tr.Z1d 0/3) * hWc 0 0 1
      + (-2*tr.Z1 1*tr.Z1d 0/3) * hWa 0 1 1 + (4*tr.Z1 1*tr.Z1d 0/3) * hWc 0 1 1
      + (2*tr.Z1 2*tr.Z1d 0/3) * hWa 1 0 2 + (tr.Z1 1*tr.Z1d 1) * hWa 1 1 1
      + (4*tr.Z1 1*tr.Z1d 2/3) * hWa 1 1 2 + (tr.Z1 2*tr.Z1d 2/3) * hWa 1 2 2
      + (-2*tr.Z1 2*tr.Z1d 0/3) * hWa 0 1 2 + (2*tr.Z1 2*tr.Z1d 0/3) * hWc 0 1 2
      + (2*tr.Z1 2*tr.Z1d 0/3) * hWc 0 2 1 + (-2*tr.Z1 2*tr.Z1d 0/3) * hWa 1 0 2
      + (2*tr.Z1 1*tr.Z1d 2/3 - 2*tr.Z1 2*tr.Z1d 1) * hWa 1 1 2
      + (-2*tr.Z1 1*tr.Z1d 2/3 + 2*tr.Z1 2*tr.Z1d 1) * hWc 1 1 2
      + (-tr.Z1 2*tr.Z1d 2/3) * hWa 1 2 2 + (2*tr.Z1 2*tr.Z1d 2/3) * hWc 1 2 2
  · simp [resid, Xdd, Xd, X, Gam, Gi, Dm, G, dG, Fup, Ft, Fb, sq, norm, taylor, s4, s3, lam,
      hS, dhS, ddhS, jS, djS, fA, dfA, kA, sym2, asym2, sym3, jdg, jddg, jdddg, sp, eta, rhs,
      Kop, Pop, NZZ, NZh, Nhh, Fin.sum_univ_three, ha]
    linear_combination (3*tr.Z1 0*tr.Z1 1/2) * hT1 1 0 2 + (-3*tr.Z1 0^2/2) * hT2 0 2 0
      + (-3*tr.Z1 0^2/2) * hT1 2 0 0 + (-3*tr.Z1 0*tr.Z1 1/2) * hT2 0 2 1
      + (-3*tr.Z1 0*tr.Z1 1/2) * hT1 2 0 1 + (-3*tr.Z1 0*tr.Z1 1/2) * hT1 1 0 2
      + (-3*tr.Z1 0*tr.Z1 1/2) * hT2 1 2 0 + (-3*tr.Z1 0*tr.Z1 1/2) * hT1 2 1 0
      + (-3*tr.Z1 1^2/2) * hT2 1 2 1 + (-3*tr.Z1 1^2/2) * hT1 2 1 1
      + (-3*tr.Z1 0*tr.Z1 2/2) * hT1 2 0 2 + (-3*tr.Z1 0*tr.Z1 2/2) * hT2 2 2 0
      + (-3*tr.Z1 1*tr.Z1 2/2) * hT1 2 1 2 + (-3*tr.Z1 1*tr.Z1 2/2) * hT2 2 2 1
      + (2*tr.Z1 0*tr.Z1d 0/3) * hWa 0 0 2 + (2*tr.Z1 0*tr.Z1d 1/3) * hWa 0 1 2
      + (-2*tr.Z1 0*tr.Z1d 1/3) * hWc 0 2 1 + (2*tr.Z1 0*tr.Z1d 1/3) * hWa 1 0 2
      + (4*tr.Z1 0*tr.Z1d 1/3 - 2*tr.Z1 1*tr.Z1d 0/3) * hWc 0 2 1
      + (-4*tr.Z1 0*tr.Z1d 1/3 + 2*tr.Z1 1*tr.Z1d 0/3) * hWa 1 0 2
      + (tr.Z1 0*tr.Z1d 2 - tr.Z1 2*tr.Z1d 0/3) * hWa 0 2 2 + (2*tr.Z1 1*tr.Z1d 0/3) * hWa 1 0 2
      + (2*tr.Z1 1*tr.Z1d 1/3) * hWa 1 1 2 + (tr.Z1 1*tr.Z1d 2 - tr.Z1 2*tr.Z1d 1/3) * hWa 1 2 2
      + (-2*tr.Z1 0*tr.Z1d 0/3) * hWa 0 0 2 + (2*tr.Z1 0*tr.Z1d 0/3) * hWc 0 0 2
      + (-2*tr.Z1 1*tr.Z1d 0/3) * hWa 0 1 2 + (2*tr.Z1 1*tr.Z1d 0/3) * hWc 0 1 2
      + (2*tr.Z1 1*tr.Z1d 0/3) * hWc 0 2 1 + (-2*tr.Z1 1*tr.Z1d 0/3) * hWa 1 0 2
      + (-2*tr.Z1 2*tr.Z1d 0/3) * hWa 0 2 2 + (4*tr.Z1 2*tr.Z1d 0/3) * hWc 0 2 2
      + (-2*tr.Z1 1*tr.Z1d 1/3) * hWa 1 1 2 + (2*tr.Z1 1*tr.Z1d 1/3) * hWc 1 1 2
      + (-2*tr.Z1 2*tr.Z1d 1/3) * hWa 1 2 2 + (4*tr.Z1 2*tr.Z1d 1/3) * hWc 1 2 2
      + (tr.Z1 2*tr.Z1d 2) * hWa 2 2 2

set_option maxHeartbeats 4000000 in
-- 三个分量逐一展开截断代数中的全部求和。
/-- `λ⁰` 阶：在零阶方程 `aₖ = (q/M)Eₖ` 下残差为零。 -/
theorem eom2x_c0 (P : Fields) (tr : Traj) (qM : ℝ) (ha : ∀ k, P.a k = qM * P.E k) (i : Fin 3) :
    (resid P tr qM i).c0 = 0 := by
  fin_cases i <;>
    simp [resid, Xdd, Xd, X, Gam, Gi, Dm, G, dG, Fup, Ft, Fb, sq, norm, taylor, s4, s3, lam, hS,
      dhS, ddhS, jS, djS, fA, dfA, kA, sym2, asym2, sym3, jdg, jddg, jdddg, sp, eta, ha]

set_option maxHeartbeats 4000000 in
-- 三个分量逐一展开截断代数中的全部求和。
/-- `λ¹` 阶：残差正是一阶方程 `eq:eom1`，`Z̈⁽¹⁾ᵢ = 𝒦ᵢ[Z⁽¹⁾] + 𝒫ᵢ[h, f]`。 -/
theorem eom2x_c1 (P : Fields) (tr : Traj) (qM : ℝ) (ha : ∀ k, P.a k = qM * P.E k) (i : Fin 3) :
    (resid P tr qM i).c1
      = tr.Z1dd i - (Kop P qM tr.Z1 tr.Z1d i + Pop P qM (hS P) (dhS P) (fA P) i) := by
  fin_cases i <;>
    simp [resid, Xdd, Xd, X, Gam, Gi, Dm, G, dG, Fup, Ft, Fb, sq, norm, taylor, s4, s3, lam, hS,
      dhS, ddhS, jS, djS, fA, dfA, kA, sym2, asym2, sym3, jdg, jddg, jdddg, sp, eta, Kop, Pop,
      Fin.sum_univ_three, ha] <;> ring

/-- 与正文 `eq:NZZ` 的衔接：若 `T` 由 `eq:g00cubic` 给出，即
`9T_{ijk} = (∇ₖR_{0i0j} + ∇ᵢR_{0j0k} + ∇ⱼR_{0k0i}) + 4(aₖR_{0i0j} + aᵢR_{0j0k} + aⱼR_{0k0i})`
（`Dn k i j = ∇ₖR_{0i0j}`，对 `i j` 对称；`R` 对称），则
`-(3/2)T_{ijk}ZʲZᵏ + ½aᵢR_{0j0k}ZʲZᵏ = -⅓∇ₖR_{0i0j}ZʲZᵏ - ⅙∇ᵢR_{0j0k}ZʲZᵏ - ⁴⁄₃(a·Z)R_{0i0j}Zʲ
- ⅙aᵢR_{0j0k}ZʲZᵏ`。 -/
theorem nzz_nabla (a Z : Fin 3 → ℝ) (R : Fin 3 → Fin 3 → ℝ) (Dn T : Fin 3 → Fin 3 → Fin 3 → ℝ)
    (hR : ∀ i j, R i j = R j i) (hD : ∀ k i j, Dn k i j = Dn k j i)
    (hT : ∀ i j k, 9 * T i j k = Dn k i j + Dn i j k + Dn j k i
      + 4 * (a k * R i j + a i * R j k + a j * R k i)) (i : Fin 3) :
    -(3 / 2) * ∑ j, ∑ k, T i j k * Z j * Z k + a i / 2 * ∑ j, ∑ k, R j k * Z j * Z k
      = -(1 / 3) * ∑ j, ∑ k, Dn k i j * Z j * Z k - 1 / 6 * ∑ j, ∑ k, Dn i j k * Z j * Z k
        - 4 / 3 * (∑ j, a j * Z j) * ∑ j, R i j * Z j - a i / 6 * ∑ j, ∑ k, R j k * Z j * Z k := by
  have key : ∀ j k, T i j k = (Dn k i j + Dn i j k + Dn j k i
      + 4 * (a k * R i j + a i * R j k + a j * R k i)) / 9 := by
    intro j k; have := hT i j k; linarith
  simp only [key, Fin.sum_univ_three]
  fin_cases i <;> simp [hR 1 0, hR 2 0, hR 2 1, hD 0 1 0, hD 0 2 0, hD 0 2 1, hD 1 1 0, hD 1 2 0,
    hD 1 2 1, hD 2 1 0, hD 2 2 0, hD 2 2 1] <;> ring

/-! ## 逆度规与归一化因子的接口 -/

/-- 一般情形：对常数项为零的任意 `J2` 矩阵 `D`，`(η - ηDη + ηDηDη)(η + D) = I`。 -/
theorem inv_series (D : Fin 4 → Fin 4 → J2) (hD : ∀ m n, (D m n).c0 = 0) (m n : Fin 4) :
    s4 (fun s => (J2.const (if m = s then eta m else 0) - J2.smul (eta m * eta s) (D m s)
        + s4 (fun p => J2.smul (eta m * eta p * eta s) (D m p * D p s)))
        * (J2.const (if s = n then eta s else 0) + D s n))
      = J2.const (if m = n then 1 else 0) := by
  have h := hD
  fin_cases m <;> fin_cases n <;> ext <;>
    simp [s4, eta, h] <;> ring

/-- `D = G - η` 的常数项为零（`λ = 0` 时度规为 `η`）。 -/
theorem Dm_c0 (m n : Fin 4) : (Dm P tr m n).c0 = 0 := by
  fin_cases m <;> fin_cases n <;>
    simp [Dm, G, taylor, s3, lam, X, jdg, jddg, eta]

set_option maxHeartbeats 4000000 in
-- 展开 16 个分量。
/-- `Gi` 是截断度规的逆：`Σₛ Gi^{ms}G_{sn} = δ^m_n`（在 `ℝ[λ]/(λ³)` 中）。 -/
theorem Gi_inv (m n : Fin 4) :
    s4 (fun s => Gi P tr m s * G P tr s n) = J2.const (if m = n then 1 else 0) := by
  have hG : ∀ s n, G P tr s n = J2.const (if s = n then eta s else 0) + Dm P tr s n := by
    intro s n; ext <;> simp [Dm]
  simp only [hG]
  exact inv_series (Dm P tr) (Dm_c0 P tr) m n

/-- 归一化 `-G_{αβ}ẋ^αẋ^β` 的常数项为 `1`（`λ = 0` 时粒子静止）。 -/
theorem norm_c0 : (norm P tr).c0 = 1 := by
  simp [norm, s4, G, Xd, taylor, s3, lam, X, jdg, jddg, eta]

/-- 归一化因子确实是平方根：`sq² = -G_{αβ}ẋ^αẋ^β`。 -/
theorem sq_sq : sq P tr * sq P tr = norm P tr := by
  have h : (norm P tr - 1).c0 = 0 := by simp [norm_c0]
  have := J2.sqrt_one_add (norm P tr - 1) h
  rw [sq, this]; ext <;> simp

end ChargedBH.Eom2
