module

public import Mathlib

/-!
# 数据（由 `lean_gen.py` 生成，勿手改）

系数矩阵取自 `derivations/p1/code/blind_results.json`（阶段 2 的 Maxima ctensor 独立实现，
与我们的 SymPy 结果逐元一致）。行序 `R^A,R^B,R^C,R^D,R^E,R^F,R^X,R^Y,R^Z`；
数据列序 `D^A,D^C,D^E,D^F,E^0,E^C`；未知列序 `H^A,H^D,H^E,H^F,K̇^B,K̇^C,H',K̇'^B,K̇'^C`。
所有矩阵元都是常空间矢量前的系数，作为 `M q : ℚ` 的函数。
-/

@[expose] public section

set_option linter.unusedVariables false
set_option linter.style.longLine false  -- 生成文件，矩阵行较长

namespace ChargedBH


/-- 数据块 `A_D`（9×6），元素是 `M`、`q` 的一次式。 -/
def AD (M q : ℚ) : Fin 9 → Fin 6 → ℚ :=
  ![![((3*M)/2), (-M), (M/2), (M/2), (-(2*q)), (2*q)],
    ![(0), (3*M), (0), (0), (0), (0)],
    ![(0), (-M), (0), (0), (0), (0)],
    ![(3*M), (0), (0), (3*M), (0), (0)],
    ![(0), (-(2*M)), (0), (-(2*M)), (4*q), (-(4*q))],
    ![(-((3*M)/2)), (M), (M/2), (-((5*M)/2)), (-(2*q)), (2*q)],
    ![(q/2), (0), (q/2), (q/2), (-(2*M)), (2*M)],
    ![(0), (-(3*q)), (0), (0), (0), (0)],
    ![(0), (q), (0), (0), (0), (0)]]

/-- 未知块（9×9），元素与 `M`、`q` 无关；保留参数只为统一形式。 -/
def Ufull (M q : ℚ) : Fin 9 → Fin 9 → ℚ :=
  ![![(1), (0), (0), (0), (1), (-1), (0), (0), (0)],
    ![(0), (0), (0), (0), (3/2), (3/2), (0), (0), (0)],
    ![(0), (0), (0), (0), (-(1/2)), (-(1/2)), (0), (0), (0)],
    ![(3/2), (-(3/2)), (0), (-(3/2)), (3), (0), (0), (0), (0)],
    ![(-1), (1), (0), (1), (-1), (1), (0), (0), (0)],
    ![(-(1/2)), (3/2), (0), (3/2), (-1), (0), (0), (0), (0)],
    ![(0), (0), (0), (0), (0), (0), (-2), (-1), (1)],
    ![(0), (0), (0), (0), (0), (0), (0), (3), (3)],
    ![(0), (0), (0), (0), (0), (0), (0), (-1), (-1)]]

/-- 未知块 `U`（9×9，有理数）。 -/
def U : Fin 9 → Fin 9 → ℚ := Ufull 0 0

/-- 正文 §3.3 的左零向量（行序 A…Z）。 -/
def w₁ : Fin 9 → ℚ := ![0, -2/3, 0, 2/3, 1, 0, 0, 0, 0]
def w₂ : Fin 9 → ℚ := ![-1, -2/3, 0, 1, 0, 1, 0, 0, 0]
def w₃ : Fin 9 → ℚ := ![0, 1, 3, 0, 0, 0, 0, 0, 0]
def w₄ : Fin 9 → ℚ := ![0, 0, 0, 0, 0, 0, 0, 1, 3]


/-- 纯规范输入：ξ₀ = t (c·x)（正文附录 A 表 6）。数据部分。 -/
def gd_table5_xi0 (M q : ℚ) : Fin 6 → ℚ := ![(2), (1), (0), (0), (0), (0)]

/-- 同上，未知部分。 -/
def gu_table5_xi0 (M q : ℚ) : Fin 9 → ℚ := ![(0), (0), (0), (0), (-2*M), (0), (q), (0), (q)]

/-- 纯规范输入：ξᵢ = (c·x) xᵢ（正文附录 A 表 6）。数据部分。 -/
def gd_table5_xi_cx_x (M q : ℚ) : Fin 6 → ℚ := ![(0), (0), (2), (2), (0), (0)]

/-- 同上，未知部分。 -/
def gu_table5_xi_cx_x (M q : ℚ) : Fin 9 → ℚ := ![(-2*M), (4*M), (0), (-2*M), (0), (0), (q), (0), (0)]

/-- 纯规范输入：ξᵢ = r² cᵢ（正文附录 A 表 6）。数据部分。 -/
def gd_table5_xi_r2c (M q : ℚ) : Fin 6 → ℚ := ![(0), (0), (4), (0), (0), (0)]

