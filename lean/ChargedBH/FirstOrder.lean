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


/-! ## `eq:DAC`、`eq:e2`：近区二阶的远区数据

近区坐标 `x = λ(x̄ + ζ(t))`、`t = t₀ + λt̄` 的 Jacobian：`∂xʲ/∂x̄ⁱ = λδᵢʲ`、`∂t/∂x̄ⁱ = 0`、`∂xʲ/∂t̄ = λ²ζ̇ʲ`、
`∂t/∂t̄ = λ`。近区场 `ḡ = λ⁻²g`、`Ā = λ⁻¹A` 的分量按张量变换给出（场强 `F̄ = λ⁻¹F` 同理）。
下面先写出变换后的分量，再代入远区场在 `γ` 附近的展开，读出 `eq:block-input` 中的系数。
远区一阶场只取正则场（奇异场不进入是另一件事，属于文中论证）。 -/

/-- `ḡ₀₀ = g₀₀(x) + λh₀₀(x)` 在 `x = λ(x̄ + ζ)` 处：`λ²` 项中对 `x̄` 线性的系数是 `D^A`
（`eq:DAC`），这里写成 `dh i - 2aᵢ(a·ζ) - Σⱼ(Rᵢⱼ + Rⱼᵢ)ζʲ`，`R` 对称时即 `-2R_{0i0j}ζʲ`。
`g₀₀ = -(1 + a·x)² - R_{0i0j}xⁱxʲ`（`eq:fermiacc`），`h₀₀(x) = h₀ + dh·x`；`ḡ₀₀` 中来自 `ζ̇` 的项
（`2λζ̇ʲg₀ⱼ`、`λ²ζ̇²`）不含 `x̄`，不影响 `D^A`。 -/
theorem data_DA (l h0 : ℝ) (a xb ζ dh : Fin 3 → ℝ) (R : Fin 3 → Fin 3 → ℝ) :
    -(1 + l * (dot a xb + dot a ζ)) ^ 2
        - l ^ 2 * ∑ i, ∑ j, R i j * (xb i + ζ i) * (xb j + ζ j)
        + l * h0 + l ^ 2 * ∑ i, dh i * (xb i + ζ i)
      = -1 + l * (-2 * dot a xb - 2 * dot a ζ + h0)
        + l ^ 2 * (∑ i, (dh i - 2 * a i * dot a ζ - ∑ j, (R i j + R j i) * ζ j) * xb i)
        + l ^ 2 * (-(dot a xb) ^ 2 - ∑ i, ∑ j, R i j * xb i * xb j)
        + l ^ 2 * (-(dot a ζ) ^ 2 - ∑ i, ∑ j, R i j * ζ i * ζ j + dot dh ζ) := by
  simp only [dot, Fin.sum_univ_three]
  ring

/-- 张量变换：`ḡ_{i0̄} = λ⁻²Σⱼ(λδᵢʲ)(λg_{j0} + λ²Σₖζ̇ᵏg_{jk}) = g_{i0} + λΣₖζ̇ᵏg_{ik}`。 -/
theorem pullback_i0 (l : ℝ) (hl : l ≠ 0) (gj0 ζd : Fin 3 → ℝ) (gs : Fin 3 → Fin 3 → ℝ)
    (i : Fin 3) :
    (l ^ 2)⁻¹ * ∑ j, (if j = i then l else 0) * (l * gj0 j + ∑ k, l ^ 2 * ζd k * gs j k)
      = gj0 i + l * ∑ k, ζd k * gs i k := by
  simp only [ite_mul, zero_mul, Finset.sum_ite_eq', Finset.mem_univ, ite_true,
    Fin.sum_univ_three]
  field_simp

/-- `eq:DAC` 的 `D^C`：代入 `g_{j0} = λ(h_{j0} + λt̄ḣ_{j0})`（一阶正则场在 `t₀ + λt̄` 处）、
`g_{jk} = δⱼₖ + λh_{jk}`、`ζ̇(t₀ + λt̄) = ζ̇ + λt̄ζ̈`，`λ²t̄` 的系数是 `ḣ_{i0} + ζ̈ᵢ`。 -/
theorem data_DC (l tb : ℝ) (h hd ζd ζdd : Fin 3 → ℝ) (hs : Fin 3 → Fin 3 → ℝ) (i : Fin 3) :
    l * (h i + l * tb * hd i)
        + l * ∑ k, (ζd k + l * tb * ζdd k) * ((if i = k then 1 else 0) + l * hs i k)
      = l * (h i + ζd i) + l ^ 2 * tb * (hd i + ζdd i) + l ^ 2 * ∑ k, ζd k * hs i k
        + l ^ 3 * tb * ∑ k, ζdd k * hs i k := by
  simp only [Fin.sum_univ_three, Fin.isValue]
  fin_cases i <;> simp <;> ring

/-- 场强的张量变换：`F̄_{i0̄} = λ⁻¹Σⱼ(λδᵢʲ)(λF_{j0} + λ²Σₖζ̇ᵏF_{jk}) = λF_{i0} + λ²Σₖ F_{ik}ζ̇ᵏ`。
`F̄` 与规范无关，所以下面的 `e` 不依赖背景势在 `O(x²)` 上的规范选取。 -/
theorem pullback_F (l : ℝ) (hl : l ≠ 0) (Fj0 ζd : Fin 3 → ℝ) (Fs : Fin 3 → Fin 3 → ℝ)
    (i : Fin 3) :
    l⁻¹ * ∑ j, (if j = i then l else 0) * (l * Fj0 j + ∑ k, l ^ 2 * ζd k * Fs j k)
      = l * Fj0 i + l ^ 2 * ∑ k, Fs i k * ζd k := by
  simp only [ite_mul, zero_mul, Finset.sum_ite_eq', Finset.mem_univ, ite_true,
    Fin.sum_univ_three]
  field_simp

