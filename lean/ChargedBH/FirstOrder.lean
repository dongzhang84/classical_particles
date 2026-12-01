module

public import Mathlib

/-!
# 第 3、4 节的几步手写代数

* `testbody`：检验体 Lorentz 力方程在 Fermi 坐标中的线性化 `eq:testbody`。
* `cconst`：近区一阶场的常数度规 `eq:cconst`。
* `limits_*`：表 1 各极限（`tab:limits`）。
* `qident_coeff`：微分同胚恒等式 `eq:Qident` 中读出 `μ₁μ₂` 系数的一步。
* `sr0_harm`：远区奇异场的 `r⁰` 项 `eq:Sr0` 在调和基 `eq:harm` 下的系数，与近区一阶解（§4.2）对照。

空间矢量写成 `Fin 3 → ℝ`。每条定理都是“给定文中列出的成分之后”的代数，成分本身
（Fermi 坐标中的联络与红移、场方程的微分同胚协变、奇异场的 Hadamard 系数、近区解）不在此证明。
-/

@[expose] public noncomputable section
open Finset

namespace ChargedBH.FirstOrder

/-- 点积。 -/
def dot (a b : Fin 3 → ℝ) : ℝ := ∑ k, a k * b k

/-! ## `eq:testbody` -/

/-- 线性化之前的 Lorentz 力方程右边（第 `i` 分量），按文中列出的成分写出，`ε` 标记一阶小量
（位移 `ζ` 与扰动 `(h, f)`）：
`-M[Γⁱ₀₀ + δΓⁱ₀₀] + q (1/u⁰)[F_{i0} + F_{ij} ζ̇ʲ + δF^i{}_0]`，其中
`Γⁱ₀₀ = (1 + a·x) aᵢ + R_{0i0j} xʲ`（`x = εζ`），`δΓⁱ₀₀ = h_{i0,0} - ½h_{00,i} - h_{ij}aⱼ`，
`1/u⁰ = 1 + a·x - ½h₀₀`，`F_{i0}(x) = Eᵢ + xᵏ∂ₖF_{i0}`，`δF^i{}_0 = f_{i0} - h_{ij}Eⱼ`。
记号：`R i j = R_{0i0j}`，`dF k i = ∂ₖF_{i0}`，`Fm i j = F_{ij}`，`dh i = h_{i0,0}`，
`dh00 i = h_{00,i}`，`h i j = h_{ij}`。 -/
def lorentzRHS (ε M q h00 : ℝ) (a E ζ ζd f dh dh00 : Fin 3 → ℝ)
    (R dF Fm h : Fin 3 → Fin 3 → ℝ) (i : Fin 3) : ℝ :=
  -M * ((1 + ε * dot a ζ) * a i + ε * ∑ j, R i j * ζ j
        + ε * (dh i - dh00 i / 2 - ∑ j, h i j * a j))
  + q * ((1 + ε * dot a ζ) - ε * h00 / 2)
      * (E i + ε * (∑ k, ζ k * dF k i + ∑ j, Fm i j * ζd j + f i - ∑ j, h i j * E j))

/-- `eq:testbody`：在零阶方程 `M a = q E` 下，零阶项与 `a·ζ`、`h_{ij}aⱼ` 项相消，`ε` 的一次项正是
`eq:testbody` 的右边，其余为 `ε²` 项（显式写出）。 -/
theorem testbody (ε M q h00 : ℝ) (a E ζ ζd f dh dh00 : Fin 3 → ℝ)
    (R dF Fm h : Fin 3 → Fin 3 → ℝ) (hz : ∀ j, M * a j = q * E j) (i : Fin 3) :
    lorentzRHS ε M q h00 a E ζ ζd f dh dh00 R dF Fm h i
      = ε * (-M * ∑ j, R i j * ζ j + q * (∑ k, ζ k * dF k i + ∑ j, Fm i j * ζd j)
              + q * f i - q * h00 * E i / 2 - M * dh i + M * dh00 i / 2)
        + ε ^ 2 * (q * (dot a ζ - h00 / 2)
              * (∑ k, ζ k * dF k i + ∑ j, Fm i j * ζd j + f i - ∑ j, h i j * E j)) := by
  have hs : M * ∑ j, h i j * a j = q * ∑ j, h i j * E j := by
    rw [mul_sum, mul_sum]
    refine sum_congr rfl fun j _ => ?_
    have := hz j
    linear_combination h i j * this
  unfold lorentzRHS
  linear_combination (-1 - ε * dot a ζ) * hz i + ε * hs

/-! ## `eq:cconst` -/

