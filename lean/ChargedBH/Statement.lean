module

public import ChargedBH.Matrix
public import ChargedBH.Motion
public import ChargedBH.Literature

/-!
# 形式陈述 L1–L10

论文：D. Zhang, *The Motion of a Small Charged Black Hole in Electrovacuum*。
计划：`docs/verif_plan.md` 第 3 节。本文件只放陈述，证明在 `Matrix.lean`、`Motion.lean`、
`Literature.lean`。数据在 `Data.lean`，由 `lean_gen.py` 生成：系数矩阵与盲算 B4 的七组规范输入
取自阶段 2 的 `blind_results.json`；附录 A 表 5 的四组规范输入、§3.3 的左零向量 `w₁ … w₄`、
附录 C 的文献印值由生成器按论文写入（来源在 `lean_gen.py` 中注明）。

记号：`lmul w B` 是行向量左乘，`rmul B v` 是矩阵乘列向量（见 `Defs.lean`）。
`AD M q` 是数据块（9×6），`U` 是未知块（9×9），行序 `R^A…R^F, R^X, R^Y, R^Z`。
所有矢量都是常空间矢量的系数；各分量独立，所以每条陈述对一个分量写出即可。

这些定理只检验给定矩阵之后的代数，不检验矩阵本身的计算（见阶段 2），也不检验文中的分析论证。
-/

@[expose] public section

namespace ChargedBH

/-! ## L1、L2：未知块的左零空间（§3.3） -/

/-- L1：`w₁ … w₄` 都是 `U` 的左零向量。 -/
theorem L1 : lmul w₁ U = 0 ∧ lmul w₂ U = 0 ∧ lmul w₃ U = 0 ∧ lmul w₄ U = 0 := L1'

/-- L2(a)：`w₁ … w₄` 线性无关。 -/
theorem L2a (a b c e : ℚ) (h : a • w₁ + b • w₂ + c • w₃ + e • w₄ = 0) :
    a = 0 ∧ b = 0 ∧ c = 0 ∧ e = 0 := L2a' a b c e h

/-- L2(b)：`U` 的任一左零向量都是 `w₁ … w₄` 的组合，系数由它的分量 `w_E, w_A, w_C, w_Z` 给出。
与 L1、L2(a) 合起来：左零空间恰为四维，即 `rank U = 5`。 -/
theorem L2b (w : Fin 9 → ℚ) (h : lmul w U = 0) :
    w = w 4 • w₁ + (-w 0) • w₂ + (w 2 / 3) • w₃ + (w 8 / 3) • w₄ := L2b' w h

/-! ## L3、L4：数据块上的作用（`eq:master` 的左边） -/

/-- L3：`w₁ A_D = (2M, −4M, 0, 0, 4q, −4q)`，即主关系左边为 `2M D^A − 4M D^C + 4q (E⁰ − E^C)`。 -/
theorem L3 (M q : ℚ) : lmul w₁ (AD M q) = ![2 * M, -4 * M, 0, 0, 4 * q, -4 * q] := L3' M q

/-- L4：`w₂, w₃, w₄` 作用在数据块上为零，它们给出的关系是恒等式（Maxwell 行无额外约束）。 -/
theorem L4 (M q : ℚ) :
    lmul w₂ (AD M q) = 0 ∧ lmul w₃ (AD M q) = 0 ∧ lmul w₄ (AD M q) = 0 := L4' M q

/-! ## L5：纯规范输入在零空间中（§3.4，附录 A 表 5；盲算 B4 的七组）

共 11 条。盲算第 2、3 组（`ζⁱ = cⁱ`、`ζⁱ = t cⁱ`）在这个 ℓ=1 块中的输入全为零，
对应的两条是平凡恒等式；其余 9 条提供非零输入的检验。 -/

/-- L5：纯规范输入 `table5_xi0` 满足 `A_D d + U u = 0`。 -/
theorem L5_table5_xi0 (M q : ℚ) :
    rmul (AD M q) (gd_table5_xi0 M q) + rmul U (gu_table5_xi0 M q) = 0 :=
  L5_table5_xi0' M q

/-- L5：纯规范输入 `table5_xi_cx_x` 满足 `A_D d + U u = 0`。 -/
theorem L5_table5_xi_cx_x (M q : ℚ) :
    rmul (AD M q) (gd_table5_xi_cx_x M q) + rmul U (gu_table5_xi_cx_x M q) = 0 :=
  L5_table5_xi_cx_x' M q

