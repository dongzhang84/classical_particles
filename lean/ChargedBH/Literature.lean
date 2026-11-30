module

public import ChargedBH.Defs
public import ChargedBH.Data

/-! # L8、L9 的证明：附录 C 的两处代数比较 -/

@[expose] public section

namespace ChargedBH

theorem L8' (M q : ℚ) :
    (rmul (ADgw M q) (gd_table5_xi0 M q) + rmul U (gu_table5_xi0 M q)) 0 = M ∧
    (rmul (ADgw M q) (gd_table5_xi0 M q) + rmul U (gu_table5_xi0 M q)) 5 = M / 2 := by
  constructor <;> simp [rmul, ADgw, AD, U, Ufull, gd_table5_xi0, gu_table5_xi0,
    Fin.sum_univ_succ] <;> ring

theorem L8nz' (M q : ℚ) (hM : M ≠ 0) :
    (rmul (ADgw M q) (gd_table5_xi0 M q) + rmul U (gu_table5_xi0 M q)) 0 ≠ 0 ∧
    (rmul (ADgw M q) (gd_table5_xi0 M q) + rmul U (gu_table5_xi0 M q)) 5 ≠ 0 := by
  obtain ⟨h0, h5⟩ := L8' M q
  rw [h0, h5]
  exact ⟨hM, div_ne_zero hM two_ne_zero⟩

theorem L8coef' (M q : ℚ) (hM : M ≠ 0) :
    ADgw M q 0 1 ≠ AD M q 0 1 ∧ ADgw M q 5 0 ≠ AD M q 5 0 ∧ ADgw M q 5 1 ≠ AD M q 5 1 ∧
    ADgw M q 5 2 ≠ AD M q 5 2 ∧ ADgw M q 5 3 ≠ AD M q 5 3 := by
  have g01 : ADgw M q 0 1 = 0 := by simp [ADgw]
  have g50 : ADgw M q 5 0 = 0 := by simp [ADgw]
  have g51 : ADgw M q 5 1 = -3 / 2 * M := by simp [ADgw]
  have g52 : ADgw M q 5 2 = 3 / 2 * M := by simp [ADgw]
  have g53 : ADgw M q 5 3 = -9 / 2 * M := by simp [ADgw]
  have a01 : AD M q 0 1 = -M := by simp [AD]
  have a50 : AD M q 5 0 = -(3 * M / 2) := by simp [AD]
  have a51 : AD M q 5 1 = M := by simp [AD]
  have a52 : AD M q 5 2 = M / 2 := by simp [AD]
  have a53 : AD M q 5 3 = -(5 * M / 2) := by simp [AD]
  rw [g01, g50, g51, g52, g53, a01, a50, a51, a52, a53]
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> intro h <;> apply hM <;> linarith

theorem L9' :
    let c : ℚ := -3; let d : ℚ := 10 / 3; let e : ℚ := -6; let f : ℚ := -1; let k : ℚ := 0
    c ≠ 1 / 2 ∧ d ≠ -1 / 6 ∧ e ≠ 1 + k / 2 ∧ f ≠ -k := by
  norm_num

end ChargedBH
