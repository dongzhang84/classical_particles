module

public import Mathlib

/-!
# Alekseev–Belinski 解：检验体极限 `B = 1`（`eq:Bexp` 的零阶）

单位 `m₂ = 1`，小黑洞电荷 `e₁ = εe`。大源电荷 `Q = e₂ > 1`，Weyl 坐标中的间距 `L = ℓ`。
用 `ab_closed2.py` 的有理参数化：`v, d > 0`，`u = 1/(1+v)`，
`Q = (1 + u²)/(2u)`，`√(Q² - 1) = p = (1 - u²)/(2u)`，`t = p/(1 + v + d)`，`L = (p²/t - t)/2`。
它覆盖 `Q > 1`、`L` 大于零力半径的区域，并使下面的平方根都成为有理式。

平衡条件 `eq:AB` 的一阶：`m₁ = a₁ε + …`、`γ = g₁ε + …`，`g₁ = (e - a₁Q)/(L + 1)`，`(e - g₁)Q = a₁`。
各量的首项（都是 `ε` 的一次）：`σ₁ = σε`，`σ² = a₁² - e² + 2eg₁`；`r₊ = r₁ε`，
`r₁ = ((a₁ + σ)(1 + L) - eQ)/√(L² + Q² - 1)`；`μ = μ₁ε`，`μ₁ = (r₁² + e²)/(2r₁)`；红移 `N` 的零阶
`N₀ = 2σr₁/(r₁² - e²)`；在 RN`(1, Q)` 中红移为 `N₀` 的半径 `R₀ = (1 + √(1 - (1 - N₀²)Q²))/(1 - N₀²)`；
`B` 的零阶 `B₀ = Q R₀ N₀ e/(μ₁(R₀ - Q²))`。

定理 `bonnor_limit` 证明 `B₀ = 1`，即检验体极限回到 Bonnor 条件。这里只做零阶的代数（首项之比），
AB 解本身、不变量的定义、级数首项的读出不在此形式化。平方根都用 `Real.sqrt`，
先证明它们等于参数化下的有理式。
-/

@[expose] public noncomputable section
set_option linter.style.longLine false  -- 中间量的闭式由 SymPy 生成，行较长

namespace ChargedBH.ABExact

variable (v d e : ℝ)

def Q : ℝ := (v ^ 2 + 2 * v + 2) / (2 * (v + 1))
def L : ℝ := v * (d + v) * (v + 2) * (d + v + 2) / (4 * (v + 1) * (d + v + 1))
def a₁ : ℝ := e * (d + v) * (d + v + 2) * (v ^ 2 + 2 * v + 2)
  / (2 * d * (d * v + d + v ^ 2 + 2 * v + 2))
def g₁ : ℝ := (e - a₁ v d e * Q v) / (L v d + 1)
def σ : ℝ := Real.sqrt (a₁ v d e ^ 2 - e ^ 2 + 2 * e * g₁ v d e)
def W : ℝ := Real.sqrt (L v d ^ 2 + Q v ^ 2 - 1)
def r₁ : ℝ := ((a₁ v d e + σ v d e) * (1 + L v d) - e * Q v) / W v d
def μ₁ : ℝ := (r₁ v d e ^ 2 + e ^ 2) / (2 * r₁ v d e)
def N₀ : ℝ := 2 * σ v d e * r₁ v d e / (r₁ v d e ^ 2 - e ^ 2)
def R₀ : ℝ := (1 + Real.sqrt (1 - (1 - N₀ v d e ^ 2) * Q v ^ 2)) / (1 - N₀ v d e ^ 2)
def B₀ : ℝ := Q v * R₀ v d e * N₀ v d e * e / (μ₁ v d e * (R₀ v d e - Q v ^ 2))


