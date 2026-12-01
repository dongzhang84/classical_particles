module

public import Mathlib

/-!
# 标度对称 `eq:scaling-sym` 与近区分量 `eq:scaled-comp`（坐标 jet 层面）

Mathlib 已有黎曼流形上的 Levi-Civita 联络，但缺少可直接用于洛伦兹时空 Einstein–Maxwell
方程的整套形式化，所以这里不在流形上陈述“解映为解”。我们把一点处的度规、逆度规及其一、二阶偏导数，势的场强及其一阶偏导数当作数组
（jet），把 Christoffel 符号、Ricci 张量、标量曲率、Einstein 张量、能动张量和 Maxwell 散度
写成这些数组的有理式，然后证明在 `(g, A) → (c²g, cA)` 下：联络与 Ricci 张量不变，
标量曲率乘 `c⁻²`，Einstein 张量与 `4πT` 不变，Maxwell 散度 `∇_b F^{ab}` 乘 `c⁻³`。
所以场方程 `G_{ab} - 8πT_{ab} = 0`、`∇_b F^{ab} = 0` 在每一点上被保持。

从 jet 回到场只需 `∂(c²g) = c² ∂g`、`∂(cF) = c ∂F`，这里不形式化。逆度规作为输入给出，
`inv_scale` 证明缩放后的逆度规确是缩放后度规的逆。约定：`4πT_{ab} = F_{ac}F_b{}^c - ¼ g_{ab}F²`，
`R_{bd} = ∂_a Γ^a_{bd} - ∂_d Γ^a_{ab} + Γ^a_{ae}Γ^e_{bd} - Γ^a_{de}Γ^e_{ab}`。
-/

@[expose] public noncomputable section
open Finset

namespace ChargedBH.Scaling

variable {n : ℕ}

/-- 一点处的度规 jet：`g i j`，逆度规 `gi i j`，`dg e i j = ∂_e g_{ij}`，`ddg e f i j = ∂_e∂_f g_{ij}`。 -/
structure MJet (n : ℕ) where
  g : Fin n → Fin n → ℝ
  gi : Fin n → Fin n → ℝ
  dg : Fin n → Fin n → Fin n → ℝ
  ddg : Fin n → Fin n → Fin n → Fin n → ℝ

/-- 一点处的场强 jet：`F a b = F_{ab}`，`dF e a b = ∂_e F_{ab}`。 -/
structure FJet (n : ℕ) where
  F : Fin n → Fin n → ℝ
  dF : Fin n → Fin n → Fin n → ℝ

/-- `g → c²g`（逆度规相应乘 `c⁻²`）。 -/
def MJet.scale (c : ℝ) (J : MJet n) : MJet n where
  g i j := c ^ 2 * J.g i j
  gi i j := (c ^ 2)⁻¹ * J.gi i j
  dg e i j := c ^ 2 * J.dg e i j
  ddg e f i j := c ^ 2 * J.ddg e f i j

/-- `A → cA`，从而 `F → cF`。 -/
def FJet.scale (c : ℝ) (K : FJet n) : FJet n where
  F a b := c * K.F a b
  dF e a b := c * K.dF e a b

/-- 逆度规的导数 `∂_e g^{ab} = -g^{ap} ∂_e g_{pq} g^{qb}`。 -/
def dgi (J : MJet n) (e a b : Fin n) : ℝ :=
  -∑ p, ∑ q, J.gi a p * J.dg e p q * J.gi q b

/-- `X_{dbc} = ∂_b g_{dc} + ∂_c g_{db} - ∂_d g_{bc}`。 -/
def X (J : MJet n) (d b c : Fin n) : ℝ := J.dg b d c + J.dg c d b - J.dg d b c

/-- `∂_e X_{dbc}`。 -/
def dX (J : MJet n) (e d b c : Fin n) : ℝ := J.ddg e b d c + J.ddg e c d b - J.ddg e d b c

/-- Christoffel 符号 `Γ^a_{bc} = ½ g^{ad} X_{dbc}`。 -/
def chr (J : MJet n) (a b c : Fin n) : ℝ := (1 / 2) * ∑ d, J.gi a d * X J d b c

