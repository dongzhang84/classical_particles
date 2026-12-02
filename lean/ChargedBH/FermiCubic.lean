module

public import Mathlib

/-!
# `g₀₀` 在加速 Fermi 坐标中的三阶系数（`eq:g00cubic`）

在世界线上一点（`x = 0`）用 jet 证明：加速、不转动的 Fermi 坐标中
`g₀₀ = -(1 + a·x)² - R_{0i0j}xⁱxʲ - T_{ijk}xⁱxʲxᵏ + O(x⁴)` 的三阶系数满足
`T_{ijk} = ⅓∇_{(k}R_{|0|i|0|j)} + ⁴⁄₃a_{(k}R_{|0|i|0|j)}`，即正文 `eq:g00cubic`。

度规在该点为 `η`。度规的一阶、二阶导数由 `eq:fermiacc` 完全确定（`jdg`、`jddg`，背景系数取到对时间
的一阶：`a`、`ȧ`、`E = R_{0i0j}`、`W j i k = R_{0jik}`、`S i k j l = R_{ikjl}`）。三阶导数中由 Fermi
形式确定的只有三类：`∂ₖ∂ₗ∂ₘg₀₀ = -6T_{klm}`，`∂ₜ∂ₖ∂ₗg_{0i} = -⅔(Ẇ_{kil} + Ẇ_{lik})`，
`∂ₜ∂ₜ∂ₖg_{ij} = 0`；其余三阶导数是任意数组 `D`（结论与它无关）。Riemann 张量、它的导数和协变导数
按标准公式由这些 jet 写成定义（`Riem`、`dRiem`、`nablaR`，约定与正文相同）。所需的前提只有 `E`、`T`
的对称性和 Riemann 张量 `Ẇ`、`S` 的代数对称性。逐个指标的 `linear_combination` 系数由 SymPy 生成。
-/

@[expose] public noncomputable section
open Finset

namespace ChargedBH.FermiCubic

/-- 四维指标中的空间指标 `1, 2, 3` 对应三维指标 `0, 1, 2`（`0` 只在不用到时出现）。 -/
def sp : Fin 4 → Fin 3
  | 0 => 0
  | 1 => 0
  | 2 => 1
  | 3 => 2

/-- Minkowski 度规的对角元。 -/
def eta (μ : Fin 4) : ℝ := if μ = 0 then -1 else 1

/-- 指标全在下的 Christoffel 符号 `Γ_{d,bc}`（`dg r μ ν = ∂_r g_{μν}`）。 -/
def ChL (dg : Fin 4 → Fin 4 → Fin 4 → ℝ) (d b c : Fin 4) : ℝ :=
  (dg b d c + dg c d b - dg d b c) / 2

/-- `Γ^a_{bc}`（该点 `g = η`）。 -/
def ChU (dg : Fin 4 → Fin 4 → Fin 4 → ℝ) (a b c : Fin 4) : ℝ := eta a * ChL dg a b c

/-- `∂ₖΓ^a_{bc}`，含逆度规的导数 `∂ₖg^{ad} = -η^{aa}η^{dd}∂ₖg_{ad}`。 -/
def dChU (dg : Fin 4 → Fin 4 → Fin 4 → ℝ) (ddg : Fin 4 → Fin 4 → Fin 4 → Fin 4 → ℝ)
    (k a b c : Fin 4) : ℝ :=
  eta a * ((ddg k b a c + ddg k c a b - ddg k a b c) / 2 - ∑ p, dg k a p * ChU dg p b c)

/-- Riemann 张量 `R_{abcd}`（MTW 约定）。 -/
def Riem (dg : Fin 4 → Fin 4 → Fin 4 → ℝ) (ddg : Fin 4 → Fin 4 → Fin 4 → Fin 4 → ℝ)
    (a b c d : Fin 4) : ℝ :=
  (ddg b c a d + ddg a d b c - ddg a c b d - ddg b d a c) / 2
    + ∑ e, eta e * (ChU dg e b c * ChU dg e a d - ChU dg e b d * ChU dg e a c)

/-- `∂ₖR_{abcd}`。 -/
def dRiem (dg : Fin 4 → Fin 4 → Fin 4 → ℝ) (ddg : Fin 4 → Fin 4 → Fin 4 → Fin 4 → ℝ)
    (dddg : Fin 4 → Fin 4 → Fin 4 → Fin 4 → Fin 4 → ℝ) (k a b c d : Fin 4) : ℝ :=
  (dddg k b c a d + dddg k a d b c - dddg k a c b d - dddg k b d a c) / 2
    + ∑ e, ∑ f, dg k e f * (ChU dg e b c * ChU dg f a d - ChU dg e b d * ChU dg f a c)
    + ∑ e, eta e * (dChU dg ddg k e b c * ChU dg e a d + ChU dg e b c * dChU dg ddg k e a d
        - dChU dg ddg k e b d * ChU dg e a c - ChU dg e b d * dChU dg ddg k e a c)

/-- 协变导数 `∇ₖR_{abcd}`。 -/
def nablaR (dg : Fin 4 → Fin 4 → Fin 4 → ℝ) (ddg : Fin 4 → Fin 4 → Fin 4 → Fin 4 → ℝ)
    (dddg : Fin 4 → Fin 4 → Fin 4 → Fin 4 → Fin 4 → ℝ) (k a b c d : Fin 4) : ℝ :=
  dRiem dg ddg dddg k a b c d
    - ∑ e, (ChU dg e k a * Riem dg ddg e b c d + ChU dg e k b * Riem dg ddg a e c d
        + ChU dg e k c * Riem dg ddg a b e d + ChU dg e k d * Riem dg ddg a b c e)

/-- Fermi 度规在 `x = 0` 的一阶导数：只有 `∂ₖg₀₀ = -2aₖ`。 -/
def jdg (a : Fin 3 → ℝ) (r μ ν : Fin 4) : ℝ :=
  if r ≠ 0 ∧ μ = 0 ∧ ν = 0 then -2 * a (sp r) else 0

