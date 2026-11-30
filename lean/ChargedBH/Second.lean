module

public import ChargedBH.Defs
public import ChargedBH.Data
public import ChargedBH.Motion
public import ChargedBH.Laurent

/-! # 第 5 节的代数验证（S1–S8、S11 的证明） -/

@[expose] public noncomputable section

namespace ChargedBH

/-! ## S1–S3：`eq:ck15` 接到主关系 -/

/-- `eq:ck15` 的左边。 -/
def ck15LHS (M q a₂ E₂ hCd aCd hE hF : ℚ) : ℚ :=
  6 * M * a₂ - 6 * q * E₂ + 6 * M * hCd + 6 * q * aCd - (M ^ 2 - q ^ 2) * (hE + 2 * hF)

theorem S1' (M q a₂ E₂ hCd aCd hE hF c : ℚ) :
    ck15LHS M q (a₂ + M * c) (E₂ + q * c) hCd aCd (hE + 6 * c) hF
      = ck15LHS M q a₂ E₂ hCd aCd hE hF := by
  unfold ck15LHS; ring

theorem S2' (M q a₂ E₂ hCd aCd : ℚ) :
    ck15LHS M q a₂ E₂ hCd aCd 0 0 = 0 ↔ M * a₂ = q * (E₂ - aCd) - M * hCd := by
  unfold ck15LHS
  constructor <;> intro h <;> linarith