/-- 参数化下出现的所有因子都为正，`field_simp` 用到它们非零。 -/
macro "ab_nz" : tactic => `(tactic| (
  have _h1 : (v + 1) ≠ 0 := by positivity
  have _h2 : (v + 2) ≠ 0 := by positivity
  have _h3 : (d + v) ≠ 0 := by positivity
  have _h4 : (d + v + 1) ≠ 0 := by positivity
  have _h5 : (d + v + 2) ≠ 0 := by positivity
  have _h6 : (d + 2 * v + 2) ≠ 0 := by positivity
  have _h7 : (v ^ 2 + 2 * v + 2) ≠ 0 := by positivity
  have _h8 : (d * v + v ^ 2 + 2 * v + 2) ≠ 0 := by positivity
  have _h9 : (d * v + 2 * d + v ^ 2 + 2 * v + 2) ≠ 0 := by positivity
  have _h10 : (d * v + d + v ^ 2 + 2 * v + 2) ≠ 0 := by positivity
  have _h11 : (d ^ 2 + 2 * d * v + 2 * d + v ^ 2 + 2 * v + 2) ≠ 0 := by positivity
  have _h12 : (d * v + d + v ^ 2 + 2 * v) ≠ 0 := by positivity
  have _h13 : v ≠ 0 := by positivity
  have _h14 : d ≠ 0 := by positivity
  have _h15 : e ≠ 0 := by positivity))

variable {v d e} (hv : 0 < v) (hd : 0 < d) (he : 0 < e)
include hv hd he

/-- `a₁` 满足平衡条件的一阶 `(e - g₁)Q = a₁`。 -/
theorem balance1 : (e - g₁ v d e) * Q v = a₁ v d e := by
  have h1 : (v + 1) ≠ 0 := by positivity
  have h2 : d + v + 1 ≠ 0 := by positivity
  have h3 : d * v + d + v ^ 2 + 2 * v + 2 ≠ 0 := by positivity
  have h4 : L v d + 1 ≠ 0 := by unfold L; positivity
  unfold g₁ a₁ Q
  unfold L at h4 ⊢
  field_simp
  ring

theorem σ_eq : σ v d e = e * v * (v + 2) * (d ^ 2 + 2 * d * v + 2 * d + v ^ 2 + 2 * v + 2)
    / (2 * d * (d * v + d + v ^ 2 + 2 * v + 2)) := by
  have h3 : d * v + d + v ^ 2 + 2 * v + 2 ≠ 0 := by positivity
  have h4 : L v d + 1 ≠ 0 := by unfold L; positivity
  unfold σ
  rw [show a₁ v d e ^ 2 - e ^ 2 + 2 * e * g₁ v d e
      = (e * v * (v + 2) * (d ^ 2 + 2 * d * v + 2 * d + v ^ 2 + 2 * v + 2)
          / (2 * d * (d * v + d + v ^ 2 + 2 * v + 2))) ^ 2 by
    unfold g₁ a₁ Q
    unfold L at h4 ⊢
    field_simp
    ring]
  exact Real.sqrt_sq (by positivity)

omit he in
theorem W_eq : W v d = v * (v + 2) * (d ^ 2 + 2 * d * v + 2 * d + v ^ 2 + 2 * v + 2)
    / (4 * (v + 1) * (d + v + 1)) := by
  unfold W
  rw [show L v d ^ 2 + Q v ^ 2 - 1
      = (v * (v + 2) * (d ^ 2 + 2 * d * v + 2 * d + v ^ 2 + 2 * v + 2)
          / (4 * (v + 1) * (d + v + 1))) ^ 2 by
    unfold L Q; field_simp; ring]
  exact Real.sqrt_sq (by positivity)

theorem r₁_eq : r₁ v d e = e * (d * v + d + v ^ 2 + 2 * v + 2) / d := by
  unfold r₁
  rw [σ_eq hv hd he, W_eq hv hd]
  unfold a₁ L Q
  field_simp
  ring

theorem N₀_eq : N₀ v d e = v * (v + 2) * (d ^ 2 + 2 * d * v + 2 * d + v ^ 2 + 2 * v + 2)
    / ((d * v + v ^ 2 + 2 * v + 2) * (d * v + 2 * d + v ^ 2 + 2 * v + 2)) := by
  have hA : d * v + v ^ 2 + 2 * v + 2 ≠ 0 := by positivity
  have hB : d * v + 2 * d + v ^ 2 + 2 * v + 2 ≠ 0 := by positivity
  have hden : r₁ v d e ^ 2 - e ^ 2
      = e ^ 2 * (d * v + v ^ 2 + 2 * v + 2) * (d * v + 2 * d + v ^ 2 + 2 * v + 2) / d ^ 2 := by
    rw [r₁_eq hv hd he]; field_simp; ring
  unfold N₀
  rw [hden, σ_eq hv hd he, r₁_eq hv hd he]
  field_simp

theorem R₀_eq : R₀ v d e = (d * v + v ^ 2 + 2 * v + 2) * (d * v + 2 * d + v ^ 2 + 2 * v + 2)
    / (4 * (v + 1) * (d + v + 1)) := by
  have hA : d * v + v ^ 2 + 2 * v + 2 ≠ 0 := by positivity
  have hB : d * v + 2 * d + v ^ 2 + 2 * v + 2 ≠ 0 := by positivity
  have hN : 1 - N₀ v d e ^ 2 = 4 * (d + v + 1) * (2 * d * v + 2 * d + v ^ 2 + 2 * v + 2)
      * (d * v ^ 2 + 2 * d * v + v ^ 3 + 3 * v ^ 2 + 4 * v + 2)
      / ((d * v + v ^ 2 + 2 * v + 2) * (d * v + 2 * d + v ^ 2 + 2 * v + 2)) ^ 2 := by
    rw [N₀_eq hv hd he]; field_simp; ring
  unfold R₀
  rw [show 1 - (1 - N₀ v d e ^ 2) * Q v ^ 2
      = (d * v * (v + 2) * (d * v + d + v ^ 2 + 2 * v + 2)
          / ((v + 1) * (d * v + v ^ 2 + 2 * v + 2) * (d * v + 2 * d + v ^ 2 + 2 * v + 2))) ^ 2 by
    rw [hN]; unfold Q; field_simp; ring]
  rw [Real.sqrt_sq (by positivity), hN]
  field_simp
  ring

theorem μ₁_eq : μ₁ v d e = e * (v ^ 2 + 2 * v + 2) * (d ^ 2 + 2 * d * v + 2 * d + v ^ 2 + 2 * v + 2)
    / (2 * d * (d * v + d + v ^ 2 + 2 * v + 2)) := by
  unfold μ₁
  rw [r₁_eq hv hd he]
  have : d * v + d + v ^ 2 + 2 * v + 2 ≠ 0 := by positivity
  field_simp
  ring

/-- 检验体极限：`B₀ = 1`。 -/
theorem bonnor_limit : B₀ v d e = 1 := by
  have hRQ : R₀ v d e - Q v ^ 2 = d * v * (v + 2) * (d * v + d + v ^ 2 + 2 * v + 2)
      / (4 * (v + 1) ^ 2 * (d + v + 1)) := by
    rw [R₀_eq hv hd he]; unfold Q; field_simp; ring
  unfold B₀
  rw [hRQ, μ₁_eq hv hd he, R₀_eq hv hd he, N₀_eq hv hd he]
  unfold Q
  have : d * v + v ^ 2 + 2 * v + 2 ≠ 0 := by positivity
  have : d * v + 2 * d + v ^ 2 + 2 * v + 2 ≠ 0 := by positivity
  have : d * v + d + v ^ 2 + 2 * v + 2 ≠ 0 := by positivity
  have : d ^ 2 + 2 * d * v + 2 * d + v ^ 2 + 2 * v + 2 ≠ 0 := by positivity
  field_simp


/-! ## 一阶：`B₁`（`eq:ABB1`）

各量的一阶系数按一阶求导规则写出（积、商、`√x` 的导数 `x'/(2√x)`），平衡条件解到二阶。
`B₁` 是 `B` 的一阶系数。 -/

