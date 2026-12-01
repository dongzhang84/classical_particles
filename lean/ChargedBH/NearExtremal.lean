module

public import Mathlib

/-!
# 近极端的检验体拉氏量 `eq:r2L`

大源为 RN`(m, e₂)`，`e₂ = m(1 + η)`；检验体质量 `μ`、电荷 `e = μ(1 - δ)`；`r = ρ + m`，`U = 1 + m/ρ`。
静止或慢速的带电检验体的拉氏量（坐标时为参数）为
`L = -μ √(f - K w) - e e₂ / r`，`f = 1 - 2m/r + e₂²/r²`，`w = v²`，
其中 `K` 是空间度规因子在 `η = 0` 时的值 `U²`（各向同性坐标中极端 RN 的空间度规是 `U² δᵢⱼ`；
`K` 对 `η` 的依赖只出现在 `ηv²` 这样的二阶项里，不影响一阶系数）。

这里证明：`L` 在 `η = δ = w = 0` 处的值是常数 `-μ`，三个一阶偏导数分别是
`∂L/∂w = μU³/2`、`∂L/∂η = -μm(m + ρ)/(ρr)`、`∂L/∂δ = μm/r`，
合起来就是 `eq:r2L`：`L ≈ -μ + (μ/2)U³v² - μm[ηm + (η - δ)ρ]/(ρ(ρ + m))`。
拉氏量的形式（带电粒子在静态时空中的作用量）是出发点，二阶余项不在此估计。
-/

@[expose] public noncomputable section

namespace ChargedBH.NearExtremal

/-- 检验体拉氏量，变量 `η, δ, w = v²`。 -/
def lag (μ m ρ η δ w : ℝ) : ℝ :=
  -μ * Real.sqrt (1 - 2 * m / (ρ + m) + (m * (1 + η)) ^ 2 / (ρ + m) ^ 2
      - (1 + m / ρ) ^ 2 * w)
    - μ * (1 - δ) * (m * (1 + η)) / (ρ + m)

variable (μ m ρ : ℝ) (hm : 0 < m) (hρ : 0 < ρ)
include hm hρ

theorem f0_eq : 1 - 2 * m / (ρ + m) + (m * (1 + 0)) ^ 2 / (ρ + m) ^ 2 - (1 + m / ρ) ^ 2 * 0
    = (ρ / (ρ + m)) ^ 2 := by
  have : ρ + m ≠ 0 := by linarith
  field_simp; ring

theorem sqrt_f0 : Real.sqrt (1 - 2 * m / (ρ + m) + (m * (1 + 0)) ^ 2 / (ρ + m) ^ 2
    - (1 + m / ρ) ^ 2 * 0) = ρ / (ρ + m) := by
  rw [f0_eq m ρ hm hρ, Real.sqrt_sq (div_nonneg hρ.le (by linarith))]

/-- 零阶：`L(0,0,0) = -μ`（无关常数）。 -/
theorem lag_zero : lag μ m ρ 0 0 0 = -μ := by
  unfold lag
  rw [sqrt_f0 m ρ hm hρ]
  have : ρ + m ≠ 0 := by linarith
  field_simp; ring

/-- `∂L/∂w = μU³/2`。 -/
theorem lag_dw : HasDerivAt (fun w => lag μ m ρ 0 0 w) (μ / 2 * (1 + m / ρ) ^ 3) 0 := by
  have hr : ρ + m ≠ 0 := by linarith
  have hρ0 : ρ ≠ 0 := hρ.ne'
  have hin : HasDerivAt (fun w : ℝ => 1 - 2 * m / (ρ + m) + (m * (1 + 0)) ^ 2 / (ρ + m) ^ 2
      - (1 + m / ρ) ^ 2 * w) (-(1 + m / ρ) ^ 2) 0 := by
    simpa using ((hasDerivAt_id (0 : ℝ)).const_mul ((1 + m / ρ) ^ 2)).const_sub
      (1 - 2 * m / (ρ + m) + (m * (1 + 0)) ^ 2 / (ρ + m) ^ 2)
  have hne : (1 - 2 * m / (ρ + m) + (m * (1 + 0)) ^ 2 / (ρ + m) ^ 2 - (1 + m / ρ) ^ 2 * 0) ≠ 0 := by
    rw [f0_eq m ρ hm hρ]; positivity
  have h := ((hin.sqrt hne).const_mul (-μ)).sub_const (μ * (1 - 0) * (m * (1 + 0)) / (ρ + m))
  convert h using 1
  · funext w; simp only [lag]
  · rw [sqrt_f0 m ρ hm hρ]
    field_simp

/-- `∂L/∂δ = μm/r`。 -/
theorem lag_dδ : HasDerivAt (fun δ => lag μ m ρ 0 δ 0) (μ * m / (ρ + m)) 0 := by
  have hr : ρ + m ≠ 0 := by linarith
  have h := ((hasDerivAt_id (0 : ℝ)).const_mul (μ * (m * (1 + 0)) / (ρ + m))).const_add
    (-μ * Real.sqrt (1 - 2 * m / (ρ + m) + (m * (1 + 0)) ^ 2 / (ρ + m) ^ 2
      - (1 + m / ρ) ^ 2 * 0) - μ * (m * (1 + 0)) / (ρ + m))
  convert h using 1
  · funext δ; unfold lag; simp only [id]; ring
  · simp

/-- `∂L/∂η = -μm(m + ρ)/(ρr)`，即 `-μm²/(ρr) - μm/r`。 -/
theorem lag_dη :
    HasDerivAt (fun η => lag μ m ρ η 0 0) (-(μ * m * (m + ρ)) / (ρ * (ρ + m))) 0 := by
  have hr : ρ + m ≠ 0 := by linarith
  have hρ0 : ρ ≠ 0 := hρ.ne'
  have hin : HasDerivAt (fun η : ℝ => 1 - 2 * m / (ρ + m) + (m * (1 + η)) ^ 2 / (ρ + m) ^ 2
      - (1 + m / ρ) ^ 2 * 0) (2 * m ^ 2 / (ρ + m) ^ 2) 0 := by
    have h1 : HasDerivAt (fun η : ℝ => (m * (1 + η)) ^ 2) (2 * m ^ 2) 0 := by
      have := (((hasDerivAt_id (0 : ℝ)).const_add 1).const_mul m).pow 2
      convert this using 1
      · funext η; simp
      · simp; ring
    have := (h1.div_const ((ρ + m) ^ 2)).const_add (1 - 2 * m / (ρ + m))
    convert this.sub_const ((1 + m / ρ) ^ 2 * 0) using 1
  have hne : (1 - 2 * m / (ρ + m) + (m * (1 + 0)) ^ 2 / (ρ + m) ^ 2 - (1 + m / ρ) ^ 2 * 0) ≠ 0 := by
    rw [f0_eq m ρ hm hρ]; positivity
  have hlin : HasDerivAt (fun η : ℝ => μ * (1 - 0) * (m * (1 + η)) / (ρ + m)) (μ * m / (ρ + m))
      0 := by
    have := (((hasDerivAt_id (0 : ℝ)).const_add 1).const_mul (μ * (1 - 0) * m)).div_const (ρ + m)
    convert this using 1
    · funext η; simp only [id]; ring
    · simp
  have h := ((hin.sqrt hne).const_mul (-μ)).sub hlin
  convert h using 1
  · funext η; simp only [lag, Pi.sub_apply]
  · rw [sqrt_f0 m ρ hm hρ]
    field_simp
    ring

end ChargedBH.NearExtremal