theorem S3' (M q a₂ e₂ DC₂ : ℚ) :
    masterLHS M q ![-2 * a₂, DC₂, 0, 0, e₂, 0] = 0 ↔ M * a₂ = q * e₂ - M * DC₂ := by
  have e : masterLHS M q ![-2 * a₂, DC₂, 0, 0, e₂, 0] = -4 * M * a₂ - 4 * M * DC₂ + 4 * q * e₂ := by
    simp [masterLHS, L3', Fin.sum_univ_succ]; ring
  rw [e]; constructor <;> intro h <;> linarith

/-! ## S4、S7：磁宇称 `eq:dip-mag` -/

/-- 磁宇称方程组（`eq:dip-mag`），`h0, h0', h0''` 与 `w, w', w''` 为函数值与导数。 -/
def magODE₁ (r h0 h0'' w' q : ℝ) : ℝ := r ^ 2 * h0'' - 2 * h0 + 4 * q * w'
def magODE₂ (M q r h0 h0' w w' w'' : ℝ) : ℝ :=
  r * (r ^ 2 - 2 * M * r + q ^ 2) * w'' + 2 * (M * r - q ^ 2) * w' - 2 * r * w
    + q * (r * h0' - 2 * h0)

/-- 解（`h0`, `w`）满足磁宇称方程组。 -/
def magSolves (M q : ℝ) (h0 w : LP) : Prop :=
  ∀ r : ℝ, r ≠ 0 →
    magODE₁ r (h0.eval r) (h0.d.d.eval r) (w.d.eval r) q = 0 ∧
    magODE₂ M q r (h0.eval r) (h0.d.eval r) (w.eval r) (w.d.eval r) (w.d.d.eval r) = 0

theorem S4field' (M q B : ℝ) :
    magSolves M q [(1, 2 * q * B)] [(2, B / 2), (0, -3 * q ^ 2 * B / 2)] := by
  intro r hr
  simp [magODE₁, magODE₂, LP.eval, LP.d]
  constructor <;> ring

theorem S4rot' (M q : ℝ) : magSolves M q [(2, 1)] [] := by
  intro r hr
  constructor
  · simp [magODE₁, LP.eval, LP.d]; ring
  · simp only [magODE₂, LP.eval, LP.d, List.map_nil, List.sum_nil, mul_zero, add_zero, sub_self,
      List.map_cons, Int.reduceSub, Int.cast_ofNat, one_mul, zpow_ofNat, pow_one, List.sum_cons,
      zero_add, mul_eq_zero]
    right; ring

theorem S4spin' (M q J : ℝ) (hM : M ≠ 0) :
    magSolves M q [(-1, -2 * J), (-2, q ^ 2 * J / M)] [(-1, q * J / M)] := by
  intro r hr
  simp [magODE₁, magODE₂, LP.eval, LP.d]
  constructor <;> field_simp <;> ring

/-! ## S5、S8：电宇称 `eq:dip-ode` -/

/-- `eq:dip-ode` 的左边：`r²D H'' + 2r(r²−q²) H' − 2(r²−q²) H`，`D = r² − 2Mr + q²`。 -/
def odeH (M q r H H' H'' : ℝ) : ℝ :=
  r ^ 2 * (r ^ 2 - 2 * M * r + q ^ 2) * H'' + 2 * r * (r ^ 2 - q ^ 2) * H' - 2 * (r ^ 2 - q ^ 2) * H

theorem S5a' (M q : ℝ) (r : ℝ) :
    odeH M q r (LP.eval [(1, 1)] r) ((LP.d [(1, 1)]).eval r)
      ((LP.d (LP.d [(1, 1)])).eval r) = 0 := by
  simp [odeH, LP.eval, LP.d]; ring

theorem S5b' (M q r v v' v'' : ℝ) :
    odeH M q r (r * v) (v + r * v') (2 * v' + r * v'')
      = r ^ 2 * (r * (r ^ 2 - 2 * M * r + q ^ 2) * v''
          + 2 * v' * ((r ^ 2 - 2 * M * r + q ^ 2) + r ^ 2 - q ^ 2)) := by
  unfold odeH; ring

theorem S5c' (M q r : ℝ) :
    let D := r ^ 2 - 2 * M * r + q ^ 2
    r * D * (-2 * (2 * r - 2 * M) / D ^ 3) + 2 * (1 / D ^ 2) * (D + r ^ 2 - q ^ 2) = 0 := by
  intro D
  field_simp
  ring

theorem S5d' (M q r : ℝ) (hD : r ^ 2 - 2 * M * r + q ^ 2 ≠ 0) :
    HasDerivAt (fun x => 1 / (x ^ 2 - 2 * M * x + q ^ 2) ^ 2)
      (-2 * (2 * r - 2 * M) / (r ^ 2 - 2 * M * r + q ^ 2) ^ 3) r := by
  have h1 : HasDerivAt (fun x => x ^ 2 - 2 * M * x + q ^ 2) (2 * r - 2 * M) r := by
    have := ((hasDerivAt_pow 2 r).sub ((hasDerivAt_id r).const_mul (2 * M))).add_const (q ^ 2)
    convert this using 1
    · norm_num
    · norm_num
  have h2 := (hasDerivAt_const r (1 : ℝ)).div (h1.pow 2) (pow_ne_zero 2 hD)
  convert h2 using 1
  norm_num
  field_simp

theorem S8' (M : ℝ) (s : ℝ) (hs : s ≠ 0) :
    let H : LP := [(-2, -1 / 3), (-3, -M / 3)]
    odeH M M (s + M) (H.eval s) (H.d.eval s) (H.d.d.eval s) = 0 ∧
    H.eval s = -(s + M) / (3 * s ^ 3) := by
  intro H
  constructor
  · simp [H, odeH, LP.eval, LP.d]; field_simp; ring
  · simp [H, LP.eval]; field_simp; ring

/-! ## S6：电型不变量 -/

/-- 正文 §5.1 的不变量（`κ` 为唯一的幅度）。 -/
def I1 (κ M q r : ℝ) : ℝ := 2 / 3 * κ * (q ^ 2 - M ^ 2) * r
def I2 (κ M q r : ℝ) : ℝ :=
  -(2 / 3) * κ * (5 * M ^ 2 * r - 3 * M * q ^ 2 - 3 * M * r ^ 2 + q ^ 2 * r)
def I3 (κ M q r : ℝ) : ℝ := -(1 / 3) * κ * r ^ 2 * (2 * M ^ 2 - 3 * M * r + q ^ 2)

theorem S6' (κ M q : ℝ) :
    (∀ r, r ≠ 0 → odeH M q r (I1 κ M q r) (2 / 3 * κ * (q ^ 2 - M ^ 2)) 0 = 0) ∧
    (∀ r, I1 κ M M r = 0) ∧
    (∀ r, I2 κ M M r = 2 * κ * M * (r - M) ^ 2) ∧
    (∀ r, I3 κ M M r = κ * M * r ^ 2 * (r - M)) := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> intros <;> simp [odeH, I1, I2, I3] <;> ring

/-! ## S7：`dmag` 的代数部分 -/

/-- Laurent 多项式中 `rᵏ` 的系数。 -/
def LP.coef (L : LP) (k : ℤ) : ℝ := ((L.filter fun p => p.1 = k).map Prod.snd).sum

theorem S7' (M q B J : ℝ) (hM : M ≠ 0) (hq : q ≠ 0) (hJ : J ≠ 0) :
    (∀ p ∈ ([(2, B / 2), (0, -3 * q ^ 2 * B / 2)] : LP), p.1 ≠ -1) ∧
    (let h0 : LP := [(-1, -2 * J), (-2, q ^ 2 * J / M)]
     let w : LP := [(-1, q * J / M)]
     let Jread := -(1 / 2) * h0.coef (-1)
     let μ := w.coef (-1)
     magSolves M q h0 w ∧ Jread = J ∧ 2 * M * μ / (q * Jread) = 2) := by
  refine ⟨?_, ?_⟩
  · intro p hp
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hp
    rcases hp with rfl | rfl <;> norm_num
  · refine ⟨S4spin' M q J hM, ?_, ?_⟩
    · simp [LP.coef]
    · simp [LP.coef]; field_simp

/-! ## S11：质量通量的系数代数 -/

theorem S11' (g₁ k₁ k₂ Mdot src : ℝ) (hADM : (g₁ + k₁) / 2 = Mdot) (hsrc : g₁ + k₁ = src)
    (h0 : src = 0) : Mdot = 0 ∧ ∀ r : ℝ, r * k₂ + g₁ + k₁ - r * k₂ = 2 * Mdot := by
  constructor
  · linarith
  · intro r; linarith

end ChargedBH
