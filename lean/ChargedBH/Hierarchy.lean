module

public import Mathlib

/-!
# 逐阶近区方程 `eq:hier` 与 RN 各向同性展开 `eq:RN`

**`eq:hier`**：场方程在近区背景附近的展开 `eq:Eexpand`，
`𝓔[Ḡ⁽⁰⁾ + δ] = 𝓔⁽¹⁾[δ] + 𝓠[δ,δ] + 𝓒[δ,δ,δ] + …`，其中 `𝓔⁽¹⁾` 线性、`𝓠` 对称双线性、`𝓒` 三线性
（这是 `𝓔⁽¹⁾`、`𝓠`、`𝓒` 的定义）。代入 `eq:nearexp` 的 `δ = λG₁ + λ²G₂ + λ³G₃`，按 `λ` 的次数
归并，`λ`、`λ²`、`λ³` 的系数正是 `eq:hier` 三行的左边减右边，其余是 `λ⁴` 乘一个 `λ` 的多项式。
这里只做代数，不含展开的存在（假设 (ii) 给出的渐近展开）与“逐阶系数为零”这一步（渐近展开的唯一性）。

**`eq:RN`**：以 `x = 1/r̄` 为变量，各向同性坐标中 RN 解的闭式
`g₀₀ = -[(1 - k x²)/ψ]²`、`g_{ij}/δ_{ij} = ψ²`、`A₀ = -q x/ψ`（`ψ = 1 + Mx + kx²`，`k = (M² - q²)/4`，
即 `r = r̄ + M + k/r̄`）减去 `eq:RN` 的二阶多项式，恰为 `x³` 乘一个在 `x = 0` 处正则的有理式。
闭式本身是已知解（第一次独立重算也验证了各向同性关系），不在此形式化。
-/

@[expose] public noncomputable section

namespace ChargedBH.Hierarchy

variable {V W : Type*} [AddCommGroup V] [Module ℝ V] [AddCommGroup W] [Module ℝ W]

/-- `eq:hier` 的系数归并。`hQ` 是 `𝓠` 的对称性，第三阶的因子 2 由它而来。 -/
theorem hier (E₁ : V →ₗ[ℝ] W) (Q : V →ₗ[ℝ] V →ₗ[ℝ] W) (C : V →ₗ[ℝ] V →ₗ[ℝ] V →ₗ[ℝ] W)
    (hQ : ∀ a b, Q a b = Q b a) (G₁ G₂ G₃ : V) (l : ℝ) :
    let δ := l • G₁ + l ^ 2 • G₂ + l ^ 3 • G₃
    E₁ δ + Q δ δ + C δ δ δ
      = l • E₁ G₁ + l ^ 2 • (E₁ G₂ + Q G₁ G₁)
        + l ^ 3 • (E₁ G₃ + (2 : ℝ) • Q G₁ G₂ + C G₁ G₁ G₁)
        + l ^ 4 • (l ^ 0 • (Q G₁ G₃ + Q G₂ G₂ + Q G₃ G₁ + C G₁ G₁ G₂ + C G₁ G₂ G₁ + C G₂ G₁ G₁)
          + l ^ 1 • (Q G₂ G₃ + Q G₃ G₂ + C G₁ G₁ G₃ + C G₁ G₂ G₂ + C G₁ G₃ G₁ + C G₂ G₁ G₂
          + C G₂ G₂ G₁ + C G₃ G₁ G₁)
          + l ^ 2 • (Q G₃ G₃ + C G₁ G₂ G₃ + C G₁ G₃ G₂ + C G₂ G₁ G₃ + C G₂ G₂ G₂ + C G₂ G₃ G₁
          + C G₃ G₁ G₂ + C G₃ G₂ G₁)
          + l ^ 3 • (C G₁ G₃ G₃ + C G₂ G₂ G₃ + C G₂ G₃ G₂ + C G₃ G₁ G₃ + C G₃ G₂ G₂ + C G₃ G₃ G₁)
          + l ^ 4 • (C G₂ G₃ G₃ + C G₃ G₂ G₃ + C G₃ G₃ G₂)
          + l ^ 5 • (C G₃ G₃ G₃)) := by
  intro δ
  simp only [δ, map_add, map_smul, LinearMap.add_apply, LinearMap.smul_apply, hQ G₂ G₁]
  module

/-- `eq:RN`：各向同性 RN 的闭式与其 `1/r̄²` 阶展开之差为 `x³` 乘有理式（`ψ ≠ 0`）。 -/
theorem rn_iso (M q x : ℝ) (hψ : 1 + M * x + (M ^ 2 - q ^ 2) / 4 * x ^ 2 ≠ 0) :
    let k := (M ^ 2 - q ^ 2) / 4
    let ψ := 1 + M * x + k * x ^ 2
    (-((1 - k * x ^ 2) / ψ) ^ 2
      = (-1 + 2 * M * x - (2 * M ^ 2 + q ^ 2) * x ^ 2)
        + x ^ 3 * ((2*M^6*x^3 + 14*M^5*x^2 - 3*M^4*q^2*x^3 + 32*M^4*x - 4*M^3*q^2*x^2 + 24*M^3
          + 24*M^2*q^2*x - 10*M*q^4*x^2 + 40*M*q^2 + q^6*x^3 - 8*q^4*x) / (16 * ψ ^ 2))) ∧
    (ψ ^ 2 = (1 + 2 * M * x + (3 * M ^ 2 - q ^ 2) / 2 * x ^ 2)
        + x ^ 3 * ((q - M) * (M + q) * (q ^ 2 * x - M ^ 2 * x - 8 * M) / 16)) ∧
    (-q * x / ψ = (-q * x + M * q * x ^ 2)
        - x ^ 3 * (q * (M ^ 3 * x + 3 * M ^ 2 - M * q ^ 2 * x + q ^ 2) / (4 * ψ))) := by
  intro k ψ
  have h : ψ ≠ 0 := hψ
  refine ⟨?_, ?_, ?_⟩
  · field_simp
    ring
  · ring
  · field_simp
    simp only [ψ, k]
    ring

end ChargedBH.Hierarchy
