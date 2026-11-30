module

public import ChargedBH.Defs
public import ChargedBH.Data

/-! # L1–L5 的证明：左零空间、主关系左边、恒等式、纯规范列 -/

@[expose] public section

namespace ChargedBH

theorem L1' : lmul w₁ U = 0 ∧ lmul w₂ U = 0 ∧ lmul w₃ U = 0 ∧ lmul w₄ U = 0 := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> funext j <;> fin_cases j <;>
    simp [lmul, U, Ufull, w₁, w₂, w₃, w₄, Fin.sum_univ_succ] <;> norm_num

theorem L2a' (a b c e : ℚ) (h : a • w₁ + b • w₂ + c • w₃ + e • w₄ = 0) :
    a = 0 ∧ b = 0 ∧ c = 0 ∧ e = 0 := by
  have h0 := congrFun h 0; have h2 := congrFun h 2; have h4 := congrFun h 4
  have h8 := congrFun h 8
  simp [w₁, w₂, w₃, w₄] at h0 h2 h4 h8
  refine ⟨?_, ?_, ?_, ?_⟩ <;> linarith

theorem L2b' (w : Fin 9 → ℚ) (h : lmul w U = 0) :
    w = w 4 • w₁ + (-w 0) • w₂ + (w 2 / 3) • w₃ + (w 8 / 3) • w₄ := by
  have e : ∀ j, (∑ i, w i * U i j) = 0 := fun j => congrFun h j
  have e0 := e 0; have e1 := e 1; have e2 := e 2; have e3 := e 3; have e4 := e 4
  have e5 := e 5; have e6 := e 6; have e7 := e 7; have e8 := e 8
  simp [U, Ufull, Fin.sum_univ_succ] at e0 e1 e2 e3 e4 e5 e6 e7 e8
  funext i; fin_cases i <;> simp [w₁, w₂, w₃, w₄] <;> linarith

theorem L3' (M q : ℚ) : lmul w₁ (AD M q) = ![2 * M, -4 * M, 0, 0, 4 * q, -4 * q] := by
  funext j; fin_cases j <;> simp [lmul, AD, w₁, Fin.sum_univ_succ] <;> ring

theorem L4' (M q : ℚ) :
    lmul w₂ (AD M q) = 0 ∧ lmul w₃ (AD M q) = 0 ∧ lmul w₄ (AD M q) = 0 := by
  refine ⟨?_, ?_, ?_⟩ <;> funext j <;> fin_cases j <;>
    simp [lmul, AD, w₂, w₃, w₄, Fin.sum_univ_succ] <;> ring

theorem L5_table5_xi0' (M q : ℚ) :
    rmul (AD M q) (gd_table5_xi0 M q) + rmul U (gu_table5_xi0 M q) = 0 := by
  funext i
  fin_cases i <;>
    simp [rmul, AD, U, Ufull, gd_table5_xi0, gu_table5_xi0,
      Fin.sum_univ_succ]
    <;> ring

theorem L5_table5_xi_cx_x' (M q : ℚ) :
    rmul (AD M q) (gd_table5_xi_cx_x M q) + rmul U (gu_table5_xi_cx_x M q) = 0 := by
  funext i
  fin_cases i <;>
    simp [rmul, AD, U, Ufull, gd_table5_xi_cx_x, gu_table5_xi_cx_x,
      Fin.sum_univ_succ]
    <;> ring

theorem L5_table5_xi_r2c' (M q : ℚ) :
    rmul (AD M q) (gd_table5_xi_r2c M q) + rmul U (gu_table5_xi_r2c M q) = 0 := by
  funext i
  fin_cases i <;>
    simp [rmul, AD, U, Ufull, gd_table5_xi_r2c, gu_table5_xi_r2c,
      Fin.sum_univ_succ]
    <;> ring

theorem L5_table5_chi' (M q : ℚ) :
    rmul (AD M q) (gd_table5_chi M q) + rmul U (gu_table5_chi M q) = 0 := by
  funext i
  fin_cases i <;>
    simp [rmul, AD, U, Ufull, gd_table5_chi, gu_table5_chi,
      Fin.sum_univ_succ]

theorem L5_blind_generator_1' (M q : ℚ) :
    rmul (AD M q) (gd_blind_generator_1 M q) + rmul U (gu_blind_generator_1 M q) = 0 := by
  funext i
  fin_cases i <;>
    simp [rmul, AD, U, Ufull, gd_blind_generator_1, gu_blind_generator_1,
      Fin.sum_univ_succ]
    <;> ring

theorem L5_blind_generator_2' (M q : ℚ) :
    rmul (AD M q) (gd_blind_generator_2 M q) + rmul U (gu_blind_generator_2 M q) = 0 := by
  funext i
  fin_cases i <;>
    simp [rmul, AD, U, Ufull, gd_blind_generator_2, gu_blind_generator_2,
      Fin.sum_univ_succ]

theorem L5_blind_generator_3' (M q : ℚ) :
    rmul (AD M q) (gd_blind_generator_3 M q) + rmul U (gu_blind_generator_3 M q) = 0 := by
  funext i
  fin_cases i <;>
    simp [rmul, AD, U, Ufull, gd_blind_generator_3, gu_blind_generator_3,
      Fin.sum_univ_succ]

theorem L5_blind_generator_4' (M q : ℚ) :
    rmul (AD M q) (gd_blind_generator_4 M q) + rmul U (gu_blind_generator_4 M q) = 0 := by
  funext i
  fin_cases i <;>
    simp [rmul, AD, U, Ufull, gd_blind_generator_4, gu_blind_generator_4,
      Fin.sum_univ_succ]
    <;> ring

theorem L5_blind_generator_5' (M q : ℚ) :
    rmul (AD M q) (gd_blind_generator_5 M q) + rmul U (gu_blind_generator_5 M q) = 0 := by
  funext i
  fin_cases i <;>
    simp [rmul, AD, U, Ufull, gd_blind_generator_5, gu_blind_generator_5,
      Fin.sum_univ_succ]
    <;> ring

theorem L5_blind_generator_6' (M q : ℚ) :
    rmul (AD M q) (gd_blind_generator_6 M q) + rmul U (gu_blind_generator_6 M q) = 0 := by
  funext i
  fin_cases i <;>
    simp [rmul, AD, U, Ufull, gd_blind_generator_6, gu_blind_generator_6,
      Fin.sum_univ_succ]

theorem L5_blind_generator_7' (M q : ℚ) :
    rmul (AD M q) (gd_blind_generator_7 M q) + rmul U (gu_blind_generator_7 M q) = 0 := by
  funext i
  fin_cases i <;>
    simp [rmul, AD, U, Ufull, gd_blind_generator_7, gu_blind_generator_7,
      Fin.sum_univ_succ]
    <;> ring

end ChargedBH