/-- Fermi 度规在 `x = 0` 的二阶导数（`eq:fermiacc`，背景系数取到对时间的一阶）。 -/
def jddg (a ad : Fin 3 → ℝ) (E : Fin 3 → Fin 3 → ℝ) (W : Fin 3 → Fin 3 → Fin 3 → ℝ)
    (S : Fin 3 → Fin 3 → Fin 3 → Fin 3 → ℝ) (s r μ ν : Fin 4) : ℝ :=
  if s = 0 ∧ r = 0 then 0
  else if s = 0 then (if μ = 0 ∧ ν = 0 then -2 * ad (sp r) else 0)
  else if r = 0 then (if μ = 0 ∧ ν = 0 then -2 * ad (sp s) else 0)
  else if μ = 0 ∧ ν = 0 then -2 * a (sp s) * a (sp r) - 2 * E (sp s) (sp r)
  else if μ = 0 then -(2 / 3) * (W (sp s) (sp ν) (sp r) + W (sp r) (sp ν) (sp s))
  else if ν = 0 then -(2 / 3) * (W (sp s) (sp μ) (sp r) + W (sp r) (sp μ) (sp s))
  else -(1 / 3) * (S (sp μ) (sp s) (sp ν) (sp r) + S (sp μ) (sp r) (sp ν) (sp s))

/-- Fermi 度规在 `x = 0` 的三阶导数：Fermi 形式确定的三类分量，其余取任意数组 `D`。 -/
def jdddg (Wd : Fin 3 → Fin 3 → Fin 3 → ℝ) (T : Fin 3 → Fin 3 → Fin 3 → ℝ)
    (D : Fin 4 → Fin 4 → Fin 4 → Fin 4 → Fin 4 → ℝ) (t s r μ ν : Fin 4) : ℝ :=
  if t ≠ 0 ∧ s ≠ 0 ∧ r ≠ 0 ∧ μ = 0 ∧ ν = 0 then -6 * T (sp t) (sp s) (sp r)
  else if t = 0 ∧ s ≠ 0 ∧ r ≠ 0 ∧ μ = 0 ∧ ν ≠ 0 then
    -(2 / 3) * (Wd (sp s) (sp ν) (sp r) + Wd (sp r) (sp ν) (sp s))
  else if t ≠ 0 ∧ s = 0 ∧ r ≠ 0 ∧ μ = 0 ∧ ν ≠ 0 then
    -(2 / 3) * (Wd (sp t) (sp ν) (sp r) + Wd (sp r) (sp ν) (sp t))
  else if t ≠ 0 ∧ s ≠ 0 ∧ r = 0 ∧ μ = 0 ∧ ν ≠ 0 then
    -(2 / 3) * (Wd (sp t) (sp ν) (sp s) + Wd (sp s) (sp ν) (sp t))
  else if t = 0 ∧ s ≠ 0 ∧ r ≠ 0 ∧ μ ≠ 0 ∧ ν = 0 then
    -(2 / 3) * (Wd (sp s) (sp μ) (sp r) + Wd (sp r) (sp μ) (sp s))
  else if t ≠ 0 ∧ s = 0 ∧ r ≠ 0 ∧ μ ≠ 0 ∧ ν = 0 then
    -(2 / 3) * (Wd (sp t) (sp μ) (sp r) + Wd (sp r) (sp μ) (sp t))
  else if t ≠ 0 ∧ s ≠ 0 ∧ r = 0 ∧ μ ≠ 0 ∧ ν = 0 then
    -(2 / 3) * (Wd (sp t) (sp μ) (sp s) + Wd (sp s) (sp μ) (sp t))
  else if ((t = 0 ∧ s = 0 ∧ r ≠ 0) ∨ (t = 0 ∧ s ≠ 0 ∧ r = 0) ∨ (t ≠ 0 ∧ s = 0 ∧ r = 0))
      ∧ μ ≠ 0 ∧ ν ≠ 0 then 0
  else D t s r μ ν

/-- 一致性：由这些 jet 算出的 `R_{0i0j}` 正是 `E`。 -/
theorem riem_E (a ad : Fin 3 → ℝ) (E : Fin 3 → Fin 3 → ℝ) (W : Fin 3 → Fin 3 → Fin 3 → ℝ)
    (S : Fin 3 → Fin 3 → Fin 3 → Fin 3 → ℝ) (i j : Fin 3) :
    Riem (jdg a) (jddg a ad E W S) 0 i.succ 0 j.succ = E i j := by
  fin_cases i <;> fin_cases j <;>
    simp [Riem, ChU, ChL, eta, jdg, jddg, sp, Fin.sum_univ_four] <;> ring