/-- L5：纯规范输入 `table5_xi_r2c` 满足 `A_D d + U u = 0`。 -/
theorem L5_table5_xi_r2c (M q : ℚ) :
    rmul (AD M q) (gd_table5_xi_r2c M q) + rmul U (gu_table5_xi_r2c M q) = 0 :=
  L5_table5_xi_r2c' M q

/-- L5：纯规范输入 `table5_chi` 满足 `A_D d + U u = 0`。 -/
theorem L5_table5_chi (M q : ℚ) :
    rmul (AD M q) (gd_table5_chi M q) + rmul U (gu_table5_chi M q) = 0 :=
  L5_table5_chi' M q

/-- L5：纯规范输入 `blind_generator_1` 满足 `A_D d + U u = 0`。 -/
theorem L5_blind_generator_1 (M q : ℚ) :
    rmul (AD M q) (gd_blind_generator_1 M q) + rmul U (gu_blind_generator_1 M q) = 0 :=
  L5_blind_generator_1' M q

/-- L5：纯规范输入 `blind_generator_2` 满足 `A_D d + U u = 0`。 -/
theorem L5_blind_generator_2 (M q : ℚ) :
    rmul (AD M q) (gd_blind_generator_2 M q) + rmul U (gu_blind_generator_2 M q) = 0 :=
  L5_blind_generator_2' M q

/-- L5：纯规范输入 `blind_generator_3` 满足 `A_D d + U u = 0`。 -/
theorem L5_blind_generator_3 (M q : ℚ) :
    rmul (AD M q) (gd_blind_generator_3 M q) + rmul U (gu_blind_generator_3 M q) = 0 :=
  L5_blind_generator_3' M q

/-- L5：纯规范输入 `blind_generator_4` 满足 `A_D d + U u = 0`。 -/
theorem L5_blind_generator_4 (M q : ℚ) :
    rmul (AD M q) (gd_blind_generator_4 M q) + rmul U (gu_blind_generator_4 M q) = 0 :=
  L5_blind_generator_4' M q

/-- L5：纯规范输入 `blind_generator_5` 满足 `A_D d + U u = 0`。 -/
theorem L5_blind_generator_5 (M q : ℚ) :
    rmul (AD M q) (gd_blind_generator_5 M q) + rmul U (gu_blind_generator_5 M q) = 0 :=
  L5_blind_generator_5' M q

/-- L5：纯规范输入 `blind_generator_6` 满足 `A_D d + U u = 0`。 -/
theorem L5_blind_generator_6 (M q : ℚ) :
    rmul (AD M q) (gd_blind_generator_6 M q) + rmul U (gu_blind_generator_6 M q) = 0 :=
  L5_blind_generator_6' M q

/-- L5：纯规范输入 `blind_generator_7` 满足 `A_D d + U u = 0`。 -/
theorem L5_blind_generator_7 (M q : ℚ) :
    rmul (AD M q) (gd_blind_generator_7 M q) + rmul U (gu_blind_generator_7 M q) = 0 :=
  L5_blind_generator_7' M q

/-! ## L6、L7、L10：零阶运动、源项、一阶运动（§3.3、§4.4、§4.5） -/

/-- L6：取 `d = (−2a, 0, 0, 0, E, 0)`、源为零，主关系等价于零阶 Lorentz 力 `M a = q E`。 -/
theorem L6 (M q a E : ℚ) : masterLHS M q ![-2 * a, 0, 0, 0, E, 0] = 0 ↔ M * a = q * E :=
  L6' M q a E

/-- L7（`eq:w1s`）：在 `M a = q E` 下，`2M D^{A'} + 4q e' = 2q c₀₀ E`，其中
`D^{A'} = 2c₀₀ a − c a`，`e' = ½ c E − ½ c₀₀ E`（`c` 为任意 3×3 矩阵）。 -/
theorem L7 (M q c₀₀ : ℚ) (c : Fin 3 → Fin 3 → ℚ) (a E : Fin 3 → ℚ)
    (h : ∀ i, M * a i = q * E i) (i : Fin 3) :
    2 * M * (2 * c₀₀ * a i - ∑ j, c i j * a j)
      + 4 * q * ((1 / 2) * ∑ j, c i j * E j - (1 / 2) * c₀₀ * E i)
      = 2 * q * c₀₀ * E i := L7' M q c₀₀ c a E h i