/-- 同上，未知部分。 -/
def gu_table5_xi_r2c (M q : ℚ) : Fin 9 → ℚ := ![(-2*M), (0), (4*M), (-2*M), (0), (0), (q), (0), (0)]

/-- 纯规范输入：χ = t (c·x)（正文附录 A 表 6）。数据部分。 -/
def gd_table5_chi (M q : ℚ) : Fin 6 → ℚ := ![(0), (0), (0), (0), (1), (1)]

/-- 同上，未知部分。 -/
def gu_table5_chi (M q : ℚ) : Fin 9 → ℚ := ![(0), (0), (0), (0), (0), (0), (0), (0), (0)]

/-- 纯规范输入：time generator: covariant zeta_0 = t (c.x), zeta_i=0, raised with eta: zeta^0=-t(c.x)（盲算 B4）。数据部分。 -/
def gd_blind_generator_1 (M q : ℚ) : Fin 6 → ℚ := ![(2*1), (1), (0), (0), (0), (0)]

/-- 同上，未知部分。 -/
def gu_blind_generator_1 (M q : ℚ) : Fin 9 → ℚ := ![(-(4*M*1)), (0), (0), (0), (0), (-(2*M*1)), (1*q), (0), (1*q)]

/-- 纯规范输入：spatial constant translation zeta^i = c^i (degree<=1 polynomial; no electric l=1 vector linear in x exists)（盲算 B4）。数据部分。 -/
def gd_blind_generator_2 (M q : ℚ) : Fin 6 → ℚ := ![(0), (0), (0), (0), (0), (0)]

/-- 同上，未知部分。 -/
def gu_blind_generator_2 (M q : ℚ) : Fin 9 → ℚ := ![(0), (0), (0), (0), (0), (0), (0), (0), (0)]

/-- 纯规范输入：spatial zeta^i = t c^i (linear, time dependent)（盲算 B4）。数据部分。 -/
def gd_blind_generator_3 (M q : ℚ) : Fin 6 → ℚ := ![(0), (0), (0), (0), (0), (0)]

/-- 同上，未知部分。 -/
def gu_blind_generator_3 (M q : ℚ) : Fin 9 → ℚ := ![(0), (0), (0), (0), (0), (0), (0), (0), (0)]

/-- 纯规范输入：spatial quadratic zeta^i = (c.x) x^i（盲算 B4）。数据部分。 -/
def gd_blind_generator_4 (M q : ℚ) : Fin 6 → ℚ := ![(0), (0), (2*1), (2*1), (0), (0)]

/-- 同上，未知部分。 -/
def gu_blind_generator_4 (M q : ℚ) : Fin 9 → ℚ := ![(-(2*M*1)), (0), (4*M*1), (2*M*1), (0), (0), (1*q), (0), (0)]

/-- 纯规范输入：spatial quadratic zeta^i = rb^2 c^i（盲算 B4）。数据部分。 -/
def gd_blind_generator_5 (M q : ℚ) : Fin 6 → ℚ := ![(0), (0), (4*1), (0), (0), (0)]

/-- 同上，未知部分。 -/
def gu_blind_generator_5 (M q : ℚ) : Fin 9 → ℚ := ![(-(2*M*1)), (0), (8*M*1), (-(2*M*1)), (0), (0), (1*q), (0), (0)]

/-- 纯规范输入：electromagnetic gauge chi = t (c.x)（盲算 B4）。数据部分。 -/
def gd_blind_generator_6 (M q : ℚ) : Fin 6 → ℚ := ![(0), (0), (0), (0), (1), (1)]

/-- 同上，未知部分。 -/
def gu_blind_generator_6 (M q : ℚ) : Fin 9 → ℚ := ![(0), (0), (0), (0), (0), (0), (0), (0), (0)]

/-- 纯规范输入：combined: zeta_0=t(c.x) and zeta^i=(c.x)x^i and chi = t(c.x)（盲算 B4）。数据部分。 -/
def gd_blind_generator_7 (M q : ℚ) : Fin 6 → ℚ := ![(2*1), (1), (2*1), (2*1), (1), (1)]

/-- 同上，未知部分。 -/
def gu_blind_generator_7 (M q : ℚ) : Fin 9 → ℚ := ![(-(6*M*1)), (0), (4*M*1), (2*M*1), (0), (-(2*M*1)), (2*1*q), (0), (1*q)]

/-- GW 原印值（附录 C 表 8，乘以 −1/2 后）替换进数据块后的矩阵。 -/
def ADgw (M q : ℚ) : Fin 9 → Fin 6 → ℚ := fun i j =>
  if i = 0 ∧ j = 1 then 0
  else if i = 5 ∧ j = 0 then 0
  else if i = 5 ∧ j = 1 then -3/2 * M
  else if i = 5 ∧ j = 2 then 3/2 * M
  else if i = 5 ∧ j = 3 then -9/2 * M
  else AD M q i j

end ChargedBH