variable (v d e)

/-- 平衡条件的二阶：`(e - g₁)g₁ - g₂Q - a₂ = 0`，`g₂ = -(a₂Q + g₁a₁)/(L + 1)`，解出 `a₂`。 -/
def a₂ : ℝ := ((e - g₁ v d e) * g₁ v d e * (L v d + 1) + g₁ v d e * a₁ v d e * Q v)
  / (L v d + 1 - Q v ^ 2)
def g₂ : ℝ := -(a₂ v d e * Q v + g₁ v d e * a₁ v d e) / (L v d + 1)
/-- `σ₁² = ε²(S₂ + S₃ε + …)` 中的 `S₃`。 -/
def S₃ : ℝ := 2 * a₁ v d e * a₂ v d e + 2 * e * g₂ v d e
/-- `σ₁ = ε(σ + σ'ε)`，`σ' = S₃/(2σ)`。 -/
def σ' : ℝ := S₃ v d e / (2 * σ v d e)
/-- `√(L² - σ₂² + γ²) = W + W'ε`，`-σ₂² = Q² - 1 + 2Qγ`。 -/
def W' : ℝ := Q v * g₁ v d e / W v d
def D₁ : ℝ := (a₁ v d e + σ v d e) * (1 + L v d) - e * Q v
def D₂ : ℝ := (a₂ v d e + σ' v d e) * (1 + L v d) - e * g₁ v d e
/-- `r₊ = ε(r₁ + r₁'ε)`。 -/
def r₁' : ℝ := (D₂ v d e * W v d - D₁ v d e * W' v d e) / W v d ^ 2
/-- `μ = ε(μ₁ + μ₁'ε)`，`μ = (r₊² + e₁²)/(2r₊)`。 -/
def μ₁' : ℝ := r₁' v d e * (1 - e ^ 2 / r₁ v d e ^ 2) / 2
/-- `N = N₀ + N₁ε`，`N = 2σ₁r₊/(r₊² - e₁²)`。 -/
def N₁ : ℝ := 2 * ((σ' v d e * r₁ v d e + σ v d e * r₁' v d e) * (r₁ v d e ^ 2 - e ^ 2)
  - σ v d e * r₁ v d e * (2 * r₁ v d e * r₁' v d e)) / (r₁ v d e ^ 2 - e ^ 2) ^ 2
/-- `√(M_tot² - (1 - N²)Q_tot²)` 的零阶与一阶（`M_tot = 1 + a₁ε`，`Q_tot = Q + eε`）。 -/
def sq₀ : ℝ := Real.sqrt (1 - (1 - N₀ v d e ^ 2) * Q v ^ 2)
def sq₁ : ℝ := (2 * a₁ v d e + 2 * N₀ v d e * N₁ v d e * Q v ^ 2
  - (1 - N₀ v d e ^ 2) * (2 * Q v * e)) / (2 * sq₀ v d e)
/-- `R = (M_tot + √…)/(1 - N²)` 的一阶。 -/
def R₁ : ℝ := ((a₁ v d e + sq₁ v d e) * (1 - N₀ v d e ^ 2)
  + (1 + sq₀ v d e) * (2 * N₀ v d e * N₁ v d e)) / (1 - N₀ v d e ^ 2) ^ 2
/-- `B = Q_tot R N e₁/(μ(M_tot R - Q_tot²))` 的一阶系数。 -/
def B₁ : ℝ :=
  let n₀ := Q v * R₀ v d e * N₀ v d e * e
  let n₁ := (e * R₀ v d e + Q v * R₁ v d e) * N₀ v d e * e + Q v * R₀ v d e * N₁ v d e * e
  let m₀ := μ₁ v d e * (R₀ v d e - Q v ^ 2)
  let m₁ := μ₁' v d e * (R₀ v d e - Q v ^ 2)
    + μ₁ v d e * (a₁ v d e * R₀ v d e + R₁ v d e - 2 * Q v * e)
  (n₁ * m₀ - n₀ * m₁) / m₀ ^ 2

variable {v d e}

theorem LQ_eq : L v d + 1 - Q v ^ 2 =
    d * v * (v + 2) * (d * v + d + v ^ 2 + 2 * v + 2) / (4 * (v + 1) ^ 2 * (d + v + 1)) := by
  ab_nz
  unfold L Q; field_simp; ring

theorem a₂_eq : a₂ v d e =
    -e^2*(d + v)*(v + 1)*(d + v + 1)*(d + v + 2)*(d^2*v^3 + 3*d^2*v^2 + 2*d^2*v + 3*d*v^4 + 12*d*v^3 + 22*d*v^2 + 20*d*v + 8*d + 2*v^5 + 10*v^4 + 24*v^3 + 32*v^2 + 24*v + 8)/(d^3*(d*v + d + v^2 + 2*v + 2)^3) := by
  ab_nz
  unfold a₂
  rw [LQ_eq hv hd he]
  unfold g₁ a₁ Q L
  field_simp
  ring

theorem g₂_eq : g₂ v d e =
    4*e^2*(d + v)*(v + 1)^2*(d + v + 1)^2*(d + v + 2)*(v^2 + 2*v + 2)/(d^3*(d*v + d + v^2 + 2*v + 2)^3) := by
  ab_nz
  unfold g₂
  rw [a₂_eq hv hd he]
  unfold g₁ a₁ Q L
  field_simp
  ring

theorem S₃_eq : S₃ v d e =
    -e^3*v*(d + v)*(v + 1)*(v + 2)*(d + v + 1)*(d + v + 2)*(v^2 + 2*v + 2)*(d^4*v + d^4 + 5*d^3*v^2 + 10*d^3*v + 4*d^3 + 9*d^2*v^3 + 27*d^2*v^2 + 30*d^2*v + 12*d^2 + 7*d*v^4 + 28*d*v^3 + 50*d*v^2 + 44*d*v + 16*d + 2*v^5 + 10*v^4 + 24*v^3 + 32*v^2 + 24*v + 8)/(d^4*(d*v + d + v^2 + 2*v + 2)^4) := by
  ab_nz
  unfold S₃
  rw [a₂_eq hv hd he, g₂_eq hv hd he]
  unfold a₁
  field_simp
  ring

theorem σ'_eq : σ' v d e =
    -e^2*(d + v)*(v + 1)*(d + v + 1)*(d + v + 2)*(v^2 + 2*v + 2)*(d^4*v + d^4 + 5*d^3*v^2 + 10*d^3*v + 4*d^3 + 9*d^2*v^3 + 27*d^2*v^2 + 30*d^2*v + 12*d^2 + 7*d*v^4 + 28*d*v^3 + 50*d*v^2 + 44*d*v + 16*d + 2*v^5 + 10*v^4 + 24*v^3 + 32*v^2 + 24*v + 8)/(d^3*(d*v + d + v^2 + 2*v + 2)^3*(d^2 + 2*d*v + 2*d + v^2 + 2*v + 2)) := by
  ab_nz
  unfold σ'
  rw [S₃_eq hv hd he, σ_eq hv hd he]
  field_simp

theorem W'_eq : W' v d e =
    -2*e*(d + v + 1)^2*(v^2 + 2*v + 2)/(d*(d*v + d + v^2 + 2*v + 2)*(d^2 + 2*d*v + 2*d + v^2 + 2*v + 2)) := by
  ab_nz
  unfold W'
  rw [W_eq hv hd]
  unfold g₁ a₁ Q L
  field_simp
  ring

theorem r₁'_eq : r₁' v d e =
    -2*e^2*(v + 1)*(d + v + 1)*(d + 2*v + 2)*(d*v + d + v^2 + 2*v)*(d*v + v^2 + 2*v + 2)*(d*v + 2*d + v^2 + 2*v + 2)/(d^3*v*(v + 2)*(d*v + d + v^2 + 2*v + 2)*(d^2 + 2*d*v + 2*d + v^2 + 2*v + 2)) := by
  ab_nz
  unfold r₁' D₁ D₂
  rw [σ_eq hv hd he, σ'_eq hv hd he, a₂_eq hv hd he, W_eq hv hd, W'_eq hv hd he]
  unfold g₁ a₁ Q L
  field_simp
  ring

theorem μ₁'_eq : μ₁' v d e =
    -e^2*(v + 1)*(d + v + 1)*(d + 2*v + 2)*(d*v + d + v^2 + 2*v)*(d*v + v^2 + 2*v + 2)^2*(d*v + 2*d + v^2 + 2*v + 2)^2/(d^3*v*(v + 2)*(d*v + d + v^2 + 2*v + 2)^3*(d^2 + 2*d*v + 2*d + v^2 + 2*v + 2)) := by
  ab_nz
  unfold μ₁'
  rw [r₁'_eq hv hd he, r₁_eq hv hd he]
  field_simp
  ring

theorem N₁_eq : N₁ v d e =
    -8*e*(v + 1)*(d + v + 1)^3*(v^2 + 2*v + 2)/(d*(d*v + v^2 + 2*v + 2)*(d*v + d + v^2 + 2*v + 2)*(d*v + 2*d + v^2 + 2*v + 2)*(d^2 + 2*d*v + 2*d + v^2 + 2*v + 2)) := by
  ab_nz
  have hden : r₁ v d e ^ 2 - e ^ 2
      = e ^ 2 * (d * v + v ^ 2 + 2 * v + 2) * (d * v + 2 * d + v ^ 2 + 2 * v + 2) / d ^ 2 := by
    rw [r₁_eq hv hd he]; field_simp; ring
  unfold N₁
  rw [hden, σ_eq hv hd he, σ'_eq hv hd he, r₁_eq hv hd he, r₁'_eq hv hd he]
  field_simp
  ring

theorem sq₀_eq : sq₀ v d e =
    d*v*(v + 2)*(d*v + d + v^2 + 2*v + 2)/((v + 1)*(d*v + v^2 + 2*v + 2)*(d*v + 2*d + v^2 + 2*v + 2)) := by
  ab_nz
  unfold sq₀
  rw [show 1 - (1 - N₀ v d e ^ 2) * Q v ^ 2 = (d*v*(v + 2)*(d*v + d + v^2 + 2*v + 2)/((v + 1)*(d*v + v^2 + 2*v + 2)*(d*v + 2*d + v^2 + 2*v + 2))) ^ 2 by
    rw [N₀_eq hv hd he]; unfold Q; field_simp; ring]
  exact Real.sqrt_sq (by positivity)

theorem sq₁_eq : sq₁ v d e =
    e*v*(v + 2)*(v^2 + 2*v + 2)*(d^6*v + d^6 + 6*d^5*v^2 + 12*d^5*v + 6*d^5 + 15*d^4*v^3 + 45*d^4*v^2 + 54*d^4*v + 24*d^4 + 20*d^3*v^4 + 80*d^3*v^3 + 148*d^3*v^2 + 136*d^3*v + 56*d^3 + 15*d^2*v^5 + 75*d^2*v^4 + 180*d^2*v^3 + 240*d^2*v^2 + 180*d^2*v + 60*d^2 + 6*d*v^6 + 36*d*v^5 + 102*d*v^4 + 168*d*v^3 + 168*d*v^2 + 96*d*v + 24*d + v^7 + 7*v^6 + 22*v^5 + 40*v^4 + 44*v^3 + 28*v^2 + 8*v)/(2*d^2*(d*v + v^2 + 2*v + 2)*(d*v + d + v^2 + 2*v + 2)^2*(d*v + 2*d + v^2 + 2*v + 2)) := by
  ab_nz
  unfold sq₁
  rw [sq₀_eq hv hd he, N₀_eq hv hd he, N₁_eq hv hd he]
  unfold a₁ Q
  field_simp
  ring

theorem R₁_eq : R₁ v d e =
    e*(d + v)^2*(d + v + 2)^2*(v^2 + 2*v + 2)*(d*v + v^2 + 2*v + 2)*(d*v + 2*d + v^2 + 2*v + 2)/(8*d^2*(d + v + 1)*(d*v + d + v^2 + 2*v + 2)^2) := by
  ab_nz
  have hN : 1 - N₀ v d e ^ 2 = 4 * (d + v + 1) * (2 * d * v + 2 * d + v ^ 2 + 2 * v + 2)
      * (d * v ^ 2 + 2 * d * v + v ^ 3 + 3 * v ^ 2 + 4 * v + 2)
      / ((d * v + v ^ 2 + 2 * v + 2) * (d * v + 2 * d + v ^ 2 + 2 * v + 2)) ^ 2 := by
    rw [N₀_eq hv hd he]; field_simp; ring
  have _hx : (2 * d * v + 2 * d + v ^ 2 + 2 * v + 2) ≠ 0 := by positivity
  have _hy : (d * v ^ 2 + 2 * d * v + v ^ 3 + 3 * v ^ 2 + 4 * v + 2) ≠ 0 := by positivity
  unfold R₁
  rw [hN, sq₁_eq hv hd he, sq₀_eq hv hd he, N₀_eq hv hd he, N₁_eq hv hd he]
  unfold a₁
  field_simp
  ring

theorem B₁_eq : B₁ v d e =
    -e*(d + v)*(v + 1)^2*(d + v + 2)*(d*v + v^2 + 2*v + 2)^2*(d*v + 2*d + v^2 + 2*v + 2)^2/(2*d^3*(v^2 + 2*v + 2)*(d*v + d + v^2 + 2*v + 2)^3) := by
  ab_nz
  have hRQ : R₀ v d e - Q v ^ 2 = d * v * (v + 2) * (d * v + d + v ^ 2 + 2 * v + 2)
      / (4 * (v + 1) ^ 2 * (d + v + 1)) := by
    rw [R₀_eq hv hd he]; unfold Q; field_simp; ring
  unfold B₁
  simp only
  rw [hRQ, μ₁_eq hv hd he, μ₁'_eq hv hd he, R₀_eq hv hd he, R₁_eq hv hd he, N₀_eq hv hd he,
    N₁_eq hv hd he]
  unfold Q a₁
  field_simp
  ring

/-- `eq:ABB1`（`m₂ = 1`）：`B₁ = e R²(Q² - 1)(R - 1)/(Q(Q² - R)³)`，`R = L + 1`。 -/
theorem B₁_closed : B₁ v d e
    = e * (L v d + 1) ^ 2 * (Q v ^ 2 - 1) * (L v d + 1 - 1) / (Q v * (Q v ^ 2 - (L v d + 1)) ^ 3) := by
  have hQR : Q v ^ 2 - (L v d + 1) = -(d * v * (v + 2) * (d * v + d + v ^ 2 + 2 * v + 2)
      / (4 * (v + 1) ^ 2 * (d + v + 1))) := by
    rw [← LQ_eq hv hd he]; ring
  rw [B₁_eq hv hd he, hQR]
  ab_nz
  unfold L Q
  field_simp
  ring

end ChargedBH.ABExact
