module

public import Mathlib

/-!
# Laurent 多项式与它的导数

一个 Laurent 多项式写成 `(指数, 系数)` 的列表。`LP.eval L r = ∑ c rᵏ`，`LP.d` 逐项求导。
`LP.hasDerivAt` 证明 `LP.d L` 给出的确实是 `LP.eval L` 在 `r ≠ 0` 处的导数，所以下面用
`LP.d` 写出的常微分方程就是通常意义下的方程。
-/

@[expose] public noncomputable section

namespace ChargedBH

/-- Laurent 多项式：`(指数, 系数)` 的列表。 -/
abbrev LP := List (ℤ × ℝ)

/-- 在 `r` 处求值。 -/
def LP.eval (L : LP) (r : ℝ) : ℝ := (L.map fun p => p.2 * r ^ p.1).sum

/-- 逐项求导。 -/
def LP.d (L : LP) : LP := L.map fun p => (p.1 - 1, p.2 * p.1)

theorem LP.hasDerivAt (L : LP) {r : ℝ} (hr : r ≠ 0) :
    HasDerivAt (LP.eval L) (LP.eval (LP.d L) r) r := by
  induction L with
  | nil =>
    have e : LP.eval [] = fun _ => (0 : ℝ) := by funext x; simp [LP.eval]
    rw [e]; simpa [LP.eval, LP.d] using hasDerivAt_const r (0 : ℝ)
  | cons p L ih =>
    have h1 : HasDerivAt (fun x : ℝ => p.2 * x ^ p.1) (p.2 * ((p.1 : ℝ) * r ^ (p.1 - 1))) r :=
      (hasDerivAt_zpow p.1 r (Or.inl hr)).const_mul p.2
    have h2 := h1.add ih
    have e1 : LP.eval (p :: L) = fun x => p.2 * x ^ p.1 + LP.eval L x := by
      funext x; simp [LP.eval]
    have e2 : LP.eval (LP.d (p :: L)) r =
        p.2 * ((p.1 : ℝ) * r ^ (p.1 - 1)) + LP.eval (LP.d L) r := by
      simp [LP.eval, LP.d]; ring
    rw [e1, e2]; exact h2

end ChargedBH