/-- L10（`eom1alg`）：把 `eq:DAC`、`eq:e2`、`eq:cconst`、`eq:w1s` 代入主关系
`2M D^A − 4M D^C + 4q e = w₁ s`，在 `M a = q E` 下与 `eq:eom1` 等价。
变量：`hR00 = h^R_00`，`dh00 i = h^R_{00,i}`，`dthi0 i = h^R_{i0,0}`，`fR i = f^R_{i0}`，
`Rt i j = R_{0i0j}`，`Fs i j = F_{ij}`，`dF i k = ∂_k F_{i0}`，`ζ, ζd, ζdd` 为位移及其一、二阶导数。 -/
theorem L10 (M q hR00 : ℚ) (dh00 dthi0 fR a E ζ ζd ζdd : Fin 3 → ℚ)
    (Rt Fs dF : Fin 3 → Fin 3 → ℚ) (h : ∀ i, M * a i = q * E i) (i : Fin 3) :
    (2 * M * (dh00 i - 2 * a i * (∑ j, a j * ζ j) - 2 * ∑ j, Rt i j * ζ j)
      - 4 * M * (dthi0 i + ζdd i)
      + 4 * q * (fR i + (∑ k, ζ k * dF i k) + ∑ j, Fs i j * ζd j)
      = 2 * q * (hR00 - 2 * ∑ j, a j * ζ j) * E i)
    ↔
    (M * ζdd i = -M * (∑ j, Rt i j * ζ j)
      + q * ((∑ k, ζ k * dF i k) + ∑ j, Fs i j * ζd j)
      + q * fR i - (1 / 2) * q * hR00 * E i - M * dthi0 i + (1 / 2) * M * dh00 i) :=
  L10' M q hR00 dh00 dthi0 fR a E ζ ζd ζdd Rt Fs dF h i

/-! ## L8、L9：附录 C 的代数比较 -/

/-- L8（附录 C.1）：换成 GW 原印值后，生成元 `ξ₀ = t (c·x)` 的输入在 `R^A` 行残差为 `M`、
在 `R^F` 行残差为 `M/2`（每单位 `c`），`M ≠ 0` 时不为零；本文矩阵的残差为零（L5）。 -/
theorem L8 (M q : ℚ) :
    (rmul (ADgw M q) (gd_table5_xi0 M q) + rmul U (gu_table5_xi0 M q)) 0 = M ∧
    (rmul (ADgw M q) (gd_table5_xi0 M q) + rmul U (gu_table5_xi0 M q)) 5 = M / 2 := L8' M q

/-- L8（续）：`M ≠ 0` 时上面两行残差不为零，所以 GW 原印值通不过纯规范检验。 -/
theorem L8nz (M q : ℚ) (hM : M ≠ 0) :
    (rmul (ADgw M q) (gd_table5_xi0 M q) + rmul U (gu_table5_xi0 M q)) 0 ≠ 0 ∧
    (rmul (ADgw M q) (gd_table5_xi0 M q) + rmul U (gu_table5_xi0 M q)) 5 ≠ 0 :=
  L8nz' M q hM

/-- L8（表 7 逐项）：`M ≠ 0` 时，GW 原印的五个系数与本文矩阵的对应元素各不相同
（`R^A` 行 `D^C` 列；`R^F` 行 `D^A, D^C, D^E, D^F` 列）。 -/
theorem L8coef (M q : ℚ) (hM : M ≠ 0) :
    ADgw M q 0 1 ≠ AD M q 0 1 ∧ ADgw M q 5 0 ≠ AD M q 5 0 ∧ ADgw M q 5 1 ≠ AD M q 5 1 ∧
    ADgw M q 5 2 ≠ AD M q 5 2 ∧ ADgw M q 5 3 ≠ AD M q 5 3 := L8coef' M q hM

/-- L9（附录 C.2，只此代数比较）：Gralla 2012 印出的 `c = −3, d = 10/3, (e, f, g, k) = (−6, −1, 8, 0)`
不满足由方程定出的 `c = 1/2, d = −1/6, e = 1 + k/2, f = −k`。 -/
theorem L9 :
    let c : ℚ := -3; let d : ℚ := 10 / 3; let e : ℚ := -6; let f : ℚ := -1; let k : ℚ := 0
    c ≠ 1 / 2 ∧ d ≠ -1 / 6 ∧ e ≠ 1 + k / 2 ∧ f ≠ -k := L9'

end ChargedBH