/-- `∂_e Γ^a_{bc}`。 -/
def dchr (J : MJet n) (e a b c : Fin n) : ℝ :=
  (1 / 2) * ∑ d, (dgi J e a d * X J d b c + J.gi a d * dX J e d b c)

/-- 由联络及其导数给出的 Ricci 张量。 -/
def ricOf (Γ : Fin n → Fin n → Fin n → ℝ) (dΓ : Fin n → Fin n → Fin n → Fin n → ℝ)
    (b d : Fin n) : ℝ :=
  ∑ a, dΓ a a b d - ∑ a, dΓ d a a b + ∑ a, ∑ e, Γ a a e * Γ e b d - ∑ a, ∑ e, Γ a d e * Γ e a b

def ric (J : MJet n) : Fin n → Fin n → ℝ := ricOf (chr J) (dchr J)

/-- 标量曲率。 -/
def scal (J : MJet n) : ℝ := ∑ b, ∑ d, J.gi b d * ric J b d

/-- Einstein 张量。 -/
def ein (J : MJet n) (b d : Fin n) : ℝ := ric J b d - (1 / 2) * J.g b d * scal J

/-- `F^{ab}`。 -/
def Fup (J : MJet n) (K : FJet n) (a b : Fin n) : ℝ := ∑ c, ∑ d, J.gi a c * J.gi b d * K.F c d

/-- `∂_e F^{ab}`。 -/
def dFup (J : MJet n) (K : FJet n) (e a b : Fin n) : ℝ :=
  ∑ c, ∑ d, ((dgi J e a c * J.gi b d + J.gi a c * dgi J e b d) * K.F c d
    + J.gi a c * J.gi b d * K.dF e c d)

/-- `F_{ab}F^{ab}`。 -/
def F2 (J : MJet n) (K : FJet n) : ℝ := ∑ a, ∑ b, K.F a b * Fup J K a b

/-- `4π T_{ab} = F_{ac} F_{bd} g^{cd} - ¼ g_{ab} F²`。 -/
def T4pi (J : MJet n) (K : FJet n) (a b : Fin n) : ℝ :=
  ∑ c, ∑ d, K.F a c * K.F b d * J.gi c d - (1 / 4) * J.g a b * F2 J K

/-- 由联络、`F^{ab}`、`∂F^{ab}` 给出的 `∇_b F^{ab}`。 -/
def maxOf (Γ : Fin n → Fin n → Fin n → ℝ) (Fu : Fin n → Fin n → ℝ)
    (dFu : Fin n → Fin n → Fin n → ℝ) (a : Fin n) : ℝ :=
  ∑ b, dFu b a b + ∑ b, ∑ c, Γ a b c * Fu c b + ∑ b, ∑ c, Γ b b c * Fu a c

def maxw (J : MJet n) (K : FJet n) (a : Fin n) : ℝ := maxOf (chr J) (Fup J K) (dFup J K) a

/-- Einstein 方程的左边 `G_{ab} - 8πT_{ab}`。 -/
def einEq (J : MJet n) (K : FJet n) (a b : Fin n) : ℝ := ein J a b - 2 * T4pi J K a b

/-! ## 缩放 -/

section
variable (c : ℝ) (hc : c ≠ 0) (J : MJet n) (K : FJet n)
include hc

/-- 缩放后的逆度规确是缩放后度规的逆（若原来如此）。 -/
theorem inv_scale (h : ∀ a b, ∑ d, J.gi a d * J.g d b = if a = b then 1 else 0) (a b : Fin n) :
    ∑ d, (J.scale c).gi a d * (J.scale c).g d b = if a = b then 1 else 0 := by
  rw [← h a b]
  refine Finset.sum_congr rfl fun d _ => ?_
  simp only [MJet.scale]
  field_simp

theorem dgi_scale (e a b : Fin n) : dgi (J.scale c) e a b = (c ^ 2)⁻¹ * dgi J e a b := by
  simp only [dgi, MJet.scale, Finset.mul_sum, mul_neg]
  congr 1
  refine Finset.sum_congr rfl fun p _ => Finset.sum_congr rfl fun q _ => ?_
  field_simp

