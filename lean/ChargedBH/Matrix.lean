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


/-! ## 单极修正只重定义 `M`、`q`（§4.4，节点 `mono`） -/

/-- 数据块对 `(M, q)` 是线性的：`AD (M₁ + M₂) (q₁ + q₂) = AD M₁ q₁ + AD M₂ q₂`。 -/
theorem AD_add (M₁ q₁ M₂ q₂ : ℚ) (i : Fin 9) (j : Fin 6) :
    AD (M₁ + M₂) (q₁ + q₂) i j = AD M₁ q₁ i j + AD M₂ q₂ i j := by
  fin_cases i <;> fin_cases j <;> simp [AD] <;> ring

/-- 单极修正 `δM/r̄`、`δq/r̄` 与零阶外场数据（`D^A = -2a`、`E^0 = E`，其余为零）的交叉项，经 `w₁`
投影为 `w₁·AD(δM, δq)·d₀ = 4(δq E - δM a)`。源项 `s = -𝓠[Ḡ⁽¹⁾, Ḡ⁽¹⁾]` 中对应的部分是它的相反数
（`mono_coeff` 把 `2𝓠[δG, X]` 等同于线性化算子对参数的变分，而数据块正是线性化算子中对 `M`、`q`
线性的部分），即正文的 `w₁s ⊃ -4(δq E - δM a)`：这正是把零阶关系 `-4Ma + 4qE = 0` 中的 `M`、`q`
换成 `M + λδM`、`q + λδq` 的一阶项。 -/
theorem mono_matrix' (δM δq a E : ℚ) :
    ∑ j, lmul w₁ (AD δM δq) j * (![-2 * a, 0, 0, 0, E, 0] : Fin 6 → ℚ) j
      = 4 * (δq * E - δM * a) := by
  rw [L3']
  simp [Fin.sum_univ_succ]
  ring


/-! ## 可解条件是必要条件（§3.1、§3.3，节点 `classify`） -/

/-- 若第 `m` 阶的 `ℓ = 1` 块方程 `A_D d + U u = s` 对某组未知齐次项 `u` 有解，则
`w₁·(A_D d) = w₁·s`：由 `w₁U = 0`（L1），未知项从关系中消去。这就是“可解条件是解存在的必要条件”的
代数部分。 -/
theorem solv_necessary' (M q : ℚ) (d : Fin 6 → ℚ) (u : Fin 9 → ℚ) (s : Fin 9 → ℚ)
    (h : rmul (AD M q) d + rmul U u = s) :
    ∑ j, lmul w₁ (AD M q) j * d j = ∑ i, w₁ i * s i := by
  have hU : ∀ j, lmul w₁ U j = 0 := fun j => by rw [L1'.1]; rfl
  rw [← h]
  simp only [rmul, lmul, Pi.add_apply, mul_add, Finset.sum_add_distrib, Finset.mul_sum] at *
  have h2 : ∑ i, ∑ j, w₁ i * (U i j * u j) = 0 := by
    rw [Finset.sum_comm]
    refine Finset.sum_eq_zero fun j _ => ?_
    have := hU j
    calc ∑ i, w₁ i * (U i j * u j) = (∑ i, w₁ i * U i j) * u j := by
          rw [Finset.sum_mul]; congr 1; funext i; ring
      _ = 0 := by rw [this]; ring
  rw [h2, add_zero, Finset.sum_comm]
  congr 1; funext j; rw [Finset.sum_mul]; congr 1; funext i; ring

end ChargedBH