/-- `eq:e2`：`F_{j0}(x) = Eⱼ + xᵏ∂ₖF_{j0} + λf_{j0}`（背景场的 Taylor 展开加一阶正则场）在
`x = λ(x̄ + ζ)` 处代入 `pullback_F`，`λ²` 项中不含 `x̄` 的部分是
`E^eff = f_{i0} + ζᵏ∂ₖF_{i0} + F_{ij}ζ̇ʲ`
（正文记号 $E^{\rm eff}$，旧记号 `e`，定理名沿用 `data_e`）。
近区的均匀电场就是 `F̄_{i0}` 的这一项，按 `eq:block-input` 它等于
`E⁰ - E^C`，即论文所说的两半之和。 -/
theorem data_e (l : ℝ) (E f xb ζ ζd : Fin 3 → ℝ) (dF Fs : Fin 3 → Fin 3 → ℝ) (i : Fin 3) :
    l * (E i + l * ∑ k, (xb k + ζ k) * dF k i + l * f i) + l ^ 2 * ∑ k, Fs i k * ζd k
      = l * E i + l ^ 2 * ∑ k, xb k * dF k i
        + l ^ 2 * (f i + ∑ k, ζ k * dF k i + ∑ k, Fs i k * ζd k) := by
  simp only [Fin.sum_univ_three]
  ring


/-! ## 单极修正的系数恒等式（§4.4，节点 `mono`）与宇称计数（§3.5，节点 `dimpar`） -/

/-- 背景沿参数变化 `G₀(μ) = G₀ + μ δG + μ² R` 时，新背景上的线性化算子
`𝓔⁽¹⁾_μ X = d/dν 𝓔[G₀(μ) + νX]|_{ν=0} = 𝓔⁽¹⁾X + 2𝓠[μδG + μ²R, X] + 3𝓒[δ, δ, X]`（`δ = μδG + μ²R`）
对 `μ` 的一次项是 `2𝓠[δG, X]`。所以单极修正（`δG = ∂_M G₀ δM + ∂_q G₀ δq`）与外场的二次项，就是线性化
算子对 `M`、`q` 的变分作用在外场上。 -/
theorem mono_coeff {V W : Type*} [AddCommGroup V] [Module ℝ V] [AddCommGroup W] [Module ℝ W]
    (E₁ : V →ₗ[ℝ] W) (Q : V →ₗ[ℝ] V →ₗ[ℝ] W) (C : V →ₗ[ℝ] V →ₗ[ℝ] V →ₗ[ℝ] W)
    (δG R X : V) (μ : ℝ) :
    let δ := μ • δG + (μ ^ 2) • R
    E₁ X + (2 : ℝ) • Q δ X + (3 : ℝ) • C δ δ X
      = E₁ X + μ • ((2 : ℝ) • Q δG X)
        + (μ ^ 2) • ((2 : ℝ) • Q R X + (3 : ℝ) • C (δG + μ • R) (δG + μ • R) X) := by
  intro δ
  simp only [δ, map_add, map_smul, LinearMap.add_apply, LinearMap.smul_apply, smul_add, smul_smul]
  module

/-- 宇称与时间反演的计数（§3.5）：近区一阶场各类的（空间宇称，时间反演）符号为：电型 `(-1, +1)`，
磁型 `(+1, -1)`，常数 `c₀₀`、`c_{ij}` 为 `(+1, +1)`，`c_{0i}` 为 `(-1, -1)`；决定运动的块要求
`(-1, +1)`。两两乘积中只有 `c × 电型` 与 `c_{0i} × 磁型` 落入这一块。各类场的符号与“线性化算子保持
宇称”是文中的论证，这里只检验乘法表。 -/
theorem parity_table :
    let cls : Fin 4 → ℤ × ℤ := ![(-1, 1), (1, -1), (1, 1), (-1, -1)]
    ∀ x y : Fin 4, ((cls x).1 * (cls y).1 = -1 ∧ (cls x).2 * (cls y).2 = 1)
      ↔ ((x = 0 ∧ y = 2) ∨ (x = 2 ∧ y = 0) ∨ (x = 1 ∧ y = 3) ∨ (x = 3 ∧ y = 1)) := by
  decide


/-- 真空背景（§5.4，节点 `vacprem`）：P 规范中近区一阶场为零，`G₁ = 0`，于是逐阶方程 `eq:hier` 第二、
三式中的二次项与三次项全部为零，近区二阶、三阶方程都是 RN 上的齐次线性问题，近区不产生局部项。 -/
theorem vac_no_quadratic {V W : Type*} [AddCommGroup V] [Module ℝ V] [AddCommGroup W]
    [Module ℝ W] (Q : V →ₗ[ℝ] V →ₗ[ℝ] W) (C : V →ₗ[ℝ] V →ₗ[ℝ] V →ₗ[ℝ] W) (G₁ G₂ : V)
    (h : G₁ = 0) :
    Q G₁ G₁ = 0 ∧ (2 : ℝ) • Q G₁ G₂ + C G₁ G₁ G₁ = 0 := by
  subst h; simp

end ChargedBH.FirstOrder