omit hc in
theorem X_scale (d b c' : Fin n) : X (J.scale c) d b c' = c ^ 2 * X J d b c' := by
  simp only [X, MJet.scale]; ring

omit hc in
theorem dX_scale (e d b c' : Fin n) : dX (J.scale c) e d b c' = c ^ 2 * dX J e d b c' := by
  simp only [dX, MJet.scale]; ring

/-- 联络不变。 -/
theorem chr_scale : chr (J.scale c) = chr J := by
  funext a b c'
  simp only [chr]
  congr 1
  refine Finset.sum_congr rfl fun d _ => ?_
  rw [X_scale c]
  simp only [MJet.scale]
  field_simp

theorem dchr_scale : dchr (J.scale c) = dchr J := by
  funext e a b c'
  simp only [dchr]
  congr 1
  refine Finset.sum_congr rfl fun d _ => ?_
  rw [dgi_scale c hc, X_scale c, dX_scale c]
  simp only [MJet.scale]
  field_simp

/-- Ricci 张量不变。 -/
theorem ric_scale : ric (J.scale c) = ric J := by
  simp only [ric, chr_scale c hc, dchr_scale c hc]

/-- 标量曲率乘 `c⁻²`。 -/
theorem scal_scale : scal (J.scale c) = (c ^ 2)⁻¹ * scal J := by
  simp only [scal, ric_scale c hc, Finset.mul_sum]
  refine Finset.sum_congr rfl fun b _ => Finset.sum_congr rfl fun d _ => ?_
  simp only [MJet.scale]; ring

/-- Einstein 张量不变。 -/
theorem ein_scale : ein (J.scale c) = ein J := by
  funext b d
  simp only [ein, ric_scale c hc, scal_scale c hc]
  simp only [MJet.scale]
  field_simp

theorem Fup_scale (a b : Fin n) :
    Fup (J.scale c) (K.scale c) a b = (c ^ 3)⁻¹ * Fup J K a b := by
  simp only [Fup, Finset.mul_sum]
  refine Finset.sum_congr rfl fun c' _ => Finset.sum_congr rfl fun d _ => ?_
  simp only [MJet.scale, FJet.scale]
  field_simp

theorem dFup_scale (e a b : Fin n) :
    dFup (J.scale c) (K.scale c) e a b = (c ^ 3)⁻¹ * dFup J K e a b := by
  simp only [dFup, Finset.mul_sum]
  refine Finset.sum_congr rfl fun c' _ => Finset.sum_congr rfl fun d _ => ?_
  rw [dgi_scale c hc, dgi_scale c hc]
  simp only [MJet.scale, FJet.scale]
  field_simp

theorem F2_scale : F2 (J.scale c) (K.scale c) = (c ^ 2)⁻¹ * F2 J K := by
  simp only [F2, Fup_scale c hc, Finset.mul_sum]
  refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ => ?_
  simp only [FJet.scale]
  field_simp

/-- `4πT_{ab}` 不变。 -/
theorem T4pi_scale : T4pi (J.scale c) (K.scale c) = T4pi J K := by
  funext a b
  simp only [T4pi, F2_scale c hc]
  congr 1
  · refine Finset.sum_congr rfl fun c' _ => Finset.sum_congr rfl fun d _ => ?_
    simp only [MJet.scale, FJet.scale]
    field_simp
  · simp only [MJet.scale]
    field_simp

/-- Maxwell 散度乘 `c⁻³`。 -/
theorem maxw_scale (a : Fin n) :
    maxw (J.scale c) (K.scale c) a = (c ^ 3)⁻¹ * maxw J K a := by
  simp only [maxw, maxOf, chr_scale c hc, Fup_scale c hc, dFup_scale c hc, mul_add,
    Finset.mul_sum]
  congr 1
  · congr 1
    refine Finset.sum_congr rfl fun b _ => Finset.sum_congr rfl fun c' _ => ?_
    ring
  · refine Finset.sum_congr rfl fun b _ => Finset.sum_congr rfl fun c' _ => ?_
    ring

/-- 场方程左边：Einstein 部分不变。 -/
theorem einEq_scale : einEq (J.scale c) (K.scale c) = einEq J K := by
  funext a b
  simp only [einEq, ein_scale c hc, T4pi_scale c hc]

/-- 标度对称：在每一点上，`(g, A)` 满足 Einstein–Maxwell 方程，则 `(c²g, cA)` 也满足。 -/
theorem solution_scale (hE : ∀ a b, einEq J K a b = 0) (hM : ∀ a, maxw J K a = 0) :
    (∀ a b, einEq (J.scale c) (K.scale c) a b = 0) ∧ (∀ a, maxw (J.scale c) (K.scale c) a = 0) :=
  ⟨fun a b => by rw [einEq_scale c hc]; exact hE a b,
   fun a => by rw [maxw_scale c hc, hM a, mul_zero]⟩

end

/-! ## `eq:scaled-comp`：近区分量 -/

/-- 近区坐标 `x = x₀ + λ x̄`（Jacobian `∂x^μ/∂x̄^ν = λ δ^μ_ν`）下，`ḡ = λ⁻² g` 的分量
`ḡ_{μ̄ν̄} = λ⁻² Σ g_{μν} (∂x^μ/∂x̄^μ̄)(∂x^ν/∂x̄^ν̄)` 等于 `g_{μν}`；`Ā = λ⁻¹ A` 同理。 -/
theorem scaled_comp (l : ℝ) (hl : l ≠ 0) (g : Fin n → Fin n → ℝ) (A : Fin n → ℝ) (m k : Fin n) :
    l⁻¹ ^ 2 * (∑ μ, ∑ ν, g μ ν * (if μ = m then l else 0) * (if ν = k then l else 0)) = g m k ∧
    l⁻¹ * (∑ μ, A μ * (if μ = m then l else 0)) = A m := by
  constructor
  · simp only [mul_ite, mul_zero, Finset.sum_ite_eq', Finset.mem_univ, ite_true]
    rw [Finset.sum_eq_single m (fun b _ hb => by simp [hb]) (by simp)]
    simp only [ite_true]
    field_simp
  · simp only [mul_ite, mul_zero, Finset.sum_ite_eq', Finset.mem_univ, ite_true]
    field_simp


/-! ## `eq:double-exp` → `eq:double-near`：远近区阶次对应中的代入 -/

/-- 单项：`α = λ r̄`、`β = 1/r̄` 时 `αⁱ βʲ = λʲ r^{i-j}` 化为 `λⁱ r̄^{i-j}`（`r = λ r̄`）。 -/
theorem double_near_term (l rb : ℝ) (hl : l ≠ 0) (i j : ℕ) :
    l ^ j * (l * rb) ^ ((i : ℤ) - j) = l ^ i * rb ^ ((i : ℤ) - j) := by
  rw [mul_zpow, ← mul_assoc, ← zpow_natCast l j, ← zpow_add₀ hl, ← zpow_natCast l i]
  ring_nf

/-- 有限截断的双重和：`Σ λʲ r^{i-j} g^{[ij]}`（`r = λ r̄`）等于 `Σ λⁱ r̄^{i-j} g^{[ij]}`。
展开本身（假设 (iii) 的联合光滑性给出的、逐有限阶成立的渐近展开）不在此形式化。
这是整数次幂的恒等式：它对 `rb = 0` 也成立（Lean 中 `0` 的整数次幂有约定值），论文的代入
`β = 1/r̄` 只在 `r̄ > 0` 上使用，场系数的取值点对应也不在此形式化。 -/
theorem double_near (l rb : ℝ) (hl : l ≠ 0) (N : ℕ) (G : ℕ → ℕ → ℝ) :
    ∑ i ∈ Finset.range N, ∑ j ∈ Finset.range N, l ^ j * (l * rb) ^ ((i : ℤ) - j) * G i j
      = ∑ i ∈ Finset.range N, ∑ j ∈ Finset.range N, l ^ i * rb ^ ((i : ℤ) - j) * G i j := by
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  rw [double_near_term l rb hl i j]

end ChargedBH.Scaling