/-- `eq:cconst`：(1) `g₀₀ = -(1 + a·x)²` 在 `x = λ(x̄ + ζ)` 处，`λ` 的一次项中不含 `x̄` 的部分是
`-2a·ζ`；(2) `dxⁱ = λ(dx̄ⁱ + ζ̇ⁱ dt̄)` 使 `δᵢⱼ dxⁱdxʲ / λ²` 中 `dt̄ dx̄ⁱ` 的系数为 `2λζ̇ᵢ`，即
`c_{0i}` 中的 `ζ̇ᵢ`。加上正则场在 `γ` 上的值即得 `eq:cconst`。 -/
theorem cconst (l : ℝ) (a xb ζ X v : Fin 3 → ℝ) (T : ℝ) :
    -(1 + l * (dot a xb + dot a ζ)) ^ 2
        = -1 - 2 * l * dot a xb - 2 * l * dot a ζ - l ^ 2 * (dot a xb + dot a ζ) ^ 2 ∧
    ∑ k, (X k + l * v k * T) ^ 2
        = ∑ k, X k ^ 2 + 2 * l * T * dot v X + l ^ 2 * T ^ 2 * dot v v := by
  refine ⟨by ring, ?_⟩
  simp only [dot, mul_sum, ← sum_add_distrib]
  refine sum_congr rfl fun k _ => ?_
  ring

/-! ## 表 1：各极限 -/

/-- `eq:eom1` 中的自力部分 `q f_{i0} - ½q h₀₀ Eᵢ - M h_{i0,0} + ½M h_{00,i}`。 -/
def selfForce (M q f h00 E dh dh00 : ℝ) : ℝ := q * f - q * h00 * E / 2 - M * dh + M * dh00 / 2

/-- 表 1：不带电（`q = 0`）只剩引力自力；`E = 0`（真空背景）时没有耦合项，电磁与引力两部分
相加；把度规扰动写成 `G ĥ`，`G → 0` 时只剩 `q f`。哪些场是尾场、局部项是否消失，属于文中论证。 -/
theorem limits (M q f h00 E dh dh00 G hh00 hdh hdh00 : ℝ) :
    selfForce M 0 f h00 E dh dh00 = -M * dh + M * dh00 / 2 ∧
    selfForce M q f h00 0 dh dh00 = q * f + (-M * dh + M * dh00 / 2) ∧
    selfForce M q f (0 * hh00) E (0 * hdh) (0 * hdh00) = q * f ∧
    selfForce M q f (G * hh00) E (G * hdh) (G * hdh00)
      = q * f + G * (-q * hh00 * E / 2 - M * hdh + M * hdh00 / 2) := by
  unfold selfForce
  refine ⟨by ring, by ring, by ring, by ring⟩

/-! ## `eq:Qident` 的系数 -/

section Qid
variable {V W : Type*} [AddCommGroup V] [Module ℝ V] [AddCommGroup W] [Module ℝ W]

/-- `eq:Qident`：`φ*G = G₀ + μ₁X + μ₂G₂ + μ₁μ₂Y`（`X = 𝓛_ξG₀`，`Y = 𝓛_ξG₂`），代入
`𝓔⁽¹⁾ + 𝓠 + 𝓒`，`μ₁μ₂` 的系数是 `𝓔⁽¹⁾[Y] + 2𝓠[X, G₂]`（因子 2 来自 `𝓠` 的对称性），其余项的
`(μ₁, μ₂)` 次数不是 `(1, 1)`（显式写出）。由场方程的微分同胚协变，这个系数等于 `𝓛_ξ 𝓔⁽¹⁾[G₂] = 0`，
从而得 `eq:Qident`；协变性本身不在此形式化。 -/
theorem qident_coeff (E₁ : V →ₗ[ℝ] W) (Q : V →ₗ[ℝ] V →ₗ[ℝ] W) (C : V →ₗ[ℝ] V →ₗ[ℝ] V →ₗ[ℝ] W)
    (hQ : ∀ a b, Q a b = Q b a) (X G₂ Y : V) (μ₁ μ₂ : ℝ) :
    let δ := μ₁ • X + μ₂ • G₂ + (μ₁ * μ₂) • Y
    E₁ δ + Q δ δ + C δ δ δ
      = μ₁ • E₁ X + μ₂ • E₁ G₂ + μ₁ ^ 2 • Q X X + μ₂ ^ 2 • Q G₂ G₂
        + (μ₁ * μ₂) • (E₁ Y + (2 : ℝ) • Q X G₂)
        + ((μ₁ ^ 2 * μ₂) • (Q X Y + Q Y X) + (μ₁ * μ₂ ^ 2) • (Q G₂ Y + Q Y G₂)
           + (μ₁ ^ 2 * μ₂ ^ 2) • Q Y Y + C δ δ δ) := by
  intro δ
  simp only [δ, map_add, map_smul, LinearMap.add_apply, LinearMap.smul_apply, hQ G₂ X]
  module

