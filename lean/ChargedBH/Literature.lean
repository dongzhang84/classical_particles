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

theorem L9' :
    let c : ℚ := -3; let d : ℚ := 10 / 3; let e : ℚ := -6; let f : ℚ := -1; let k : ℚ := 0
    c ≠ 1 / 2 ∧ d ≠ -1 / 6 ∧ e ≠ 1 + k / 2 ∧ f ≠ -k := by
  norm_num

end ChargedBH
