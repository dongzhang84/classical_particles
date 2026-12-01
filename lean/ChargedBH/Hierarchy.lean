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


/-! ## 渐近展开的唯一性：`eq:hier` 的各阶系数为零 -/

section Unique
open Filter Topology Asymptotics

variable {X : Type*} [NormedAddCommGroup X] [NormedSpace ℝ X]

/-- 若 `λᵏ (a + λ r(λ)) = O(λ^{k+1})`（`λ → 0`），且 `r` 在 0 附近有界，则 `a = 0`。 -/
theorem coeff_zero (a : X) (r : ℝ → X) (k : ℕ) (hr : r =O[𝓝 0] (fun _ => (1 : ℝ)))
    (h : (fun l : ℝ => l ^ k • (a + l • r l)) =O[𝓝 0] (fun l : ℝ => l ^ (k + 1))) : a = 0 := by
  obtain ⟨c, hc⟩ := h.bound
  obtain ⟨c', hc'⟩ := hr.bound
  have key : ∀ᶠ l in 𝓝[≠] (0 : ℝ), ‖a‖ ≤ (|c| + |c'|) * |l| := by
    have h1 := nhdsWithin_le_nhds (s := {(0:ℝ)}ᶜ) hc
    have h2 := nhdsWithin_le_nhds (s := {(0:ℝ)}ᶜ) hc'
    filter_upwards [h1, h2, self_mem_nhdsWithin] with l hl hl' hne
    have hl0 : l ≠ 0 := hne
    have hpos : 0 < |l| ^ k := pow_pos (abs_pos.mpr hl0) k
    rw [norm_smul, norm_pow, Real.norm_eq_abs, norm_pow, Real.norm_eq_abs, pow_succ] at hl
    have hb : ‖a + l • r l‖ ≤ c * |l| := by
      have : |l| ^ k * ‖a + l • r l‖ ≤ |l| ^ k * (c * |l|) := by linarith
      exact le_of_mul_le_mul_left this hpos
    have hr1 : ‖r l‖ ≤ c' := by simpa using hl'
    have : ‖a‖ ≤ ‖a + l • r l‖ + |l| * ‖r l‖ := by
      have := norm_sub_le (a + l • r l) (l • r l)
      simpa [norm_smul, Real.norm_eq_abs] using this
    have hc0 : c * |l| ≤ |c| * |l| := mul_le_mul_of_nonneg_right (le_abs_self c) (abs_nonneg l)
    have hc1 : |l| * ‖r l‖ ≤ |l| * |c'| :=
      mul_le_mul_of_nonneg_left (hr1.trans (le_abs_self c')) (abs_nonneg l)
    nlinarith [abs_nonneg l]
  have lim : Tendsto (fun l : ℝ => (|c| + |c'|) * |l|) (𝓝[≠] 0) (𝓝 0) := by
    have : Tendsto (fun l : ℝ => (|c| + |c'|) * |l|) (𝓝 0) (𝓝 ((|c| + |c'|) * |0|)) :=
      (continuous_const.mul continuous_abs).tendsto 0
    simpa using this.mono_left nhdsWithin_le_nhds
  have : ‖a‖ ≤ 0 := ge_of_tendsto lim key
  exact norm_le_zero_iff.mp this

/-- `λ → 0` 时 `λⁿ = O(λᵐ)`（`m ≤ n`）。 -/
theorem pow_isBigO_pow {m n : ℕ} (h : m ≤ n) :
    (fun l : ℝ => l ^ n) =O[𝓝 0] (fun l : ℝ => l ^ m) := by
  refine IsBigO.of_bound 1 ?_
  filter_upwards [Metric.ball_mem_nhds (0 : ℝ) one_pos] with l hl
  rw [Metric.mem_ball, dist_zero_right] at hl
  simp only [norm_pow, one_mul]
  exact pow_le_pow_of_le_one (norm_nonneg l) hl.le h

/-- `eq:hier` 的各阶方程：若截断到三阶的近区场满足 `𝓔⁽¹⁾[δ] + 𝓠[δ,δ] + 𝓒[δ,δ,δ] = O(λ⁴)`，
则 `λ`、`λ²`、`λ³` 的系数都为零，即 `eq:hier` 三行。前提 `O(λ⁴)` 由 `𝓔[Ḡ] = 0` 与展开的余项给出，
不在此形式化。 -/
theorem hier_unique (E₁ : X →ₗ[ℝ] X) (Q : X →ₗ[ℝ] X →ₗ[ℝ] X) (C : X →ₗ[ℝ] X →ₗ[ℝ] X →ₗ[ℝ] X)
    (hQ : ∀ a b, Q a b = Q b a) (G₁ G₂ G₃ : X)
    (h : (fun l : ℝ => let δ := l • G₁ + l ^ 2 • G₂ + l ^ 3 • G₃; E₁ δ + Q δ δ + C δ δ δ)
      =O[𝓝 0] (fun l : ℝ => l ^ 4)) :
    E₁ G₁ = 0 ∧ E₁ G₂ + Q G₁ G₁ = 0 ∧ E₁ G₃ + (2 : ℝ) • Q G₁ G₂ + C G₁ G₁ G₁ = 0 := by
  set a₁ := E₁ G₁
  set a₂ := E₁ G₂ + Q G₁ G₁
  set a₃ := E₁ G₃ + (2 : ℝ) • Q G₁ G₂ + C G₁ G₁ G₁
  set P : ℝ → X := fun l =>
    (l ^ 0 • (Q G₁ G₃ + Q G₂ G₂ + Q G₃ G₁ + C G₁ G₁ G₂ + C G₁ G₂ G₁ + C G₂ G₁ G₁)
          + l ^ 1 • (Q G₂ G₃ + Q G₃ G₂ + C G₁ G₁ G₃ + C G₁ G₂ G₂ + C G₁ G₃ G₁ + C G₂ G₁ G₂
          + C G₂ G₂ G₁ + C G₃ G₁ G₁)
          + l ^ 2 • (Q G₃ G₃ + C G₁ G₂ G₃ + C G₁ G₃ G₂ + C G₂ G₁ G₃ + C G₂ G₂ G₂ + C G₂ G₃ G₁
          + C G₃ G₁ G₂ + C G₃ G₂ G₁)
          + l ^ 3 • (C G₁ G₃ G₃ + C G₂ G₂ G₃ + C G₂ G₃ G₂ + C G₃ G₁ G₃ + C G₃ G₂ G₂ + C G₃ G₃ G₁)
          + l ^ 4 • (C G₂ G₃ G₃ + C G₃ G₂ G₃ + C G₃ G₃ G₂)
          + l ^ 5 • (C G₃ G₃ G₃)) with hPdef
  have hP : Continuous P := by rw [hPdef]; fun_prop
  have hPb : P =O[𝓝 0] (fun _ => (1 : ℝ)) := (hP.tendsto 0).isBigO_one ℝ
  have hg : ∀ l : ℝ, (let δ := l • G₁ + l ^ 2 • G₂ + l ^ 3 • G₃; E₁ δ + Q δ δ + C δ δ δ)
      = l • a₁ + l ^ 2 • a₂ + l ^ 3 • a₃ + l ^ 4 • P l := fun l => hier E₁ Q C hQ G₁ G₂ G₃ l
  have hg' : (fun l : ℝ => l • a₁ + l ^ 2 • a₂ + l ^ 3 • a₃ + l ^ 4 • P l) =O[𝓝 0]
      (fun l : ℝ => l ^ 4) := by
    have hfun : (fun l : ℝ => let δ := l • G₁ + l ^ 2 • G₂ + l ^ 3 • G₃; E₁ δ + Q δ δ + C δ δ δ)
        = fun l : ℝ => l • a₁ + l ^ 2 • a₂ + l ^ 3 • a₃ + l ^ 4 • P l := funext hg
    rwa [hfun] at h
  -- a₁
  have e₁ : a₁ = 0 := by
    refine coeff_zero a₁ (fun l => a₂ + l • a₃ + l ^ 2 • P l) 1 ?_ ?_
    · have : Continuous (fun l : ℝ => a₂ + l • a₃ + l ^ 2 • P l) := by fun_prop
      exact (this.tendsto 0).isBigO_one ℝ
    · refine (hg'.congr_left fun l => ?_).trans (pow_isBigO_pow (by norm_num))
      module
  have e₂ : a₂ = 0 := by
    refine coeff_zero a₂ (fun l => a₃ + l • P l) 2 ?_ ?_
    · have : Continuous (fun l : ℝ => a₃ + l • P l) := by fun_prop
      exact (this.tendsto 0).isBigO_one ℝ
    · refine (hg'.congr_left fun l => ?_).trans (pow_isBigO_pow (by norm_num))
      rw [e₁]; module
  have e₃ : a₃ = 0 := by
    refine coeff_zero a₃ (fun l => P l) 3 hPb ?_
    refine hg'.congr_left fun l => ?_
    rw [e₁, e₂]; module
  exact ⟨e₁, e₂, e₃⟩

end Unique

end ChargedBH.Hierarchy