/-- `eq:Qident` 本身：若 `μ₁μ₂` 系数为零（来自协变性与 `𝓔⁽¹⁾[G₂] = 0`），则 `2𝓠[X, G₂] = -𝓔⁽¹⁾[Y]`。 -/
theorem qident (E₁ : V →ₗ[ℝ] W) (Q : V →ₗ[ℝ] V →ₗ[ℝ] W) (X G₂ Y : V)
    (h : E₁ Y + (2 : ℝ) • Q X G₂ = 0) : (2 : ℝ) • Q X G₂ = -E₁ Y := by
  rw [eq_neg_iff_add_eq_zero, add_comm]; exact h

end Qid

/-! ## `eq:Sr0` 与近区一阶解的对照 -/

/-- `eq:Sr0` 的度规空间分量 `h_{ij} = q(-4E_{(i}n_{j)} + δᵢⱼ E·n)` 写成调和基 `eq:harm`
`X^D·n nᵢnⱼ + X^E_{(i}nⱼ₎ + X^F·n δᵢⱼ` 时，`X^D = 0`、`X^E = -4qE`、`X^F = qE`，
故 `X^D + X^F = qE`，与近区一阶解的 `H^D + H^F = qE` 相同；`h₀₀`、`a₀` 的系数 `5qE`、
`-(M + q²/2M)E` 分别就是 `H^A`、`H'`。近区一侧的数值（已独立重算）作为输入。 -/
theorem sr0_harm (M q : ℝ) (E n : Fin 3 → ℝ) (HA HD HF HP : Fin 3 → ℝ)
    (hA : HA = fun k => 5 * q * E k) (hDF : ∀ k, HD k + HF k = q * E k)
    (hP : HP = fun k => -(M + q ^ 2 / (2 * M)) * E k) (i j : Fin 3) :
    let XD : Fin 3 → ℝ := 0
    let XE : Fin 3 → ℝ := fun k => -4 * q * E k
    let XF : Fin 3 → ℝ := fun k => q * E k
    (q * (-4 * ((E i * n j + E j * n i) / 2) + (if i = j then 1 else 0) * dot E n)
        = dot XD n * n i * n j + (XE i * n j + XE j * n i) / 2
          + dot XF n * (if i = j then 1 else 0)) ∧
    (∀ k, XD k + XF k = HD k + HF k) ∧
    5 * q * dot E n = dot HA n ∧
    -(M + q ^ 2 / (2 * M)) * dot E n = dot HP n := by
  intro XD XE XF
  refine ⟨?_, ?_, ?_, ?_⟩
  · have h0 : dot XD n = 0 := by simp [XD, dot]
    have h1 : dot XF n = q * dot E n := by simp only [XF, dot, mul_sum]; ring_nf
    rw [h0, h1]
    simp only [XE]
    ring
  · intro k; rw [hDF k]; simp [XD, XF]
  · subst hA; simp only [dot, mul_sum]; refine sum_congr rfl fun k _ => ?_; ring
  · subst hP; simp only [dot, mul_sum]; refine sum_congr rfl fun k _ => ?_; ring


/-- 叉积。 -/
def cross (a b : Fin 3 → ℝ) : Fin 3 → ℝ :=
  ![a 1 * b 2 - a 2 * b 1, a 2 * b 0 - a 0 * b 2, a 0 * b 1 - a 1 * b 0]

/-- `eq:Sr0` 的磁型部分：`h₀ᵢ = 2q(B×n)ᵢ`、`aᵢ = M(B×n)ᵢ` 的系数，等于近区一阶解磁宇称部分的
`W = 2q`、`U = M`（近区一侧的数值作为输入）。 -/
theorem sr0_mag (M q W U : ℝ) (B n : Fin 3 → ℝ) (hW : W = 2 * q) (hU : U = M) (i : Fin 3) :
    2 * q * cross B n i = W * cross B n i ∧ M * cross B n i = U * cross B n i := by
  subst hW hU; exact ⟨rfl, rfl⟩


/-! ## `eq:gauge1` 中势的李导数 -/

/-- `𝓛_ξA = ξ·F + d(ξ·A)`（坐标 jet 层面，一点处）：`(𝓛_ξA)_a = ξᵇ∂_bA_a + A_b∂_aξᵇ`，
`F_{ba} = ∂_bA_a - ∂_aA_b`，`∂_a(ξᵇA_b) = A_b∂_aξᵇ + ξᵇ∂_aA_b`。记号：`dA b a = ∂_bA_a`，
`dξ a b = ∂_aξᵇ`。 -/
theorem lie_A {n : ℕ} (ξ A : Fin n → ℝ) (dξ dA : Fin n → Fin n → ℝ) (a : Fin n) :
    ∑ b, (ξ b * dA b a + A b * dξ a b)
      = ∑ b, ξ b * (dA b a - dA a b) + ∑ b, (A b * dξ a b + ξ b * dA a b) := by
  rw [← sum_add_distrib]
  refine sum_congr rfl fun b _ => ?_
  ring

end ChargedBH.FirstOrder