set_option maxHeartbeats 16000000 in
-- 27 个指标组合逐一展开四维求和，整条定理的心跳累计超过默认上限；单个情形只需几秒。
/-- `eq:g00cubic`：`∇_{(k}R_{|0|i|0|j)} = 3T_{ijk} - ⁴⁄₃(aₖE_{ij} + aᵢE_{jk} + aⱼE_{ki})`，即
`T_{ijk} = ⅓∇_{(k}R_{|0|i|0|j)} + ⁴⁄₃a_{(k}R_{|0|i|0|j)}`。 -/
theorem g00_cubic (a ad : Fin 3 → ℝ) (E : Fin 3 → Fin 3 → ℝ)
    (W Wd T : Fin 3 → Fin 3 → Fin 3 → ℝ) (S : Fin 3 → Fin 3 → Fin 3 → Fin 3 → ℝ)
    (D : Fin 4 → Fin 4 → Fin 4 → Fin 4 → Fin 4 → ℝ)
    (hE : ∀ k l, E k l = E l k)
    (hT1 : ∀ k l m, T k l m = T l k m) (hT2 : ∀ k l m, T k l m = T k m l)
    (hWa : ∀ j i k, Wd j i k = -Wd j k i) (hWc : ∀ j i k, Wd j i k + Wd i k j + Wd k j i = 0)
    (hS1 : ∀ i k j l, S i k j l = -S k i j l) (hS2 : ∀ i k j l, S i k j l = -S i k l j)
    (hS3 : ∀ i k j l, S i k j l = S j l i k)
    (hS4 : ∀ i k j l, S i k j l + S i j l k + S i l k j = 0) (i j k : Fin 3) :
    (nablaR (jdg a) (jddg a ad E W S) (jdddg Wd T D) k.succ 0 i.succ 0 j.succ
      + nablaR (jdg a) (jddg a ad E W S) (jdddg Wd T D) i.succ 0 j.succ 0 k.succ
      + nablaR (jdg a) (jddg a ad E W S) (jdddg Wd T D) j.succ 0 k.succ 0 i.succ) / 3
      = 3 * T i j k - 4 / 3 * (a k * E i j + a i * E j k + a j * E k i) := by
  fin_cases i <;> fin_cases j <;> fin_cases k
  · simp [nablaR, dRiem, Riem, dChU, ChU, ChL, eta, jdg, jddg, jdddg, sp, Fin.sum_univ_four]
    linear_combination (-2/3) * hWa 0 0 0 + (a 0/6) * hS1 0 0 0 0 + (-a 1/2) * hS1 0 0 0 1
      + (2*a 1/3) * hS2 0 0 0 1 + (a 1/6) * hS3 0 0 0 1 + (-a 2/2) * hS1 0 0 0 2
      + (2*a 2/3) * hS2 0 0 0 2 + (a 2/6) * hS3 0 0 0 2 + (-2*a 1/3) * hS3 0 0 1 0
      + (-2*a 2/3) * hS3 0 0 2 0
  · simp [nablaR, dRiem, Riem, dChU, ChU, ChL, eta, jdg, jddg, jdddg, sp, Fin.sum_univ_four]
    linear_combination (-2) * hT2 0 0 1 + (-1) * hT1 0 1 0 + (-4/9) * hWc 0 0 1
      + (a 0/6) * hS1 0 0 0 1 + (-a 0/6) * hS3 0 0 0 1 + (a 0/9) * hS3 0 0 1 0
      + (7*a 1/36) * hS1 0 0 1 1 + (-a 1/6) * hS3 0 0 1 1 + (-5*a 1/18) * hS4 0 0 1 1
      + (-5*a 2/18) * hS1 0 0 1 2 + (a 2/2) * hS2 0 0 1 2 + (a 2/18) * hS3 0 0 1 2
      + (-a 2/18) * hS4 0 0 1 2 + (-2*a 2/9) * hS3 0 0 2 1 + (-5*a 2/18) * hS4 0 0 2 1
      + (a 1/6) * hS1 0 1 0 1 + (-a 2/18) * hS1 0 1 0 2 + (5*a 2/18) * hS2 0 1 0 2
      + (2*a 1/9) * hS1 0 1 1 0 + (-2*a 2/9) * hS3 0 1 2 0 + (2*a 2/9) * hS1 0 2 1 0
  · simp [nablaR, dRiem, Riem, dChU, ChU, ChL, eta, jdg, jddg, jdddg, sp, Fin.sum_univ_four]
    linear_combination (-2) * hT2 0 0 2 + (-1) * hT1 0 2 0 + (-4/9) * hWc 0 0 2
      + (a 0/6) * hS1 0 0 0 2 + (-a 0/6) * hS3 0 0 0 2 + (5*a 1/18) * hS2 0 0 1 2
      + (-2*a 1/9) * hS3 0 0 1 2 + (-a 1/18) * hS4 0 0 1 2 + (a 0/9) * hS3 0 0 2 0
      + (-7*a 1/36) * hS1 0 0 2 1 + (a 1/18) * hS3 0 0 2 1 + (7*a 2/36) * hS1 0 0 2 2
      + (-a 2/6) * hS3 0 0 2 2 + (-5*a 2/18) * hS4 0 0 2 2 + (2*a 1/9) * hS1 0 1 0 2
      + (-5*a 1/18) * hS2 0 1 0 2 + (2*a 1/9) * hS1 0 1 2 0 + (a 1/18) * hS3 0 1 2 0
      + (a 2/6) * hS1 0 2 0 2 + (2*a 2/9) * hS1 0 2 2 0
  · simp [nablaR, dRiem, Riem, dChU, ChU, ChL, eta, jdg, jddg, jdddg, sp, Fin.sum_univ_four]
    linear_combination (1) * hT2 0 0 1 + (-1) * hT1 0 1 0 + (-4/9) * hWc 0 0 1
      + (a 0/6) * hS1 0 0 0 1 + (-a 0/6) * hS3 0 0 0 1 + (a 0/9) * hS3 0 0 1 0
      + (7*a 1/36) * hS1 0 0 1 1 + (-a 1/6) * hS3 0 0 1 1 + (-5*a 1/18) * hS4 0 0 1 1
      + (-5*a 2/18) * hS1 0 0 1 2 + (a 2/2) * hS2 0 0 1 2 + (a 2/18) * hS3 0 0 1 2
      + (-a 2/18) * hS4 0 0 1 2 + (-2*a 2/9) * hS3 0 0 2 1 + (-5*a 2/18) * hS4 0 0 2 1
      + (a 1/6) * hS1 0 1 0 1 + (-a 2/18) * hS1 0 1 0 2 + (5*a 2/18) * hS2 0 1 0 2
      + (2*a 1/9) * hS1 0 1 1 0 + (-2*a 2/9) * hS3 0 1 2 0 + (2*a 2/9) * hS1 0 2 1 0
  · simp [nablaR, dRiem, Riem, dChU, ChU, ChL, eta, jdg, jddg, jdddg, sp, Fin.sum_univ_four]
    linear_combination (-2) * hT1 0 1 1 + (-1) * hT2 1 0 1 + (-4/9) * hWc 0 1 1
      + (-a 0/12) * hS1 0 0 1 1 + (a 0/18) * hS3 0 0 1 1 + (5*a 0/18) * hS4 0 0 1 1
      + (-a 0/18) * hS1 0 1 0 1 + (-a 0/9) * hS1 0 1 1 0 + (a 1/3) * hS1 0 1 1 1
      + (-a 1/6) * hS2 0 1 1 1 + (-a 1/9) * hS3 0 1 1 1 + (-a 2/3) * hS1 0 1 1 2
      + (5*a 2/9) * hS2 0 1 1 2 + (a 2/18) * hS3 0 1 1 2 + (-a 2/3) * hS4 0 1 1 2
      + (-2*a 2/9) * hS3 0 1 2 1 + (2*a 2/9) * hS1 0 2 1 1 + (a 2/18) * hS3 0 2 1 1
      + (-a 1/6) * hS3 1 0 1 1 + (2*a 2/9) * hS2 1 0 1 2 + (a 2/18) * hS3 1 0 1 2
      + (-2*a 2/9) * hS3 1 0 2 1
  · simp [nablaR, dRiem, Riem, dChU, ChU, ChL, eta, jdg, jddg, jdddg, sp, Fin.sum_univ_four]
    linear_combination (a 2/3) * hE 0 1 + (-a 1/3) * hE 0 2 + (a 0/3) * hE 1 2 + (-1) * hT1 0 1 2
      + (-1) * hT2 0 1 2 + (-1) * hT1 0 2 1 + (-1) * hT2 1 0 2 + (-2/9) * hWc 0 1 2
      + (-2/9) * hWc 0 2 1 + (-a 0/36) * hS1 0 0 1 2 + (a 0/9) * hS4 0 0 1 2
      + (a 0/18) * hS3 0 0 2 1 + (a 0/18) * hS4 0 0 2 1 + (a 0/18) * hS2 0 1 0 2
      + (a 1/6) * hS1 0 1 1 2 + (-2*a 1/9) * hS2 0 1 1 2 + (-a 1/18) * hS3 0 1 1 2
      + (a 1/18) * hS4 0 1 1 2 + (-a 0/9) * hS1 0 1 2 0 + (a 0/18) * hS3 0 1 2 0
      + (a 1/18) * hS1 0 1 2 1 + (a 1/9) * hS3 0 1 2 1 + (2*a 2/9) * hS1 0 1 2 2
      + (-a 2/18) * hS3 0 1 2 2 + (-a 2/6) * hS4 0 1 2 2 + (-a 1/9) * hS3 0 2 1 1
      + (a 2/9) * hS1 0 2 1 2 + (a 2/9) * hS2 0 2 1 2 + (-a 2/6) * hS3 0 2 1 2
      + (a 2/9) * hS1 0 2 2 1 + (-a 2/18) * hS3 0 2 2 1 + (-a 1/9) * hS3 1 0 1 2
      + (a 1/18) * hS4 1 0 1 2 + (-a 2/9) * hS3 1 0 2 2 + (-a 2/6) * hS4 1 0 2 2
      + (a 2/9) * hS1 1 2 2 0
  · simp [nablaR, dRiem, Riem, dChU, ChU, ChL, eta, jdg, jddg, jdddg, sp, Fin.sum_univ_four]
    linear_combination (1) * hT2 0 0 2 + (-1) * hT1 0 2 0 + (-4/9) * hWc 0 0 2
      + (a 0/6) * hS1 0 0 0 2 + (-a 0/6) * hS3 0 0 0 2 + (5*a 1/18) * hS2 0 0 1 2
      + (-2*a 1/9) * hS3 0 0 1 2 + (-a 1/18) * hS4 0 0 1 2 + (a 0/9) * hS3 0 0 2 0
      + (-7*a 1/36) * hS1 0 0 2 1 + (a 1/18) * hS3 0 0 2 1 + (7*a 2/36) * hS1 0 0 2 2
      + (-a 2/6) * hS3 0 0 2 2 + (-5*a 2/18) * hS4 0 0 2 2 + (2*a 1/9) * hS1 0 1 0 2
      + (-5*a 1/18) * hS2 0 1 0 2 + (2*a 1/9) * hS1 0 1 2 0 + (a 1/18) * hS3 0 1 2 0
      + (a 2/6) * hS1 0 2 0 2 + (2*a 2/9) * hS1 0 2 2 0
  · simp [nablaR, dRiem, Riem, dChU, ChU, ChL, eta, jdg, jddg, jdddg, sp, Fin.sum_univ_four]
    linear_combination (-a 2/3) * hE 0 1 + (a 1/3) * hE 0 2 + (-a 0/3) * hE 1 2 + (-2) * hT1 0 1 2
      + (2) * hT2 0 1 2 + (-1) * hT2 1 0 2 + (-1) * hT1 1 2 0 + (-2/9) * hWc 0 1 2
      + (-2/9) * hWc 0 2 1 + (a 0/18) * hS1 0 0 1 2 + (-a 0/6) * hS2 0 0 1 2
      + (a 0/18) * hS3 0 0 1 2 + (a 0/9) * hS4 0 0 1 2 + (2*a 0/9) * hS4 0 0 2 1
      + (-a 0/18) * hS1 0 1 0 2 + (-a 0/18) * hS2 0 1 0 2 + (a 1/9) * hS1 0 1 1 2
      + (-5*a 1/18) * hS2 0 1 1 2 + (a 1/18) * hS3 0 1 1 2 + (a 1/9) * hS4 0 1 1 2
      + (a 1/18) * hS1 0 1 2 1 + (a 2/6) * hS1 0 1 2 2 + (-a 2/36) * hS2 0 1 2 2
      + (-a 2/9) * hS3 0 1 2 2 + (-a 2/18) * hS4 0 1 2 2 + (-a 0/9) * hS1 0 2 1 0
      + (-a 1/18) * hS1 0 2 1 1 + (-a 1/18) * hS3 0 2 1 1 + (a 2/18) * hS1 0 2 1 2
      + (a 2/9) * hS1 0 2 2 1 + (-a 2/9) * hS3 0 2 2 1 + (-a 1/9) * hS3 1 0 1 2
      + (a 1/9) * hS4 1 0 1 2 + (a 1/18) * hS3 1 0 2 1 + (-a 2/18) * hS3 1 0 2 2
      + (-a 2/9) * hS4 1 0 2 2 + (a 2/9) * hS1 1 2 2 0
  · simp [nablaR, dRiem, Riem, dChU, ChU, ChL, eta, jdg, jddg, jdddg, sp, Fin.sum_univ_four]
    linear_combination (-2) * hT1 0 2 2 + (-1) * hT2 2 0 2 + (-4/9) * hWc 0 2 2
      + (-a 0/12) * hS1 0 0 2 2 + (a 0/18) * hS3 0 0 2 2 + (5*a 0/18) * hS4 0 0 2 2
      + (-a 1/18) * hS1 0 1 2 2 + (a 1/18) * hS3 0 1 2 2 + (-a 1/18) * hS4 0 1 2 2
      + (-a 0/18) * hS1 0 2 0 2 + (a 1/18) * hS3 0 2 1 2 + (-a 0/9) * hS1 0 2 2 0
      + (-a 1/18) * hS1 0 2 2 1 + (a 1/18) * hS3 0 2 2 1 + (a 2/3) * hS1 0 2 2 2
      + (-a 2/6) * hS2 0 2 2 2 + (-a 2/9) * hS3 0 2 2 2 + (5*a 1/18) * hS4 1 0 2 2
      + (-a 1/18) * hS1 1 2 2 0 + (-a 2/6) * hS3 2 0 2 2
  · simp [nablaR, dRiem, Riem, dChU, ChU, ChL, eta, jdg, jddg, jdddg, sp, Fin.sum_univ_four]
    linear_combination (1) * hT2 0 0 1 + (2) * hT1 0 1 0 + (-4/9) * hWc 0 0 1
      + (a 0/6) * hS1 0 0 0 1 + (-a 0/6) * hS3 0 0 0 1 + (a 0/9) * hS3 0 0 1 0
      + (7*a 1/36) * hS1 0 0 1 1 + (-a 1/6) * hS3 0 0 1 1 + (-5*a 1/18) * hS4 0 0 1 1
      + (-5*a 2/18) * hS1 0 0 1 2 + (a 2/2) * hS2 0 0 1 2 + (a 2/18) * hS3 0 0 1 2
      + (-a 2/18) * hS4 0 0 1 2 + (-2*a 2/9) * hS3 0 0 2 1 + (-5*a 2/18) * hS4 0 0 2 1
      + (a 1/6) * hS1 0 1 0 1 + (-a 2/18) * hS1 0 1 0 2 + (5*a 2/18) * hS2 0 1 0 2
      + (2*a 1/9) * hS1 0 1 1 0 + (-2*a 2/9) * hS3 0 1 2 0 + (2*a 2/9) * hS1 0 2 1 0
  · simp [nablaR, dRiem, Riem, dChU, ChU, ChL, eta, jdg, jddg, jdddg, sp, Fin.sum_univ_four]
    linear_combination (1) * hT1 0 1 1 + (-1) * hT2 1 0 1 + (-4/9) * hWc 0 1 1
      + (-a 0/12) * hS1 0 0 1 1 + (a 0/18) * hS3 0 0 1 1 + (5*a 0/18) * hS4 0 0 1 1
      + (-a 0/18) * hS1 0 1 0 1 + (-a 0/9) * hS1 0 1 1 0 + (a 1/3) * hS1 0 1 1 1
      + (-a 1/6) * hS2 0 1 1 1 + (-a 1/9) * hS3 0 1 1 1 + (-a 2/3) * hS1 0 1 1 2
      + (5*a 2/9) * hS2 0 1 1 2 + (a 2/18) * hS3 0 1 1 2 + (-a 2/3) * hS4 0 1 1 2
      + (-2*a 2/9) * hS3 0 1 2 1 + (2*a 2/9) * hS1 0 2 1 1 + (a 2/18) * hS3 0 2 1 1
      + (-a 1/6) * hS3 1 0 1 1 + (2*a 2/9) * hS2 1 0 1 2 + (a 2/18) * hS3 1 0 1 2
      + (-2*a 2/9) * hS3 1 0 2 1
  · simp [nablaR, dRiem, Riem, dChU, ChU, ChL, eta, jdg, jddg, jdddg, sp, Fin.sum_univ_four]
    linear_combination (-a 2/3) * hE 0 1 + (a 1/3) * hE 0 2 + (-a 0/3) * hE 1 2 + (1) * hT1 0 1 2
      + (-1) * hT2 0 1 2 + (-1) * hT2 1 0 2 + (-1) * hT1 1 2 0 + (-2/9) * hWc 0 1 2
      + (-2/9) * hWc 0 2 1 + (a 0/18) * hS1 0 0 1 2 + (-a 0/6) * hS2 0 0 1 2
      + (a 0/18) * hS3 0 0 1 2 + (a 0/9) * hS4 0 0 1 2 + (2*a 0/9) * hS4 0 0 2 1
      + (-a 0/18) * hS1 0 1 0 2 + (-a 0/18) * hS2 0 1 0 2 + (a 1/9) * hS1 0 1 1 2
      + (-5*a 1/18) * hS2 0 1 1 2 + (a 1/18) * hS3 0 1 1 2 + (a 1/9) * hS4 0 1 1 2
      + (a 1/18) * hS1 0 1 2 1 + (a 2/6) * hS1 0 1 2 2 + (-a 2/36) * hS2 0 1 2 2
      + (-a 2/9) * hS3 0 1 2 2 + (-a 2/18) * hS4 0 1 2 2 + (-a 0/9) * hS1 0 2 1 0
      + (-a 1/18) * hS1 0 2 1 1 + (-a 1/18) * hS3 0 2 1 1 + (a 2/18) * hS1 0 2 1 2
      + (a 2/9) * hS1 0 2 2 1 + (-a 2/9) * hS3 0 2 2 1 + (-a 1/9) * hS3 1 0 1 2
      + (a 1/9) * hS4 1 0 1 2 + (a 1/18) * hS3 1 0 2 1 + (-a 2/18) * hS3 1 0 2 2
      + (-a 2/9) * hS4 1 0 2 2 + (a 2/9) * hS1 1 2 2 0
  · simp [nablaR, dRiem, Riem, dChU, ChU, ChL, eta, jdg, jddg, jdddg, sp, Fin.sum_univ_four]
    linear_combination (1) * hT1 0 1 1 + (2) * hT2 1 0 1 + (-4/9) * hWc 0 1 1
      + (-a 0/12) * hS1 0 0 1 1 + (a 0/18) * hS3 0 0 1 1 + (5*a 0/18) * hS4 0 0 1 1
      + (-a 0/18) * hS1 0 1 0 1 + (-a 0/9) * hS1 0 1 1 0 + (a 1/3) * hS1 0 1 1 1
      + (-a 1/6) * hS2 0 1 1 1 + (-a 1/9) * hS3 0 1 1 1 + (-a 2/3) * hS1 0 1 1 2
      + (5*a 2/9) * hS2 0 1 1 2 + (a 2/18) * hS3 0 1 1 2 + (-a 2/3) * hS4 0 1 1 2
      + (-2*a 2/9) * hS3 0 1 2 1 + (2*a 2/9) * hS1 0 2 1 1 + (a 2/18) * hS3 0 2 1 1
      + (-a 1/6) * hS3 1 0 1 1 + (2*a 2/9) * hS2 1 0 1 2 + (a 2/18) * hS3 1 0 1 2
      + (-2*a 2/9) * hS3 1 0 2 1
  · simp [nablaR, dRiem, Riem, dChU, ChU, ChL, eta, jdg, jddg, jdddg, sp, Fin.sum_univ_four]
    linear_combination (-2/3) * hWa 1 1 1 + (-a 0/3) * hS1 0 1 1 1 + (a 0/2) * hS2 0 1 1 1
      + (a 0/6) * hS3 1 0 1 1 + (a 1/6) * hS1 1 1 1 1 + (-a 2/2) * hS1 1 1 1 2
      + (2*a 2/3) * hS2 1 1 1 2 + (a 2/6) * hS3 1 1 1 2 + (-2*a 2/3) * hS3 1 1 2 1
  · simp [nablaR, dRiem, Riem, dChU, ChU, ChL, eta, jdg, jddg, jdddg, sp, Fin.sum_univ_four]
    linear_combination (-2) * hT2 1 1 2 + (-1) * hT1 1 2 1 + (-4/9) * hWc 1 1 2
      + (-a 0/18) * hS1 0 1 1 2 + (a 0/18) * hS2 0 1 1 2 + (-a 0/18) * hS3 0 1 1 2
      + (5*a 0/18) * hS4 0 1 1 2 + (-a 0/9) * hS1 0 1 2 1 + (-a 0/18) * hS1 0 2 1 1
      + (a 0/18) * hS3 1 0 1 2 + (-a 0/18) * hS4 1 0 1 2 + (a 0/18) * hS3 1 0 2 1
      + (a 1/6) * hS1 1 1 1 2 + (-a 1/6) * hS3 1 1 1 2 + (a 1/9) * hS3 1 1 2 1
      + (7*a 2/36) * hS1 1 1 2 2 + (-a 2/6) * hS3 1 1 2 2 + (-5*a 2/18) * hS4 1 1 2 2
      + (a 2/6) * hS1 1 2 1 2 + (2*a 2/9) * hS1 1 2 2 1
  · simp [nablaR, dRiem, Riem, dChU, ChU, ChL, eta, jdg, jddg, jdddg, sp, Fin.sum_univ_four]
    linear_combination (a 2/3) * hE 0 1 + (-a 1/3) * hE 0 2 + (a 0/3) * hE 1 2 + (2) * hT1 0 1 2
      + (-1) * hT2 0 1 2 + (-1) * hT1 0 2 1 + (2) * hT2 1 0 2 + (-2/9) * hWc 0 1 2
      + (-2/9) * hWc 0 2 1 + (-a 0/36) * hS1 0 0 1 2 + (a 0/9) * hS4 0 0 1 2
      + (a 0/18) * hS3 0 0 2 1 + (a 0/18) * hS4 0 0 2 1 + (a 0/18) * hS2 0 1 0 2
      + (a 1/6) * hS1 0 1 1 2 + (-2*a 1/9) * hS2 0 1 1 2 + (-a 1/18) * hS3 0 1 1 2
      + (a 1/18) * hS4 0 1 1 2 + (-a 0/9) * hS1 0 1 2 0 + (a 0/18) * hS3 0 1 2 0
      + (a 1/18) * hS1 0 1 2 1 + (a 1/9) * hS3 0 1 2 1 + (2*a 2/9) * hS1 0 1 2 2
      + (-a 2/18) * hS3 0 1 2 2 + (-a 2/6) * hS4 0 1 2 2 + (-a 1/9) * hS3 0 2 1 1
      + (a 2/9) * hS1 0 2 1 2 + (a 2/9) * hS2 0 2 1 2 + (-a 2/6) * hS3 0 2 1 2
      + (a 2/9) * hS1 0 2 2 1 + (-a 2/18) * hS3 0 2 2 1 + (-a 1/9) * hS3 1 0 1 2
      + (a 1/18) * hS4 1 0 1 2 + (-a 2/9) * hS3 1 0 2 2 + (-a 2/6) * hS4 1 0 2 2
      + (a 2/9) * hS1 1 2 2 0
  · simp [nablaR, dRiem, Riem, dChU, ChU, ChL, eta, jdg, jddg, jdddg, sp, Fin.sum_univ_four]
    linear_combination (1) * hT2 1 1 2 + (-1) * hT1 1 2 1 + (-4/9) * hWc 1 1 2
      + (-a 0/18) * hS1 0 1 1 2 + (a 0/18) * hS2 0 1 1 2 + (-a 0/18) * hS3 0 1 1 2
      + (5*a 0/18) * hS4 0 1 1 2 + (-a 0/9) * hS1 0 1 2 1 + (-a 0/18) * hS1 0 2 1 1
      + (a 0/18) * hS3 1 0 1 2 + (-a 0/18) * hS4 1 0 1 2 + (a 0/18) * hS3 1 0 2 1
      + (a 1/6) * hS1 1 1 1 2 + (-a 1/6) * hS3 1 1 1 2 + (a 1/9) * hS3 1 1 2 1
      + (7*a 2/36) * hS1 1 1 2 2 + (-a 2/6) * hS3 1 1 2 2 + (-5*a 2/18) * hS4 1 1 2 2
      + (a 2/6) * hS1 1 2 1 2 + (2*a 2/9) * hS1 1 2 2 1
  · simp [nablaR, dRiem, Riem, dChU, ChU, ChL, eta, jdg, jddg, jdddg, sp, Fin.sum_univ_four]
    linear_combination (-2) * hT1 1 2 2 + (-1) * hT2 2 1 2 + (-4/9) * hWc 1 2 2
      + (-a 0/9) * hS1 0 1 2 2 + (a 0/36) * hS2 0 1 2 2 + (5*a 0/18) * hS4 0 1 2 2
      + (-a 0/18) * hS1 0 2 1 2 + (-a 0/18) * hS1 0 2 2 1 + (a 0/18) * hS3 1 0 2 2
      + (-a 1/12) * hS1 1 1 2 2 + (a 1/18) * hS3 1 1 2 2 + (5*a 1/18) * hS4 1 1 2 2
      + (-a 1/18) * hS1 1 2 1 2 + (-a 0/18) * hS1 1 2 2 0 + (-a 1/9) * hS1 1 2 2 1
      + (a 2/3) * hS1 1 2 2 2 + (-a 2/6) * hS2 1 2 2 2 + (-a 2/9) * hS3 1 2 2 2
      + (-a 2/6) * hS3 2 1 2 2
  · simp [nablaR, dRiem, Riem, dChU, ChU, ChL, eta, jdg, jddg, jdddg, sp, Fin.sum_univ_four]
    linear_combination (1) * hT2 0 0 2 + (2) * hT1 0 2 0 + (-4/9) * hWc 0 0 2
      + (a 0/6) * hS1 0 0 0 2 + (-a 0/6) * hS3 0 0 0 2 + (5*a 1/18) * hS2 0 0 1 2
      + (-2*a 1/9) * hS3 0 0 1 2 + (-a 1/18) * hS4 0 0 1 2 + (a 0/9) * hS3 0 0 2 0
      + (-7*a 1/36) * hS1 0 0 2 1 + (a 1/18) * hS3 0 0 2 1 + (7*a 2/36) * hS1 0 0 2 2
      + (-a 2/6) * hS3 0 0 2 2 + (-5*a 2/18) * hS4 0 0 2 2 + (2*a 1/9) * hS1 0 1 0 2
      + (-5*a 1/18) * hS2 0 1 0 2 + (2*a 1/9) * hS1 0 1 2 0 + (a 1/18) * hS3 0 1 2 0
      + (a 2/6) * hS1 0 2 0 2 + (2*a 2/9) * hS1 0 2 2 0
  · simp [nablaR, dRiem, Riem, dChU, ChU, ChL, eta, jdg, jddg, jdddg, sp, Fin.sum_univ_four]
    linear_combination (a 2/3) * hE 0 1 + (-a 1/3) * hE 0 2 + (a 0/3) * hE 1 2 + (-1) * hT1 0 1 2
      + (2) * hT2 0 1 2 + (2) * hT1 0 2 1 + (-1) * hT2 1 0 2 + (-2/9) * hWc 0 1 2
      + (-2/9) * hWc 0 2 1 + (-a 0/36) * hS1 0 0 1 2 + (a 0/9) * hS4 0 0 1 2
      + (a 0/18) * hS3 0 0 2 1 + (a 0/18) * hS4 0 0 2 1 + (a 0/18) * hS2 0 1 0 2
      + (a 1/6) * hS1 0 1 1 2 + (-2*a 1/9) * hS2 0 1 1 2 + (-a 1/18) * hS3 0 1 1 2
      + (a 1/18) * hS4 0 1 1 2 + (-a 0/9) * hS1 0 1 2 0 + (a 0/18) * hS3 0 1 2 0
      + (a 1/18) * hS1 0 1 2 1 + (a 1/9) * hS3 0 1 2 1 + (2*a 2/9) * hS1 0 1 2 2
      + (-a 2/18) * hS3 0 1 2 2 + (-a 2/6) * hS4 0 1 2 2 + (-a 1/9) * hS3 0 2 1 1
      + (a 2/9) * hS1 0 2 1 2 + (a 2/9) * hS2 0 2 1 2 + (-a 2/6) * hS3 0 2 1 2
      + (a 2/9) * hS1 0 2 2 1 + (-a 2/18) * hS3 0 2 2 1 + (-a 1/9) * hS3 1 0 1 2
      + (a 1/18) * hS4 1 0 1 2 + (-a 2/9) * hS3 1 0 2 2 + (-a 2/6) * hS4 1 0 2 2
      + (a 2/9) * hS1 1 2 2 0
  · simp [nablaR, dRiem, Riem, dChU, ChU, ChL, eta, jdg, jddg, jdddg, sp, Fin.sum_univ_four]
    linear_combination (1) * hT1 0 2 2 + (-1) * hT2 2 0 2 + (-4/9) * hWc 0 2 2
      + (-a 0/12) * hS1 0 0 2 2 + (a 0/18) * hS3 0 0 2 2 + (5*a 0/18) * hS4 0 0 2 2
      + (-a 1/18) * hS1 0 1 2 2 + (a 1/18) * hS3 0 1 2 2 + (-a 1/18) * hS4 0 1 2 2
      + (-a 0/18) * hS1 0 2 0 2 + (a 1/18) * hS3 0 2 1 2 + (-a 0/9) * hS1 0 2 2 0
      + (-a 1/18) * hS1 0 2 2 1 + (a 1/18) * hS3 0 2 2 1 + (a 2/3) * hS1 0 2 2 2
      + (-a 2/6) * hS2 0 2 2 2 + (-a 2/9) * hS3 0 2 2 2 + (5*a 1/18) * hS4 1 0 2 2
      + (-a 1/18) * hS1 1 2 2 0 + (-a 2/6) * hS3 2 0 2 2
  · simp [nablaR, dRiem, Riem, dChU, ChU, ChL, eta, jdg, jddg, jdddg, sp, Fin.sum_univ_four]
    linear_combination (-a 2/3) * hE 0 1 + (a 1/3) * hE 0 2 + (-a 0/3) * hE 1 2 + (1) * hT1 0 1 2
      + (-1) * hT2 0 1 2 + (2) * hT2 1 0 2 + (2) * hT1 1 2 0 + (-2/9) * hWc 0 1 2
      + (-2/9) * hWc 0 2 1 + (a 0/18) * hS1 0 0 1 2 + (-a 0/6) * hS2 0 0 1 2
      + (a 0/18) * hS3 0 0 1 2 + (a 0/9) * hS4 0 0 1 2 + (2*a 0/9) * hS4 0 0 2 1
      + (-a 0/18) * hS1 0 1 0 2 + (-a 0/18) * hS2 0 1 0 2 + (a 1/9) * hS1 0 1 1 2
      + (-5*a 1/18) * hS2 0 1 1 2 + (a 1/18) * hS3 0 1 1 2 + (a 1/9) * hS4 0 1 1 2
      + (a 1/18) * hS1 0 1 2 1 + (a 2/6) * hS1 0 1 2 2 + (-a 2/36) * hS2 0 1 2 2
      + (-a 2/9) * hS3 0 1 2 2 + (-a 2/18) * hS4 0 1 2 2 + (-a 0/9) * hS1 0 2 1 0
      + (-a 1/18) * hS1 0 2 1 1 + (-a 1/18) * hS3 0 2 1 1 + (a 2/18) * hS1 0 2 1 2
      + (a 2/9) * hS1 0 2 2 1 + (-a 2/9) * hS3 0 2 2 1 + (-a 1/9) * hS3 1 0 1 2
      + (a 1/9) * hS4 1 0 1 2 + (a 1/18) * hS3 1 0 2 1 + (-a 2/18) * hS3 1 0 2 2
      + (-a 2/9) * hS4 1 0 2 2 + (a 2/9) * hS1 1 2 2 0
  · simp [nablaR, dRiem, Riem, dChU, ChU, ChL, eta, jdg, jddg, jdddg, sp, Fin.sum_univ_four]
    linear_combination (1) * hT2 1 1 2 + (2) * hT1 1 2 1 + (-4/9) * hWc 1 1 2
      + (-a 0/18) * hS1 0 1 1 2 + (a 0/18) * hS2 0 1 1 2 + (-a 0/18) * hS3 0 1 1 2
      + (5*a 0/18) * hS4 0 1 1 2 + (-a 0/9) * hS1 0 1 2 1 + (-a 0/18) * hS1 0 2 1 1
      + (a 0/18) * hS3 1 0 1 2 + (-a 0/18) * hS4 1 0 1 2 + (a 0/18) * hS3 1 0 2 1
      + (a 1/6) * hS1 1 1 1 2 + (-a 1/6) * hS3 1 1 1 2 + (a 1/9) * hS3 1 1 2 1
      + (7*a 2/36) * hS1 1 1 2 2 + (-a 2/6) * hS3 1 1 2 2 + (-5*a 2/18) * hS4 1 1 2 2
      + (a 2/6) * hS1 1 2 1 2 + (2*a 2/9) * hS1 1 2 2 1
  · simp [nablaR, dRiem, Riem, dChU, ChU, ChL, eta, jdg, jddg, jdddg, sp, Fin.sum_univ_four]
    linear_combination (1) * hT1 1 2 2 + (-1) * hT2 2 1 2 + (-4/9) * hWc 1 2 2
      + (-a 0/9) * hS1 0 1 2 2 + (a 0/36) * hS2 0 1 2 2 + (5*a 0/18) * hS4 0 1 2 2
      + (-a 0/18) * hS1 0 2 1 2 + (-a 0/18) * hS1 0 2 2 1 + (a 0/18) * hS3 1 0 2 2
      + (-a 1/12) * hS1 1 1 2 2 + (a 1/18) * hS3 1 1 2 2 + (5*a 1/18) * hS4 1 1 2 2
      + (-a 1/18) * hS1 1 2 1 2 + (-a 0/18) * hS1 1 2 2 0 + (-a 1/9) * hS1 1 2 2 1
      + (a 2/3) * hS1 1 2 2 2 + (-a 2/6) * hS2 1 2 2 2 + (-a 2/9) * hS3 1 2 2 2
      + (-a 2/6) * hS3 2 1 2 2
  · simp [nablaR, dRiem, Riem, dChU, ChU, ChL, eta, jdg, jddg, jdddg, sp, Fin.sum_univ_four]
    linear_combination (1) * hT1 0 2 2 + (2) * hT2 2 0 2 + (-4/9) * hWc 0 2 2
      + (-a 0/12) * hS1 0 0 2 2 + (a 0/18) * hS3 0 0 2 2 + (5*a 0/18) * hS4 0 0 2 2
      + (-a 1/18) * hS1 0 1 2 2 + (a 1/18) * hS3 0 1 2 2 + (-a 1/18) * hS4 0 1 2 2
      + (-a 0/18) * hS1 0 2 0 2 + (a 1/18) * hS3 0 2 1 2 + (-a 0/9) * hS1 0 2 2 0
      + (-a 1/18) * hS1 0 2 2 1 + (a 1/18) * hS3 0 2 2 1 + (a 2/3) * hS1 0 2 2 2
      + (-a 2/6) * hS2 0 2 2 2 + (-a 2/9) * hS3 0 2 2 2 + (5*a 1/18) * hS4 1 0 2 2
      + (-a 1/18) * hS1 1 2 2 0 + (-a 2/6) * hS3 2 0 2 2
  · simp [nablaR, dRiem, Riem, dChU, ChU, ChL, eta, jdg, jddg, jdddg, sp, Fin.sum_univ_four]
    linear_combination (1) * hT1 1 2 2 + (2) * hT2 2 1 2 + (-4/9) * hWc 1 2 2
      + (-a 0/9) * hS1 0 1 2 2 + (a 0/36) * hS2 0 1 2 2 + (5*a 0/18) * hS4 0 1 2 2
      + (-a 0/18) * hS1 0 2 1 2 + (-a 0/18) * hS1 0 2 2 1 + (a 0/18) * hS3 1 0 2 2
      + (-a 1/12) * hS1 1 1 2 2 + (a 1/18) * hS3 1 1 2 2 + (5*a 1/18) * hS4 1 1 2 2
      + (-a 1/18) * hS1 1 2 1 2 + (-a 0/18) * hS1 1 2 2 0 + (-a 1/9) * hS1 1 2 2 1
      + (a 2/3) * hS1 1 2 2 2 + (-a 2/6) * hS2 1 2 2 2 + (-a 2/9) * hS3 1 2 2 2
      + (-a 2/6) * hS3 2 1 2 2
  · simp [nablaR, dRiem, Riem, dChU, ChU, ChL, eta, jdg, jddg, jdddg, sp, Fin.sum_univ_four]
    linear_combination (-2/3) * hWa 2 2 2 + (-a 0/3) * hS1 0 2 2 2 + (a 0/2) * hS2 0 2 2 2
      + (-a 1/3) * hS1 1 2 2 2 + (a 1/2) * hS2 1 2 2 2 + (a 0/6) * hS3 2 0 2 2
      + (a 1/6) * hS3 2 1 2 2 + (a 2/6) * hS1 2 2 2 2

end ChargedBH.FermiCubic
