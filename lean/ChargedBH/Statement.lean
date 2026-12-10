module

public import ChargedBH.Matrix
public import ChargedBH.Motion
public import ChargedBH.Literature
public import ChargedBH.Second
public import ChargedBH.CrossCert
public import ChargedBH.Scaling
public import ChargedBH.Hierarchy
public import ChargedBH.FirstOrder
public import ChargedBH.NearExtremal
public import ChargedBH.ABExact
public import ChargedBH.ABHorizon
public import ChargedBH.GaugeCov
public import ChargedBH.FermiCubic
public import ChargedBH.Jet2
public import ChargedBH.Eom2
public import ChargedBH.Isotropy

/-!
# 形式陈述 L1–L10

论文：D. Zhang, *The Motion of a Small Charged Black Hole in Electrovacuum*。
计划：`docs/charged_bh_motion/verification/verif_plan.md` 第 3 节。
本文件只放陈述，证明在 `Matrix.lean`、`Motion.lean`、
`Literature.lean`。数据在 `Data.lean`，由 `lean_gen.py` 生成：系数矩阵与盲算 B4 的七组规范输入
取自阶段 2 的 `blind_results.json`；附录 A 表 6 的四组规范输入、§3.3 的左零向量 `w₁ … w₄`、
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

/-! ## L5：纯规范输入在零空间中（§3.4，附录 A 表 6；盲算 B4 的七组）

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
`2M D^A − 4M D^C + 4q E^eff = w₁ s`，在 `M a = q E` 下与 `eq:eom1` 等价。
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

/-- L8（表 8 逐项）：`M ≠ 0` 时，GW 原印的五个系数与本文矩阵的对应元素各不相同
（`R^A` 行 `D^C` 列；`R^F` 行 `D^A, D^C, D^E, D^F` 列）。 -/
theorem L8coef (M q : ℚ) (hM : M ≠ 0) :
    ADgw M q 0 1 ≠ AD M q 0 1 ∧ ADgw M q 5 0 ≠ AD M q 5 0 ∧ ADgw M q 5 1 ≠ AD M q 5 1 ∧
    ADgw M q 5 2 ≠ AD M q 5 2 ∧ ADgw M q 5 3 ≠ AD M q 5 3 := L8coef' M q hM

/-- L9（附录 C.2，只此代数比较）：Gralla 2012 印出的 `c = −3, d = 10/3, (e, f, g, k) = (−6, −1, 8, 0)`
不满足由方程定出的 `c = 1/2, d = −1/6, e = 1 + k/2, f = −k`。 -/
theorem L9 :
    let c : ℚ := -3; let d : ℚ := 10 / 3; let e : ℚ := -6; let f : ℚ := -1; let k : ℚ := 0
    c ≠ 1 / 2 ∧ d ≠ -1 / 6 ∧ e ≠ 1 + k / 2 ∧ f ≠ -k := L9'

/-! ## 第 5 节（二阶）：给定条件或方程之后的代数验证（S1–S8、S11、S12）

这些定理都以某个已由计算得到的条件或方程为前提
（见 `docs/charged_bh_motion/verification/verif_plan.md` 阶段 4）：`eq:ck15` 来自
三阶近区计算（阶段 4 第一轮独立复算，限 `q ≠ 0`），`eq:dip-mag`、`eq:dip-ode` 来自完整 RN 背景上的
线性化方程（第一轮独立推出）。它们不证明这些条件或方程本身，也不证明解的完备性、视界正则性或
任何物理结论。导数用 `LP.d` 写出，`LP.hasDerivAt` 证明它就是通常的导数（`r ≠ 0`）。 -/

/-- S1：`eq:ck15` 左边在规范矢量 `ξᵢ = r³(c₁vᵢ + c₂nᵢ n·v)` 下不变：`a₂ → a₂ + Mc`、`E₂ → E₂ + qc`、
`h_E + 2h_F → h_E + 2h_F + 6c`（`c = c₁ + c₂`，这里把平移记在 `h_E` 上）。 -/
theorem S1 (M q a₂ E₂ hCd aCd hE hF c : ℚ) :
    ck15LHS M q (a₂ + M * c) (E₂ + q * c) hCd aCd (hE + 6 * c) hF
      = ck15LHS M q a₂ E₂ hCd aCd hE hF := S1' M q a₂ E₂ hCd aCd hE hF c

/-- S2：`h_E = h_F = 0` 时，`eq:ck15` 等价于 `eq:ck15a2`：`M a₂ = q e₂ − M D^C₂`，
其中 `e₂ = E₂ − ȧ_C`、`D^C₂ = ḣ_C`。 -/
theorem S2 (M q a₂ E₂ hCd aCd : ℚ) :
    ck15LHS M q a₂ E₂ hCd aCd 0 0 = 0 ↔ M * a₂ = q * (E₂ - aCd) - M * hCd :=
  S2' M q a₂ E₂ hCd aCd

/-- S3：`eq:ck15a2` 就是主关系在源为零、数据 `D^A = −2a₂` 下的形式（用 L3）。 -/
theorem S3 (M q a₂ e₂ DC₂ : ℚ) :
    masterLHS M q ![-2 * a₂, DC₂, 0, 0, e₂, 0] = 0 ↔ M * a₂ = q * e₂ - M * DC₂ :=
  S3' M q a₂ e₂ DC₂

/-- S4：磁宇称 `eq:dip-mag` 的三个解：外场解、刚性转动、自旋解（用 `J` 参数化，需 `M ≠ 0`）。 -/
theorem S4field (M q B : ℝ) :
    magSolves M q [(1, 2 * q * B)] [(2, B / 2), (0, -3 * q ^ 2 * B / 2)] := S4field' M q B
theorem S4rot (M q : ℝ) : magSolves M q [(2, 1)] [] := S4rot' M q
theorem S4spin (M q J : ℝ) (hM : M ≠ 0) :
    magSolves M q [(-1, -2 * J), (-2, q ^ 2 * J / M)] [(-1, q * J / M)] := S4spin' M q J hM

/-- S5(a)：`H₀ = r` 满足 `eq:dip-ode`。 -/
theorem S5a (M q r : ℝ) :
    odeH M q r (LP.eval [(1, 1)] r) ((LP.d [(1, 1)]).eval r)
      ((LP.d (LP.d [(1, 1)])).eval r) = 0 := S5a' M q r

/-- S5(b)：令 `H₀ = r v`，`eq:dip-ode` 化为 `r D v'' + 2v'(D + r² − q²) = 0`（乘以 `r²`）。 -/
theorem S5b (M q r v v' v'' : ℝ) :
    odeH M q r (r * v) (v + r * v') (2 * v' + r * v'')
      = r ^ 2 * (r * (r ^ 2 - 2 * M * r + q ^ 2) * v''
          + 2 * v' * ((r ^ 2 - 2 * M * r + q ^ 2) + r ^ 2 - q ^ 2)) := S5b' M q r v v' v''

/-- S5(c)：`v' = 1/D²`、`v'' = −2D'/D³` 满足降阶后的方程。 -/
theorem S5c (M q r : ℝ) :
    let D := r ^ 2 - 2 * M * r + q ^ 2
    r * D * (-2 * (2 * r - 2 * M) / D ^ 3) + 2 * (1 / D ^ 2) * (D + r ^ 2 - q ^ 2) = 0 :=
  S5c' M q r

/-- S5(d)：`−2D'/D³` 确实是 `1/D²` 的导数（`D ≠ 0`）。 -/
theorem S5d (M q r : ℝ) (hD : r ^ 2 - 2 * M * r + q ^ 2 ≠ 0) :
    HasDerivAt (fun x => 1 / (x ^ 2 - 2 * M * x + q ^ 2) ^ 2)
      (-2 * (2 * r - 2 * M) / (r ^ 2 - 2 * M * r + q ^ 2) ^ 3) r := S5d' M q r hD

/-- S6：`I₁` 满足 `eq:dip-ode`；`q = M` 时 `I₁ = 0`，`I₂ = 2κM(r − M)²`，`I₃ = κMr²(r − M)`。
不证明 `I₂`、`I₃` 满足它们各自的方程组（那需要先给出 `a_t = K = 0` 规范中的完整方程组）。 -/
theorem S6 (κ M q : ℝ) :
    (∀ r, r ≠ 0 → odeH M q r (I1 κ M q r) (2 / 3 * κ * (q ^ 2 - M ^ 2)) 0 = 0) ∧
    (∀ r, I1 κ M M r = 0) ∧
    (∀ r, I2 κ M M r = 2 * κ * M * (r - M) ^ 2) ∧
    (∀ r, I3 κ M M r = κ * M * r ^ 2 * (r - M)) := S6' κ M q

/-- S7：外场显式解没有 `1/r` 偶极项。自旋解（S4 中满足 `eq:dip-mag` 的那个解）由 `h₀` 的 `1/r` 系数
读出自旋 `J`（`h₀ → −2J/r`），由 `w` 的 `1/r` 系数读出磁矩 `μ`，按 `μ = g qJ/(2M)` 定义的旋磁比为 `g = 2`。
物理上的 `χ = 0` 还需要解的完备性与视界条件，不在此证明。 -/
theorem S7 (M q B J : ℝ) (hM : M ≠ 0) (hq : q ≠ 0) (hJ : J ≠ 0) :
    (∀ p ∈ ([(2, B / 2), (0, -3 * q ^ 2 * B / 2)] : LP), p.1 ≠ -1) ∧
    (let h0 : LP := [(-1, -2 * J), (-2, q ^ 2 * J / M)]
     let w : LP := [(-1, q * J / M)]
     let Jread := -(1 / 2) * h0.coef (-1)
     let μ := w.coef (-1)
     magSolves M q h0 w ∧ Jread = J ∧ 2 * M * μ / (q * Jread) = 2) := S7' M q B J hM hq hJ

/-- S8：极端情形（`q = M`，用 `s = r − M`）衰减解 `H₀ = −r/[3(r − M)³]` 满足 `eq:dip-ode`。 -/
theorem S8 (M s : ℝ) (hs : s ≠ 0) :
    let H : LP := [(-2, -1 / 3), (-3, -M / 3)]
    odeH M M (s + M) (H.eval s) (H.d.eval s) (H.d.d.eval s) = 0 ∧
    H.eval s = -(s + M) / (3 * s ^ 3) := S8' M s hs

/-- S11：给定通量平均的 `r⁰` 系数 `g₁ + k₁`、ADM 质量变化率 `(g₁ + k₁)/2` 与源为零，则质量不变。 -/
theorem S11 (g₁ k₁ k₂ Mdot src : ℝ) (hADM : (g₁ + k₁) / 2 = Mdot) (hsrc : g₁ + k₁ = src)
    (h0 : src = 0) : Mdot = 0 ∧ ∀ r : ℝ, r * k₂ + g₁ + k₁ - r * k₂ = 2 * Mdot :=
  S11' g₁ k₁ k₂ Mdot src hADM hsrc h0

set_option linter.style.whitespace false in  -- 方程逐字照盲算文件
/-- S12（`cross0`，证书）：盲算第二轮三阶双线性方程组中的五条（不含双线性源变量）线性组合出
`a₂` 的运动条件；方程逐字取自 `blind3_V4_m3_eqs.txt`，见 `CrossCert.lean`。 -/
theorem S12 (M q A_1_2_x A_3_0_x D_1_2_x D_2_1_x D_3_0_x E2_x E_1_2_x E_2_1_x F_1_2_x F_2_1_x
    F_3_0_x a2_x : ℚ)
    (h0 : -(2*A_1_2_x) = 0)
    (h6 : 2*D_1_2_x-2*F_1_2_x = 0)
    (h58 : -(((E_1_2_x+A_1_2_x)*q^2-8*E2_x*q+(-(6*F_1_2_x)-E_1_2_x-6*D_1_2_x-3*A_1_2_x)*M^2
      +(4*F_2_1_x+4*D_2_1_x)*M-2*F_3_0_x-2*D_3_0_x+2*A_3_0_x)/4) = 0)
    (h60 : -(((F_1_2_x-D_1_2_x+2*A_1_2_x)*q^2+4*E2_x*q+6*M*a2_x
      +(3*F_1_2_x+2*E_1_2_x-3*D_1_2_x-2*A_1_2_x)*M^2+(-F_2_1_x-E_2_1_x+D_2_1_x)*M-2*A_3_0_x)/2) = 0)
    (h62 : ((3*F_1_2_x-E_1_2_x+5*D_1_2_x-2*A_1_2_x)*q^2+8*E2_x*q+12*M*a2_x
      +(19*F_1_2_x-3*E_1_2_x+33*D_1_2_x)*M^2+(-(18*F_2_1_x)+2*E_2_1_x-22*D_2_1_x)*M
      +10*F_3_0_x+10*D_3_0_x-6*A_3_0_x)/4 = 0) :
    M * a2_x - q * E2_x + (q^2 - M^2) / 6 * (E_1_2_x + 2 * F_1_2_x) = 0 :=
  S12' M q A_1_2_x A_3_0_x D_1_2_x D_2_1_x D_3_0_x E2_x E_1_2_x E_2_1_x F_1_2_x F_2_1_x F_3_0_x
    a2_x h0 h6 h58 h60 h62


/-! ## 第 2 节：标度对称 `eq:scaling-sym` 与近区分量 `eq:scaled-comp`（坐标 jet 层面）

Mathlib 已有黎曼流形上的 Levi-Civita 联络，但缺少可直接用于洛伦兹时空 Einstein–Maxwell 方程的
整套形式化，这里不在流形上陈述“解映为解”。一点处的度规、逆度规及其一二阶偏导数、
场强及其一阶偏导数作为数组给出（`Scaling.MJet`、`Scaling.FJet`），联络、Ricci、Einstein 张量、
`4πT`、`∇_b F^{ab}` 写成它们的有理式（定义在 `Scaling.lean`，`scaling_defs_check.py` 用同样的式子
验证 RN 满足方程）。从 jet 回到场只需 `∂(c²g) = c²∂g`、`∂(cF) = c∂F`，不在此形式化。 -/

/-- 标度：缩放后的逆度规确是缩放后度规的逆。 -/
theorem scale_inverse (c : ℝ) (hc : c ≠ 0) {n : ℕ} (J : Scaling.MJet n)
    (h : ∀ a b, ∑ d, J.gi a d * J.g d b = if a = b then 1 else 0) (a b : Fin n) :
    ∑ d, (J.scale c).gi a d * (J.scale c).g d b = if a = b then 1 else 0 :=
  Scaling.inv_scale c hc J h a b

/-- 标度：Einstein 张量在 `g → c²g` 下不变（联络、Ricci 张量不变，标量曲率乘 `c⁻²`）。 -/
theorem scale_einstein (c : ℝ) (hc : c ≠ 0) {n : ℕ} (J : Scaling.MJet n) :
    Scaling.ein (J.scale c) = Scaling.ein J :=
  Scaling.ein_scale c hc J

/-- 标度：`4πT_{ab}` 在 `(g, A) → (c²g, cA)` 下不变。 -/
theorem scale_stress (c : ℝ) (hc : c ≠ 0) {n : ℕ} (J : Scaling.MJet n) (K : Scaling.FJet n) :
    Scaling.T4pi (J.scale c) (K.scale c) = Scaling.T4pi J K :=
  Scaling.T4pi_scale c hc J K

/-- 标度：`∇_b F^{ab}` 乘 `c⁻³`。 -/
theorem scale_maxwell (c : ℝ) (hc : c ≠ 0) {n : ℕ} (J : Scaling.MJet n) (K : Scaling.FJet n)
    (a : Fin n) :
    Scaling.maxw (J.scale c) (K.scale c) a = (c ^ 3)⁻¹ * Scaling.maxw J K a :=
  Scaling.maxw_scale c hc J K a

/-- `eq:scaling-sym`：在一点上满足 `G_{ab} - 8πT_{ab} = 0` 与 `∇_b F^{ab} = 0`，则 `(c²g, cA)` 也满足。 -/
theorem scale_solution (c : ℝ) (hc : c ≠ 0) {n : ℕ} (J : Scaling.MJet n) (K : Scaling.FJet n)
    (hE : ∀ a b, Scaling.einEq J K a b = 0) (hM : ∀ a, Scaling.maxw J K a = 0) :
    (∀ a b, Scaling.einEq (J.scale c) (K.scale c) a b = 0) ∧
    (∀ a, Scaling.maxw (J.scale c) (K.scale c) a = 0) :=
  Scaling.solution_scale c hc J K hE hM

/-- `eq:scaled-comp` 的分量缩放：`x = x₀ + λx̄` 下，`ḡ = λ⁻²g`、`Ā = λ⁻¹A` 的分量中坐标变换的 `λ`
因子与场的缩放相消，等于原分量（在对应点处）。坐标映射、场作为函数的复合与 `t₀` 的代入不在此形式化。 -/
theorem scaled_components (l : ℝ) (hl : l ≠ 0) {n : ℕ} (g : Fin n → Fin n → ℝ) (A : Fin n → ℝ)
    (m k : Fin n) :
    l⁻¹ ^ 2 * (∑ μ, ∑ ν, g μ ν * (if μ = m then l else 0) * (if ν = k then l else 0)) = g m k ∧
    l⁻¹ * (∑ μ, A μ * (if μ = m then l else 0)) = A m :=
  Scaling.scaled_comp l hl g A m k


/-- `eq:double-exp` → `eq:double-near`：代入 `α = λr̄`、`β = 1/r̄` 后 `λʲ r^{i-j}`（`r = λr̄`）化为
`λⁱ r̄^{i-j}`，对有限截断的双重和成立。展开本身（假设 (iii) 的联合光滑性给出的、逐有限阶成立的渐近展开）不在此形式化。
这是整数次幂的恒等式：它对 `rb = 0` 也成立（Lean 中 `0` 的整数次幂有约定值），论文的代入
`β = 1/r̄` 只在 `r̄ > 0` 上使用，场系数的取值点对应也不在此形式化。 -/
theorem double_near (l rb : ℝ) (hl : l ≠ 0) (N : ℕ) (G : ℕ → ℕ → ℝ) :
    ∑ i ∈ Finset.range N, ∑ j ∈ Finset.range N, l ^ j * (l * rb) ^ ((i : ℤ) - j) * G i j
      = ∑ i ∈ Finset.range N, ∑ j ∈ Finset.range N, l ^ i * rb ^ ((i : ℤ) - j) * G i j :=
  Scaling.double_near l rb hl N G


/-! ## 第 3 节：逐阶近区方程 `eq:hier` 与 RN 各向同性展开 `eq:RN` -/

/-- `eq:hier`：把 `δ = λG₁ + λ²G₂ + λ³G₃` 代入 `𝓔⁽¹⁾[δ] + 𝓠[δ,δ] + 𝓒[δ,δ,δ]`，`λ`、`λ²`、`λ³` 的系数
即 `eq:hier` 三行，其余为 `λ⁴` 乘 `λ` 的多项式；第三阶的因子 2 来自 `𝓠` 的对称性。展开的存在与
“逐阶系数为零”（渐近展开的唯一性）不在此形式化。 -/
theorem hier {V W : Type*} [AddCommGroup V] [Module ℝ V] [AddCommGroup W] [Module ℝ W]
    (E₁ : V →ₗ[ℝ] W) (Q : V →ₗ[ℝ] V →ₗ[ℝ] W) (C : V →ₗ[ℝ] V →ₗ[ℝ] V →ₗ[ℝ] W)
    (hQ : ∀ a b, Q a b = Q b a) (G₁ G₂ G₃ : V) (l : ℝ) :
    let δ := l • G₁ + l ^ 2 • G₂ + l ^ 3 • G₃
    E₁ δ + Q δ δ + C δ δ δ
      = l • E₁ G₁ + l ^ 2 • (E₁ G₂ + Q G₁ G₁)
        + l ^ 3 • (E₁ G₃ + (2 : ℝ) • Q G₁ G₂ + C G₁ G₁ G₁)
        + l ^ 4 • (l ^ 0 • (Q G₁ G₃ + Q G₂ G₂ + Q G₃ G₁ + C G₁ G₁ G₂ + C G₁ G₂ G₁ + C G₂ G₁ G₁)
          + l ^ 1 • (Q G₂ G₃ + Q G₃ G₂ + C G₁ G₁ G₃ + C G₁ G₂ G₂ + C G₁ G₃ G₁ + C G₂ G₁ G₂
          + C G₂ G₂ G₁ + C G₃ G₁ G₁)
          + l ^ 2 • (Q G₃ G₃ + C G₁ G₂ G₃ + C G₁ G₃ G₂ + C G₂ G₁ G₃ + C G₂ G₂ G₂ + C G₂ G₃ G₁
          + C G₃ G₁ G₂ + C G₃ G₂ G₁)
          + l ^ 3 • (C G₁ G₃ G₃ + C G₂ G₂ G₃ + C G₂ G₃ G₂ + C G₃ G₁ G₃ + C G₃ G₂ G₂ + C G₃ G₃ G₁)
          + l ^ 4 • (C G₂ G₃ G₃ + C G₃ G₂ G₃ + C G₃ G₃ G₂)
          + l ^ 5 • (C G₃ G₃ G₃)) :=
  Hierarchy.hier E₁ Q C hQ G₁ G₂ G₃ l

/-- `eq:RN`：各向同性坐标中 RN 闭式（`x = 1/r̄`，`r = r̄ + M + k/r̄`）与 `eq:RN` 的二阶多项式之差
为 `x³` 乘在 `x = 0` 处正则的有理式。闭式本身是已知解，不在此形式化。 -/
theorem rn_iso (M q x : ℝ) (hψ : 1 + M * x + (M ^ 2 - q ^ 2) / 4 * x ^ 2 ≠ 0) :
    let k := (M ^ 2 - q ^ 2) / 4
    let ψ := 1 + M * x + k * x ^ 2
    (-((1 - k * x ^ 2) / ψ) ^ 2
      = (-1 + 2 * M * x - (2 * M ^ 2 + q ^ 2) * x ^ 2)
        + x ^ 3 * ((2*M^6*x^3 + 14*M^5*x^2 - 3*M^4*q^2*x^3 + 32*M^4*x - 4*M^3*q^2*x^2 + 24*M^3
          + 24*M^2*q^2*x - 10*M*q^4*x^2 + 40*M*q^2 + q^6*x^3 - 8*q^4*x) / (16 * ψ ^ 2))) ∧
    (ψ ^ 2 = (1 + 2 * M * x + (3 * M ^ 2 - q ^ 2) / 2 * x ^ 2)
        + x ^ 3 * ((q - M) * (M + q) * (q ^ 2 * x - M ^ 2 * x - 8 * M) / 16)) ∧
    (-q * x / ψ = (-q * x + M * q * x ^ 2)
        - x ^ 3 * (q * (M ^ 3 * x + 3 * M ^ 2 - M * q ^ 2 * x + q ^ 2) / (4 * ψ))) :=
  Hierarchy.rn_iso M q x hψ


/-- `eq:hier` 的各阶方程（渐近展开的唯一性）：若截断到三阶的近区场使
`𝓔⁽¹⁾[δ] + 𝓠[δ,δ] + 𝓒[δ,δ,δ] = O(λ⁴)`（`λ → 0`），则 `eq:hier` 三行成立。前提 `O(λ⁴)` 由 `𝓔[Ḡ] = 0`
与展开的余项给出（假设 (ii) 与场方程的有理性），不在此形式化。 -/
theorem hier_unique {X : Type*} [NormedAddCommGroup X] [NormedSpace ℝ X]
    (E₁ : X →ₗ[ℝ] X) (Q : X →ₗ[ℝ] X →ₗ[ℝ] X) (C : X →ₗ[ℝ] X →ₗ[ℝ] X →ₗ[ℝ] X)
    (hQ : ∀ a b, Q a b = Q b a) (G₁ G₂ G₃ : X)
    (h : (fun l : ℝ => let δ := l • G₁ + l ^ 2 • G₂ + l ^ 3 • G₃; E₁ δ + Q δ δ + C δ δ δ)
      =O[nhds 0] (fun l : ℝ => l ^ 4)) :
    E₁ G₁ = 0 ∧ E₁ G₂ + Q G₁ G₁ = 0 ∧ E₁ G₃ + (2 : ℝ) • Q G₁ G₂ + C G₁ G₁ G₁ = 0 :=
  Hierarchy.hier_unique E₁ Q C hQ G₁ G₂ G₃ h


/-! ## 第 3、4 节的几步手写代数（`FirstOrder.lean`）：`eq:testbody`、`eq:cconst`、表 1、`eq:Qident`、`eq:Sr0` 的对照 -/

/-- `eq:testbody`：在零阶方程 `M a = q E` 下，零阶项与 `a·ζ`、`h_{ij}aⱼ` 项相消，`ε` 的一次项正是
`eq:testbody` 的右边，其余为 `ε²` 项（显式写出）。 -/
theorem testbody (ε M q h00 : ℝ) (a E ζ ζd f dh dh00 : Fin 3 → ℝ)
    (R dF Fm h : Fin 3 → Fin 3 → ℝ) (hz : ∀ j, M * a j = q * E j) (i : Fin 3) :
    FirstOrder.lorentzRHS ε M q h00 a E ζ ζd f dh dh00 R dF Fm h i
      = ε * (-M * ∑ j, R i j * ζ j + q * (∑ k, ζ k * dF k i + ∑ j, Fm i j * ζd j)
              + q * f i - q * h00 * E i / 2 - M * dh i + M * dh00 i / 2)
        + ε ^ 2 * (q * (FirstOrder.dot a ζ - h00 / 2)
              * (∑ k, ζ k * dF k i + ∑ j, Fm i j * ζd j + f i - ∑ j, h i j * E j)) :=
  FirstOrder.testbody ε M q h00 a E ζ ζd f dh dh00 R dF Fm h hz i

/-- `eq:cconst`：(1) `g₀₀ = -(1 + a·x)²` 在 `x = λ(x̄ + ζ)` 处，`λ` 的一次项中不含 `x̄` 的部分是
`-2a·ζ`；(2) `dxⁱ = λ(dx̄ⁱ + ζ̇ⁱ dt̄)` 使 `δᵢⱼ dxⁱdxʲ / λ²` 中 `dt̄ dx̄ⁱ` 的系数为 `2λζ̇ᵢ`，即
`c_{0i}` 中的 `ζ̇ᵢ`。加上正则场在 `γ` 上的值即得 `eq:cconst`。 -/
theorem cconst (l : ℝ) (a xb ζ X v : Fin 3 → ℝ) (T : ℝ) :
    -(1 + l * (FirstOrder.dot a xb + FirstOrder.dot a ζ)) ^ 2
        = -1 - 2 * l * FirstOrder.dot a xb - 2 * l * FirstOrder.dot a ζ - l ^ 2 * (FirstOrder.dot
a xb + FirstOrder.dot a ζ) ^ 2 ∧
    ∑ k, (X k + l * v k * T) ^ 2
        = ∑ k, X k ^ 2 + 2 * l * T * FirstOrder.dot v X + l ^ 2 * T ^ 2 * FirstOrder.dot v v :=
  FirstOrder.cconst l a xb ζ X v T

/-- 表 1：不带电（`q = 0`）只剩引力自力；`E = 0`（真空背景）时没有耦合项，电磁与引力两部分
相加；把度规扰动写成 `G ĥ`，`G → 0` 时只剩 `q f`。哪些场是尾场、局部项是否消失，属于文中论证。 -/
theorem limits (M q f h00 E dh dh00 G hh00 hdh hdh00 : ℝ) :
    FirstOrder.selfForce M 0 f h00 E dh dh00 = -M * dh + M * dh00 / 2 ∧
    FirstOrder.selfForce M q f h00 0 dh dh00 = q * f + (-M * dh + M * dh00 / 2) ∧
    FirstOrder.selfForce M q f (0 * hh00) E (0 * hdh) (0 * hdh00) = q * f ∧
    FirstOrder.selfForce M q f (G * hh00) E (G * hdh) (G * hdh00)
      = q * f + G * (-q * hh00 * E / 2 - M * hdh + M * hdh00 / 2) :=
  FirstOrder.limits M q f h00 E dh dh00 G hh00 hdh hdh00

/-- `eq:Qident`：`φ*G = G₀ + μ₁X + μ₂G₂ + μ₁μ₂Y`（`X = 𝓛_ξG₀`，`Y = 𝓛_ξG₂`），代入
`𝓔⁽¹⁾ + 𝓠 + 𝓒`，`μ₁μ₂` 的系数是 `𝓔⁽¹⁾[Y] + 2𝓠[X, G₂]`（因子 2 来自 `𝓠` 的对称性），其余项的
`(μ₁, μ₂)` 次数不是 `(1, 1)`（显式写出）。由场方程的微分同胚协变，这个系数等于 `𝓛_ξ 𝓔⁽¹⁾[G₂] = 0`，
从而得 `eq:Qident`；协变性本身不在此形式化。 -/
theorem qident_coeff {V W : Type*} [AddCommGroup V] [Module ℝ V] [AddCommGroup W] [Module ℝ W]
    (E₁ : V →ₗ[ℝ] W) (Q : V →ₗ[ℝ] V →ₗ[ℝ] W) (C : V →ₗ[ℝ] V →ₗ[ℝ] V →ₗ[ℝ] W)
    (hQ : ∀ a b, Q a b = Q b a) (X G₂ Y : V) (μ₁ μ₂ : ℝ) :
    let δ := μ₁ • X + μ₂ • G₂ + (μ₁ * μ₂) • Y
    E₁ δ + Q δ δ + C δ δ δ
      = μ₁ • E₁ X + μ₂ • E₁ G₂ + μ₁ ^ 2 • Q X X + μ₂ ^ 2 • Q G₂ G₂
        + (μ₁ * μ₂) • (E₁ Y + (2 : ℝ) • Q X G₂)
        + ((μ₁ ^ 2 * μ₂) • (Q X Y + Q Y X) + (μ₁ * μ₂ ^ 2) • (Q G₂ Y + Q Y G₂)
           + (μ₁ ^ 2 * μ₂ ^ 2) • Q Y Y + C δ δ δ) :=
  FirstOrder.qident_coeff E₁ Q C hQ X G₂ Y μ₁ μ₂

/-- `eq:Qident` 本身：若 `μ₁μ₂` 系数为零（来自协变性与 `𝓔⁽¹⁾[G₂] = 0`），则 `2𝓠[X, G₂] = -𝓔⁽¹⁾[Y]`。 -/
theorem qident {V W : Type*} [AddCommGroup V] [Module ℝ V] [AddCommGroup W] [Module ℝ W]
    (E₁ : V →ₗ[ℝ] W) (Q : V →ₗ[ℝ] V →ₗ[ℝ] W) (X G₂ Y : V)
    (h : E₁ Y + (2 : ℝ) • Q X G₂ = 0) : (2 : ℝ) • Q X G₂ = -E₁ Y :=
  FirstOrder.qident E₁ Q X G₂ Y h

/-- `eq:Sr0` 的度规空间分量 `h_{ij} = q(-4E_{(i}n_{j)} + δᵢⱼ E·n)` 写成调和基 `eq:harm`
`X^D·n nᵢnⱼ + X^E_{(i}nⱼ₎ + X^F·n δᵢⱼ` 时，`X^D = 0`、`X^E = -4qE`、`X^F = qE`，
故 `X^D + X^F = qE`，与近区一阶解的 `H^D + H^F = qE` 相同；`h₀₀`、`a₀` 的系数 `5qE`、
`-(M + q²/2M)E` 分别就是 `H^A`、`H'`。近区一侧的数值（已独立重算）作为输入。 -/
theorem sr0_harm (M q : ℝ) (E n : Fin 3 → ℝ) (HA HD HF HP : Fin 3 → ℝ)
    (hA : HA = fun k => 5 * q * E k) (hDF : ∀ k, HD k + HF k = q * E k)
    (hP : HP = fun k => -(M + q ^ 2 / (2 * M)) * E k) (i j : Fin 3) :
    let XD : Fin 3 → ℝ := 0
    let XE : Fin 3 → ℝ := fun k => -4 * q * E k
    let XF : Fin 3 → ℝ := fun k => q * E k
    (q * (-4 * ((E i * n j + E j * n i) / 2) + (if i = j then 1 else 0) * FirstOrder.dot E n)
        = FirstOrder.dot XD n * n i * n j + (XE i * n j + XE j * n i) / 2
          + FirstOrder.dot XF n * (if i = j then 1 else 0)) ∧
    (∀ k, XD k + XF k = HD k + HF k) ∧
    5 * q * FirstOrder.dot E n = FirstOrder.dot HA n ∧
    -(M + q ^ 2 / (2 * M)) * FirstOrder.dot E n = FirstOrder.dot HP n :=
  FirstOrder.sr0_harm M q E n HA HD HF HP hA hDF hP i j


/-! ## 第 6 节：近极端的检验体拉氏量 `eq:r2L`（`NearExtremal.lean`）

`L = -μ√(f - U²v²) - e e₂/r`，`e₂ = m(1 + η)`，`e = μ(1 - δ)`，`r = ρ + m`，`U = 1 + m/ρ`。四条定理给出
`L` 在 `η = δ = v² = 0` 处的值与三个一阶偏导数，合起来即 `eq:r2L`。拉氏量的形式是出发点，
二阶余项不在此估计。 -/

theorem r2L_zero (μ m ρ : ℝ) (hm : 0 < m) (hρ : 0 < ρ) : NearExtremal.lag μ m ρ 0 0 0 = -μ :=
  NearExtremal.lag_zero μ m ρ hm hρ

theorem r2L_kinetic (μ m ρ : ℝ) (hm : 0 < m) (hρ : 0 < ρ) :
    HasDerivAt (fun w => NearExtremal.lag μ m ρ 0 0 w) (μ / 2 * (1 + m / ρ) ^ 3) 0 :=
  NearExtremal.lag_dw μ m ρ hm hρ

theorem r2L_delta (μ m ρ : ℝ) (hm : 0 < m) (hρ : 0 < ρ) :
    HasDerivAt (fun δ => NearExtremal.lag μ m ρ 0 δ 0) (μ * m / (ρ + m)) 0 :=
  NearExtremal.lag_dδ μ m ρ hm hρ

theorem r2L_eta (μ m ρ : ℝ) (hm : 0 < m) (hρ : 0 < ρ) :
    HasDerivAt (fun η => NearExtremal.lag μ m ρ η 0 0) (-(μ * m * (m + ρ)) / (ρ * (ρ + m))) 0 :=
  NearExtremal.lag_dη μ m ρ hm hρ


/-! ## 第 6 节：AB 解的检验体极限（`ABExact.lean`） -/

/-- `eq:Bexp` 的零阶 `B = 1`：在 `ab_closed2.py` 的有理参数化下（`v, d > 0`，覆盖 `Q > 1`、`L` 大于零力
半径），由平衡条件的一阶解与各量的首项（平方根用 `Real.sqrt`）算出的 `B₀` 等于 1，即检验体极限回到
Bonnor 条件。AB 解本身、不变量的定义与级数首项的读出不在此形式化。 -/
theorem bonnor_limit (v d e : ℝ) (hv : 0 < v) (hd : 0 < d) (he : 0 < e) :
    ABExact.B₀ v d e = 1 :=
  ABExact.bonnor_limit hv hd he


/-- `eq:ABB1`（取 `m₂ = 1`，`e₂ = Q > 1`）：`B` 的一阶系数为 `B₁ = e R²(Q² - 1)(R - 1)/(Q(Q² - R)³)`，
`R = L + 1`。各量的一阶系数按积、商与 `√x` 的一阶求导规则写成定义（见 `ABExact.lean`），平衡条件
`eq:AB` 解到二阶。Lean 检验的是由这些定义导出的有理恒等式；求导规则及其应用（这些定义确是 AB 解各量
关于 `ε` 的导数）、AB 解与不变量的定义都没有形式化。 -/
theorem ab_B1 (v d e : ℝ) (hv : 0 < v) (hd : 0 < d) (he : 0 < e) :
    ABExact.B₁ v d e = e * (ABExact.L v d + 1) ^ 2 * (ABExact.Q v ^ 2 - 1) * (ABExact.L v d + 1 - 1)
      / (ABExact.Q v * (ABExact.Q v ^ 2 - (ABExact.L v d + 1)) ^ 3) :=
  ABExact.B₁_closed hv hd he


/-- AB 解：小黑洞视界上的表面引力为常数。给定棒上 `κ₁(c)` 的公式（由 AB 度规函数取极限，前提），
在平衡条件 `eq:AB` 与 `σ₁² = m₁² - e₁² + 2e₁γ` 下，`κ₁(c) = κ₁(0)` 对一切 `c` 成立（精确，不是逐阶）。
证明用 SymPy 求出的多项式证书，见 `ABHorizon.lean`。 -/
theorem ab_kappa_const (m₁ m₂ e₁ e₂ l σ₁ c : ℝ) (hK : l + m₁ + m₂ ≠ 0)
    (hσ : σ₁ ^ 2 = m₁ ^ 2 - e₁ ^ 2 + 2 * e₁ * ABHorizon.γ m₁ m₂ e₁ e₂ l)
    (hbal : m₁ * m₂ = (e₁ - ABHorizon.γ m₁ m₂ e₁ e₂ l) * (e₂ + ABHorizon.γ m₁ m₂ e₁ e₂ l))
    (hDc : ABHorizon.D m₁ m₂ e₁ e₂ l σ₁ c ≠ 0) (hD0 : ABHorizon.D m₁ m₂ e₁ e₂ l σ₁ 0 ≠ 0) :
    ABHorizon.κ₁ m₁ m₂ e₁ e₂ l σ₁ c = ABHorizon.κ₁ m₁ m₂ e₁ e₂ l σ₁ 0 :=
  ABHorizon.kappa_const m₁ m₂ e₁ e₂ l σ₁ c hK hσ hbal hDc hD0

/-- AB 解：棒中点的 `σ₁/κ₁` 即正文的 `r₊² = D²/(ℓ² - σ₂² + γ²)`。 -/
theorem ab_rplus (m₁ m₂ e₁ e₂ l σ₁ : ℝ) (hσ : σ₁ ≠ 0)
    (hD : ABHorizon.D m₁ m₂ e₁ e₂ l σ₁ 0 ≠ 0) :
    σ₁ / ABHorizon.κ₁ m₁ m₂ e₁ e₂ l σ₁ 0 = ABHorizon.D m₁ m₂ e₁ e₂ l σ₁ 0 ^ 2
      / (l ^ 2 - (m₂ ^ 2 - e₂ ^ 2 - 2 * e₂ * ABHorizon.γ m₁ m₂ e₁ e₂ l)
        + ABHorizon.γ m₁ m₂ e₁ e₂ l ^ 2) :=
  ABHorizon.rplus_sq m₁ m₂ e₁ e₂ l σ₁ hσ hD


/-- `eq:Sr0` 的磁型部分与近区一阶解磁宇称部分的系数对照（`W = 2q`、`U = M`）。 -/
theorem sr0_mag (M q W U : ℝ) (B n : Fin 3 → ℝ) (hW : W = 2 * q) (hU : U = M) (i : Fin 3) :
    2 * q * FirstOrder.cross B n i = W * FirstOrder.cross B n i ∧
    M * FirstOrder.cross B n i = U * FirstOrder.cross B n i :=
  FirstOrder.sr0_mag M q W U B n hW hU i


/-- `eq:gauge1` 中势的李导数：`(𝓛_ξA)_a = (ξ·F)_a + ∂_a(ξ·A)`（坐标 jet 层面）。规范变换本身是定义。 -/
theorem lie_A {n : ℕ} (ξ A : Fin n → ℝ) (dξ dA : Fin n → Fin n → ℝ) (a : Fin n) :
    ∑ b, (ξ b * dA b a + A b * dξ a b)
      = ∑ b, ξ b * (dA b a - dA a b) + ∑ b, (A b * dξ a b + ξ b * dA a b) :=
  FirstOrder.lie_A ξ A dξ dA a


/-! ## 第 4 节：近区二阶的远区数据 `eq:DAC`、`eq:e2`（`FirstOrder.lean`） -/

/-- `ḡ₀₀ = g₀₀(x) + λh₀₀(x)` 在 `x = λ(x̄ + ζ)` 处：`λ²` 项中对 `x̄` 线性的系数是 `D^A`
（`eq:DAC`），这里写成 `dh i - 2aᵢ(a·ζ) - Σⱼ(Rᵢⱼ + Rⱼᵢ)ζʲ`，`R` 对称时即 `-2R_{0i0j}ζʲ`。
`g₀₀ = -(1 + a·x)² - R_{0i0j}xⁱxʲ`（`eq:fermiacc`），`h₀₀(x) = h₀ + dh·x`；`ḡ₀₀` 中来自 `ζ̇` 的项
（`2λζ̇ʲg₀ⱼ`、`λ²ζ̇²`）不含 `x̄`，不影响 `D^A`。 -/
theorem data_DA (l h0 : ℝ) (a xb ζ dh : Fin 3 → ℝ) (R : Fin 3 → Fin 3 → ℝ) :
    -(1 + l * (FirstOrder.dot a xb + FirstOrder.dot a ζ)) ^ 2
        - l ^ 2 * ∑ i, ∑ j, R i j * (xb i + ζ i) * (xb j + ζ j)
        + l * h0 + l ^ 2 * ∑ i, dh i * (xb i + ζ i)
      = -1 + l * (-2 * FirstOrder.dot a xb - 2 * FirstOrder.dot a ζ + h0)
        + l ^ 2 * (∑ i, (dh i - 2 * a i * FirstOrder.dot a ζ - ∑ j, (R i j + R j i) * ζ j) * xb i)
        + l ^ 2 * (-(FirstOrder.dot a xb) ^ 2 - ∑ i, ∑ j, R i j * xb i * xb j)
        + l ^ 2 * (-(FirstOrder.dot a ζ) ^ 2 - ∑ i, ∑ j, R i j * ζ i * ζ j + FirstOrder.dot dh ζ) :=
  FirstOrder.data_DA l h0 a xb ζ dh R

/-- 张量变换：`ḡ_{i0̄} = λ⁻²Σⱼ(λδᵢʲ)(λg_{j0} + λ²Σₖζ̇ᵏg_{jk}) = g_{i0} + λΣₖζ̇ᵏg_{ik}`。 -/
theorem pullback_i0 (l : ℝ) (hl : l ≠ 0) (gj0 ζd : Fin 3 → ℝ) (gs : Fin 3 → Fin 3 → ℝ)
    (i : Fin 3) :
    (l ^ 2)⁻¹ * ∑ j, (if j = i then l else 0) * (l * gj0 j + ∑ k, l ^ 2 * ζd k * gs j k)
      = gj0 i + l * ∑ k, ζd k * gs i k :=
  FirstOrder.pullback_i0 l hl gj0 ζd gs i

/-- `eq:DAC` 的 `D^C`：代入 `g_{j0} = λ(h_{j0} + λt̄ḣ_{j0})`（一阶正则场在 `t₀ + λt̄` 处）、
`g_{jk} = δⱼₖ + λh_{jk}`、`ζ̇(t₀ + λt̄) = ζ̇ + λt̄ζ̈`，`λ²t̄` 的系数是 `ḣ_{i0} + ζ̈ᵢ`。 -/
theorem data_DC (l tb : ℝ) (h hd ζd ζdd : Fin 3 → ℝ) (hs : Fin 3 → Fin 3 → ℝ) (i : Fin 3) :
    l * (h i + l * tb * hd i)
        + l * ∑ k, (ζd k + l * tb * ζdd k) * ((if i = k then 1 else 0) + l * hs i k)
      = l * (h i + ζd i) + l ^ 2 * tb * (hd i + ζdd i) + l ^ 2 * ∑ k, ζd k * hs i k
        + l ^ 3 * tb * ∑ k, ζdd k * hs i k :=
  FirstOrder.data_DC l tb h hd ζd ζdd hs i

/-- 场强的张量变换：`F̄_{i0̄} = λ⁻¹Σⱼ(λδᵢʲ)(λF_{j0} + λ²Σₖζ̇ᵏF_{jk}) = λF_{i0} + λ²Σₖ F_{ik}ζ̇ᵏ`。
`F̄` 与规范无关，所以下面的 `e` 不依赖背景势在 `O(x²)` 上的规范选取。 -/
theorem pullback_F (l : ℝ) (hl : l ≠ 0) (Fj0 ζd : Fin 3 → ℝ) (Fs : Fin 3 → Fin 3 → ℝ)
    (i : Fin 3) :
    l⁻¹ * ∑ j, (if j = i then l else 0) * (l * Fj0 j + ∑ k, l ^ 2 * ζd k * Fs j k)
      = l * Fj0 i + l ^ 2 * ∑ k, Fs i k * ζd k :=
  FirstOrder.pullback_F l hl Fj0 ζd Fs i

/-- `eq:e2`：`F_{j0}(x) = Eⱼ + xᵏ∂ₖF_{j0} + λf_{j0}`（背景场的 Taylor 展开加一阶正则场）在
`x = λ(x̄ + ζ)` 处代入 `pullback_F`，`λ²` 项中不含 `x̄` 的部分是
`E^eff = f_{i0} + ζᵏ∂ₖF_{i0} + F_{ij}ζ̇ʲ`
（正文记号 $E^{\rm eff}$，旧记号 `e`，定理名沿用 `data_e`）。
近区的均匀电场就是 `F̄_{i0}` 的这一项，按 `eq:block-input` 它等于
`E⁰ - E^C`，即论文所说的两半之和。 -/
theorem data_e (l : ℝ) (E f xb ζ ζd : Fin 3 → ℝ) (dF Fs : Fin 3 → Fin 3 → ℝ) (i : Fin 3) :
    l * (E i + l * ∑ k, (xb k + ζ k) * dF k i + l * f i) + l ^ 2 * ∑ k, Fs i k * ζd k
      = l * E i + l ^ 2 * ∑ k, xb k * dF k i
        + l ^ 2 * (f i + ∑ k, ζ k * dF k i + ∑ k, Fs i k * ζd k) :=
  FirstOrder.data_e l E f xb ζ ζd dF Fs i


/-! ## §4.6：一阶运动方程的规范协变（`GaugeCov.lean`） -/

/-- 规范协变：规范模式满足 `eq:eom1` 的齐次方程。背景（加速 Fermi 坐标在 `γ` 上）：`g = η`；
`∂ᵢg₀₀ = -2aᵢ`，其余一阶导数为零；`∂ᵢ∂ₜg₀₀ = -2ȧᵢ`，`∂ᵢ∂ₖg₀₀ = -2aᵢaₖ - 2R_{0i0k}`，
`∂ₜ∂_ρg_{i0} = 0`（`g₀ᵢ = O(x²)`）；`F_{i0} = Eᵢ`、`F_{ij}`，`∂ₜF_{i0} = Ėᵢ`，`∂ₖF_{i0} = dE i k`。
空间指标 `i : Fin 3` 对应四维指标 `i.succ`。 -/
theorem gauge_cov (M q : ℝ) (a ad E Ed : Fin 3 → ℝ) (R dE Fs : Fin 3 → Fin 3 → ℝ)
    (ξ : Fin 4 → ℝ) (dξ : Fin 4 → Fin 4 → ℝ) (ddξ : Fin 4 → Fin 4 → Fin 4 → ℝ)
    (g : Fin 4 → Fin 4 → ℝ) (dg : Fin 4 → Fin 4 → Fin 4 → ℝ)
    (ddg : Fin 4 → Fin 4 → Fin 4 → Fin 4 → ℝ) (F : Fin 4 → Fin 4 → ℝ)
    (dF : Fin 4 → Fin 4 → Fin 4 → ℝ)
    (hz : ∀ i, M * a i = q * E i) (hzd : ∀ i, M * ad i = q * Ed i)
    (hsym : ∀ σ ν ρ, ddξ σ ν ρ = ddξ ν σ ρ)
    (hg00 : g 0 0 = -1) (hg0i : ∀ i : Fin 3, g 0 i.succ = 0) (hgi0 : ∀ i : Fin 3, g i.succ 0 = 0)
    (hgij : ∀ i j : Fin 3, g i.succ j.succ = if i = j then 1 else 0)
    (hdg0 : ∀ μ ν, dg 0 μ ν = 0) (hdgk00 : ∀ k : Fin 3, dg k.succ 0 0 = -2 * a k)
    (hdgk0j : ∀ k j : Fin 3, dg k.succ 0 j.succ = 0) (hdgkj : ∀ (k j : Fin 3) ν, dg k.succ
      j.succ ν = 0)
    (hddg1' : ∀ i : Fin 3, ddg i.succ 0 0 0 = -2 * ad i)
    (hddg2 : ∀ i k : Fin 3, ddg i.succ k.succ 0 0 = -2 * a i * a k - 2 * R i k)
    (hddg3 : ∀ (ρ : Fin 4) (i : Fin 3), ddg 0 ρ i.succ 0 = 0)
    (hF00 : F 0 0 = 0) (hFi0 : ∀ i : Fin 3, F i.succ 0 = E i)
    (hFij : ∀ i j : Fin 3, F i.succ j.succ = Fs i j)
    (hdF0 : ∀ i : Fin 3, dF 0 i.succ 0 = Ed i)
    (hdFk : ∀ i k : Fin 3, dF k.succ i.succ 0 = dE i k)
    (i : Fin 3) :
    GaugeCov.eomRes M q E R dE Fs (fun j => -ξ j.succ) (fun j => -dξ 0 j.succ) (fun j => -ddξ 0
        0 j.succ)
      (fun j => GaugeCov.LF ξ dξ F dF j.succ 0) (fun j => GaugeCov.dLg ξ dξ ddξ g dg ddg 0 j.succ 0)
      (fun j => GaugeCov.dLg ξ dξ ddξ g dg ddg j.succ 0 0) (GaugeCov.Lg ξ dξ g dg 0 0) i = 0 :=
  GaugeCov.gauge_cov M q a ad E Ed R dE Fs ξ dξ ddξ g dg ddg F dF hz hzd hsym hg00 hg0i hgi0
      hgij hdg0 hdgk00 hdgk0j hdgkj hddg1' hddg2 hddg3 hF00 hFi0 hFij hdF0 hdFk i

/-- 系数由规范协变定出：换成 `c` 以后，同一个规范模式的残差是 `(c + ½) q Eᵢ (𝓛_ξg)₀₀`，而在 Fermi
背景上 `(𝓛_ξg)₀₀ = -2a·ξ - 2∂ₜξ⁰` 对一般的 `ξ` 不为零。所以 `qEᵢ ≠ 0` 时只有 `c = -½` 协变
（如 `c = -⅓` 不协变）。 -/
theorem gauge_cov_coeff (c M q : ℝ) (a E : Fin 3 → ℝ) (R dE Fs : Fin 3 → Fin 3 → ℝ)
    (ξ : Fin 4 → ℝ) (dξ : Fin 4 → Fin 4 → ℝ) (ddξ : Fin 4 → Fin 4 → Fin 4 → ℝ)
    (g : Fin 4 → Fin 4 → ℝ) (dg : Fin 4 → Fin 4 → Fin 4 → ℝ)
    (ddg : Fin 4 → Fin 4 → Fin 4 → Fin 4 → ℝ) (F : Fin 4 → Fin 4 → ℝ)
    (dF : Fin 4 → Fin 4 → Fin 4 → ℝ)
    (hg00 : g 0 0 = -1) (hg0i : ∀ i : Fin 3, g 0 i.succ = 0) (hgi0 : ∀ i : Fin 3, g i.succ 0 = 0)
    (hdg0 : ∀ μ ν, dg 0 μ ν = 0) (hdgk00 : ∀ k : Fin 3, dg k.succ 0 0 = -2 * a k)
    (i : Fin 3) :
    GaugeCov.eomResC c M q E R dE Fs (fun j => -ξ j.succ) (fun j => -dξ 0 j.succ)
        (fun j => -ddξ 0 0 j.succ) (fun j => GaugeCov.LF ξ dξ F dF j.succ 0)
        (fun j => GaugeCov.dLg ξ dξ ddξ g dg ddg 0 j.succ 0) (fun j => GaugeCov.dLg ξ dξ ddξ g
          dg ddg j.succ 0 0)
        (GaugeCov.Lg ξ dξ g dg 0 0) i
      = GaugeCov.eomRes M q E R dE Fs (fun j => -ξ j.succ) (fun j => -dξ 0 j.succ)
          (fun j => -ddξ 0 0 j.succ) (fun j => GaugeCov.LF ξ dξ F dF j.succ 0)
          (fun j => GaugeCov.dLg ξ dξ ddξ g dg ddg 0 j.succ 0) (fun j => GaugeCov.dLg ξ dξ ddξ
            g dg ddg j.succ 0 0)
          (GaugeCov.Lg ξ dξ g dg 0 0) i
        + (c + 1 / 2) * q * E i * (GaugeCov.Lg ξ dξ g dg 0 0) ∧
    GaugeCov.Lg ξ dξ g dg 0 0 = -2 * (a 0 * ξ 1 + a 1 * ξ 2 + a 2 * ξ 3) - 2 * dξ 0 0 :=
  GaugeCov.gauge_cov_coeff c M q a E R dE Fs ξ dξ ddξ g dg ddg F dF hg00 hg0i hgi0 hdg0 hdgk00 i

/-- 式 `eq:ck2C`：两种正则场定义之差 `δj = -𝓛_ξh^H`、`δA = -𝓛_ξA^H` 进入二阶扰动 Lorentz 方程
`½∂ᵢδj₀₀ - ∂₀δj₀ᵢ - ½a₀ᵢδj₀₀ + (q/M)δF_{i0}`（在 `γ` 上），结果只依赖 `ξ` 在 `γ` 上的值 `Zᵏ = ξᵏ`
与 `Ż = ∂ₜξ`，所有更高的导数都消去：
`δE_{ik}Zᵏ + a₁ᵢŻ⁰ - a₀ᵢ(a₁·Z) - (q/M)[ZᵏG_{ik} + F^H_{ik}Żᵏ]`。
一阶 H 场（P 规范，在 `γ` 附近）：`h^H₀₀ = -2a₁·x - δE_{kl}xᵏxˡ`，`h^H` 的其余分量为 `O(x²)`（且不依赖
时间到所需阶），`A^H₀ = f·x + ½G_{kl}xᵏxˡ`，`A^Hᵢ` 对 `x` 线性、不依赖时间（`Ab k i = ∂ₖA^Hᵢ`），
`Ma₁ = qf`。`ξ` 的各阶导数任意。 -/
theorem gralla_diff (M q : ℝ) (hM : M ≠ 0) (a0 a1 a1d f fd : Fin 3 → ℝ)
    (dE G Ab : Fin 3 → Fin 3 → ℝ)
    (ξ : Fin 4 → ℝ) (dξ : Fin 4 → Fin 4 → ℝ) (ddξ : Fin 4 → Fin 4 → Fin 4 → ℝ)
    (h : Fin 4 → Fin 4 → ℝ) (dh : Fin 4 → Fin 4 → Fin 4 → ℝ)
    (ddh : Fin 4 → Fin 4 → Fin 4 → Fin 4 → ℝ)
    (A : Fin 4 → ℝ) (dA : Fin 4 → Fin 4 → ℝ) (ddA : Fin 4 → Fin 4 → Fin 4 → ℝ)
    (hz : ∀ k, M * a1 k = q * f k) (hzd : ∀ k, M * a1d k = q * fd k)
    (hh : ∀ μ ν, h μ ν = 0)
    (hdh0 : ∀ μ ν, dh 0 μ ν = 0) (hdhk00 : ∀ k : Fin 3, dh k.succ 0 0 = -2 * a1 k)
    (hdhk0j : ∀ k j : Fin 3, dh k.succ 0 j.succ = 0)
    (hdhkj : ∀ (k j : Fin 3) ν, dh k.succ j.succ ν = 0)
    (hddh1 : ∀ i : Fin 3, ddh i.succ 0 0 0 = -2 * a1d i)
    (hddh2 : ∀ i k : Fin 3, ddh i.succ k.succ 0 0 = -2 * dE i k)
    (hddh3 : ∀ (ρ : Fin 4) (i : Fin 3), ddh 0 ρ 0 i.succ = 0)
    (hA : ∀ ν, A ν = 0) (hdA0 : ∀ ν, dA 0 ν = 0) (hdAk0 : ∀ k : Fin 3, dA k.succ 0 = f k)
    (hdAkj : ∀ k j : Fin 3, dA k.succ j.succ = Ab k j)
    (hddA1 : ∀ i : Fin 3, ddA i.succ 0 0 = fd i)
    (hddA2 : ∀ i k : Fin 3, ddA i.succ k.succ 0 = G i k)
    (hddA3 : ∀ (ρ : Fin 4) (i : Fin 3), ddA 0 ρ i.succ = 0)
    (i : Fin 3) :
    -(1 / 2) * GaugeCov.dLg ξ dξ ddξ h dh ddh i.succ 0 0 + GaugeCov.dLg ξ dξ ddξ h dh ddh 0 0 i.succ
        + (1 / 2) * a0 i * GaugeCov.Lg ξ dξ h dh 0 0
        - q / M * (GaugeCov.dLA ξ dξ ddξ A dA ddA i.succ 0 - GaugeCov.dLA ξ dξ ddξ A dA ddA 0
            i.succ)
      = ∑ k, dE i k * ξ k.succ + a1 i * dξ 0 0 - a0 i * ∑ k, a1 k * ξ k.succ
        - q / M * (∑ k, ξ k.succ * G i k + ∑ k, (Ab i k - Ab k i) * dξ 0 k.succ) :=
  GaugeCov.gralla_diff M q hM a0 a1 a1d f fd dE G Ab ξ dξ ddξ h dh ddh A dA ddA hz hzd hh hdh0
      hdhk00 hdhk0j hdhkj hddh1 hddh2 hddh3 hA hdA0 hdAk0 hdAkj hddA1 hddA2 hddA3 i

/-! ## §5.3：`g₀₀` 在加速 Fermi 坐标中的三阶系数（`FermiCubic.lean`） -/

/-- 一致性：由 Fermi 度规的 jet 算出的 `R_{0i0j}` 正是 `eq:fermiacc` 中的 `E = R_{0i0j}`。 -/
theorem fermi_riem_E (a ad : Fin 3 → ℝ) (E : Fin 3 → Fin 3 → ℝ) (W : Fin 3 → Fin 3 → Fin 3 → ℝ)
    (S : Fin 3 → Fin 3 → Fin 3 → Fin 3 → ℝ) (i j : Fin 3) :
    FermiCubic.Riem (FermiCubic.jdg a) (FermiCubic.jddg a ad E W S) 0 i.succ 0 j.succ = E i j :=
  FermiCubic.riem_E a ad E W S i j

/-- `eq:g00cubic`：`∇_{(k}R_{|0|i|0|j)} = 3T_{ijk} - ⁴⁄₃(aₖE_{ij} + aᵢE_{jk} + aⱼE_{ki})`，即
`g₀₀ ⊃ -⅓∇ₖR_{0i0j}xⁱxʲxᵏ - ⁴⁄₃(a·x)R_{0i0j}xⁱxʲ`。三阶导数中 Fermi 形式不确定的分量 `D` 任意。 -/
theorem g00_cubic (a ad : Fin 3 → ℝ) (E : Fin 3 → Fin 3 → ℝ)
    (W Wd T : Fin 3 → Fin 3 → Fin 3 → ℝ) (S : Fin 3 → Fin 3 → Fin 3 → Fin 3 → ℝ)
    (D : Fin 4 → Fin 4 → Fin 4 → Fin 4 → Fin 4 → ℝ)
    (hE : ∀ k l, E k l = E l k)
    (hT1 : ∀ k l m, T k l m = T l k m) (hT2 : ∀ k l m, T k l m = T k m l)
    (hWa : ∀ j i k, Wd j i k = -Wd j k i) (hWc : ∀ j i k, Wd j i k + Wd i k j + Wd k j i = 0)
    (hS1 : ∀ i k j l, S i k j l = -S k i j l) (hS2 : ∀ i k j l, S i k j l = -S i k l j)
    (hS3 : ∀ i k j l, S i k j l = S j l i k)
    (hS4 : ∀ i k j l, S i k j l + S i j l k + S i l k j = 0) (i j k : Fin 3) :
    (FermiCubic.nablaR (FermiCubic.jdg a) (FermiCubic.jddg a ad E W S) (FermiCubic.jdddg Wd T D)
        k.succ 0 i.succ 0 j.succ
      + FermiCubic.nablaR (FermiCubic.jdg a) (FermiCubic.jddg a ad E W S)
          (FermiCubic.jdddg Wd T D) i.succ 0 j.succ 0 k.succ
      + FermiCubic.nablaR (FermiCubic.jdg a) (FermiCubic.jddg a ad E W S)
          (FermiCubic.jdddg Wd T D) j.succ 0 k.succ 0 i.succ) / 3
      = 3 * T i j k - 4 / 3 * (a k * E i j + a i * E j k + a j * E k i) :=
  FermiCubic.g00_cubic a ad E W Wd T S D hE hT1 hT2 hWa hWc hS1 hS2 hS3 hS4 i j k

/-! ## §5.3：模 `λ³` 的截断代数（`Jet2.lean`，二阶运动方程形式化的第 1 步） -/

/-- 常数项为零的元素幂零：`u³ = 0`。 -/
theorem jet2_cube_zero (u : J2) (h : u.c0 = 0) : u * u * u = 0 := J2.cube_zero u h

/-- 逆度规所用的倒数：`(1 + u)(1 - u + u²) = 1`。 -/
theorem jet2_inv (u : J2) (h : u.c0 = 0) : (1 + u) * (1 - u + u * u) = 1 := J2.inv_one_add u h

/-- 归一化因子所用的平方根：`(1 + u/2 - u²/8)² = 1 + u`。 -/
theorem jet2_sqrt (u : J2) (h : u.c0 = 0) :
    (1 + J2.smul (1 / 2) u - J2.smul (1 / 8) (u * u))
        * (1 + J2.smul (1 / 2) u - J2.smul (1 / 8) (u * u)) = 1 + u :=
  J2.sqrt_one_add u h

/-- 平方根唯一（常数项为 `1` 的一支）。 -/
theorem jet2_sqrt_unique (u s : J2) (h : u.c0 = 0) (hs0 : s.c0 = 1) (hs : s * s = 1 + u) :
    s = 1 + J2.smul (1 / 2) u - J2.smul (1 / 8) (u * u) :=
  J2.sqrt_unique u s h hs0 hs

/-! ## §5.3：二阶运动方程的显式形式（`Eom2.lean`） -/

/-- `eq:eom2x`–`eq:Nhh`：坐标时 Lorentz 力方程在度规 `g + λh + λ²j`、场强 `F + λf + λ²k` 中沿
`xⁱ = λZ⁽¹⁾ⁱ + λ²Z⁽²⁾ⁱ` 展开（在 `ℝ[λ]/(λ³)` 中计算，背景取加速 Fermi 坐标），`λ²` 系数等于
`Z̈⁽²⁾ᵢ - [𝒦ᵢ[Z⁽²⁾] + 𝒫ᵢ[j, k] + 𝒩^{ZZ}ᵢ + 𝒩^{Zh}ᵢ + 𝒩^{hh}ᵢ]`。`g₀₀` 的三阶项以 `T` 写出，
`nzz_nabla` 与 `g00_cubic` 把它化为正文的 `∇R` 形式。前提：`aₖ = (q/M)Eₖ`（`qM = q/M`），`T` 对称，
`R_{0jik}` 的 Riemann 对称性。扰动按对称或反对称读取，背景中 Fermi 形式不确定的三阶分量任意。 -/
theorem eom2x (P : Eom2.Fields) (tr : Eom2.Traj) (qM : ℝ) (ha : ∀ k, P.a k = qM * P.E k)
    (hT1 : ∀ k l m, P.T k l m = P.T l k m) (hT2 : ∀ k l m, P.T k l m = P.T k m l)
    (hWa : ∀ j i k, P.W j i k = -P.W j k i) (hWc : ∀ j i k, P.W j i k + P.W i k j + P.W k j i = 0)
    (i : Fin 3) : (Eom2.resid P tr qM i).c2 = tr.Z2dd i - Eom2.rhs P tr qM i :=
  Eom2.eom2x P tr qM ha hT1 hT2 hWa hWc i

/-- 同一展开的 `λ⁰` 阶：零阶方程下为零。 -/
theorem eom2x_c0 (P : Eom2.Fields) (tr : Eom2.Traj) (qM : ℝ) (ha : ∀ k, P.a k = qM * P.E k)
    (i : Fin 3) : (Eom2.resid P tr qM i).c0 = 0 :=
  Eom2.eom2x_c0 P tr qM ha i

/-- 同一展开的 `λ¹` 阶：正是一阶方程 `eq:eom1`。 -/
theorem eom2x_c1 (P : Eom2.Fields) (tr : Eom2.Traj) (qM : ℝ) (ha : ∀ k, P.a k = qM * P.E k)
    (i : Fin 3) :
    (Eom2.resid P tr qM i).c1 = tr.Z1dd i - (Eom2.Kop P qM tr.Z1 tr.Z1d i
      + Eom2.Pop P qM (Eom2.hS P) (Eom2.dhS P) (Eom2.fA P) i) :=
  Eom2.eom2x_c1 P tr qM ha i

/-- `eq:NZZ` 中 `g₀₀` 三阶项的两种写法一致：`T` 由 `eq:g00cubic` 给出时，
`-(3/2)T_{ijk}ZʲZᵏ + ½aᵢR_{0j0k}ZʲZᵏ` 等于正文的四项。 -/
theorem nzz_nabla (a Z : Fin 3 → ℝ) (R : Fin 3 → Fin 3 → ℝ) (Dn T : Fin 3 → Fin 3 → Fin 3 → ℝ)
    (hR : ∀ i j, R i j = R j i) (hD : ∀ k i j, Dn k i j = Dn k j i)
    (hT : ∀ i j k, 9 * T i j k = Dn k i j + Dn i j k + Dn j k i
      + 4 * (a k * R i j + a i * R j k + a j * R k i)) (i : Fin 3) :
    -(3 / 2) * ∑ j, ∑ k, T i j k * Z j * Z k + a i / 2 * ∑ j, ∑ k, R j k * Z j * Z k
      = -(1 / 3) * ∑ j, ∑ k, Dn k i j * Z j * Z k - 1 / 6 * ∑ j, ∑ k, Dn i j k * Z j * Z k
        - 4 / 3 * (∑ j, a j * Z j) * ∑ j, R i j * Z j - a i / 6 * ∑ j, ∑ k, R j k * Z j * Z k :=
  Eom2.nzz_nabla a Z R Dn T hR hD hT i

/-- `Gi`（`η - ηDη + ηDηDη`）确实是截断度规的逆：`Σₛ Gi^{ms}G_{sn} = δ^m_n`。 -/
theorem eom2x_inverse (P : Eom2.Fields) (tr : Eom2.Traj) (m n : Fin 4) :
    Eom2.s4 (fun s => Eom2.Gi P tr m s * Eom2.G P tr s n) = J2.const (if m = n then 1 else 0) :=
  Eom2.Gi_inv P tr m n

/-- 归一化因子确实是平方根：`sq² = -G_{αβ}ẋ^αẋ^β`。 -/
theorem eom2x_sqrt (P : Eom2.Fields) (tr : Eom2.Traj) :
    Eom2.sq P tr * Eom2.sq P tr = Eom2.norm P tr :=
  Eom2.sq_sq P tr

/-! ## §3.2：`ℓ = 1` 电宇称结构的完备性（`Isotropy.lean`） -/

/-- `eq:harm` 标量部分：系数张量在无穷小转动下不变时，`|n| = 1` 下只有 `V·n` 一种结构。 -/
theorem harm_scalar (A : Fin 3 → Fin 3 → ℝ) (A3 : Fin 3 → Fin 3 → Fin 3 → Fin 3 → ℝ)
    (hA : ∀ a k l, ∑ m, (Isotropy.eps a k m * A m l + Isotropy.eps a l m * A k m) = 0)
    (hA3 : ∀ a k l m p, ∑ q, (Isotropy.eps a k q * Isotropy.rd3 A3 q l m p
      + Isotropy.eps a l q * Isotropy.rd3 A3 k q m p + Isotropy.eps a m q * Isotropy.rd3 A3 k l q p
      + Isotropy.eps a p q * Isotropy.rd3 A3 k l m q) = 0) :
    ∃ α : ℝ, ∀ V n : Fin 3 → ℝ, n 0 ^ 2 + n 1 ^ 2 + n 2 ^ 2 = 1 →
      ∑ k, ∑ l, A k l * V k * n l
          + ∑ k, ∑ l, ∑ m, ∑ p, Isotropy.rd3 A3 k l m p * V k * n l * n m * n p
        = α * ∑ k, V k * n k :=
  Isotropy.harm_scalar A A3 hA hA3

/-- `eq:harm` 矢量部分：只有 `(V·n)nᵢ` 与 `Vᵢ` 两种结构。 -/
theorem harm_vector (C0 : Fin 3 → Fin 3 → ℝ) (C2 : Fin 3 → Fin 3 → Fin 3 → Fin 3 → ℝ)
    (hC0 : ∀ a i k, ∑ q, (Isotropy.eps a i q * C0 q k + Isotropy.eps a k q * C0 i q) = 0)
    (hC2 : ∀ a i k l m, ∑ q, (Isotropy.eps a i q * Isotropy.rdv C2 q k l m
      + Isotropy.eps a k q * Isotropy.rdv C2 i q l m + Isotropy.eps a l q * Isotropy.rdv C2 i k q m
      + Isotropy.eps a m q * Isotropy.rdv C2 i k l q) = 0) :
    ∃ β γ : ℝ, ∀ V n : Fin 3 → ℝ, n 0 ^ 2 + n 1 ^ 2 + n 2 ^ 2 = 1 → ∀ i,
      ∑ k, C0 i k * V k + ∑ k, ∑ l, ∑ m, Isotropy.rdv C2 i k l m * V k * n l * n m
        = β * (∑ k, V k * n k) * n i + γ * V i :=
  Isotropy.harm_vector C0 C2 hC0 hC2

/-- `eq:harm` 对称张量部分：只有 `(V·n)nᵢnⱼ`、`Vᵢnⱼ + Vⱼnᵢ`、`(V·n)δᵢⱼ` 三种结构。
`eq:block-output` 的形式由同样的分类给出。 -/
theorem harm_tensor (D1 : Fin 3 → Fin 3 → Fin 3 → Fin 3 → ℝ)
    (D3 : Fin 3 → Fin 3 → Fin 3 → Fin 3 → Fin 3 → Fin 3 → ℝ)
    (hD1 : ∀ a i j k l, ∑ q, (Isotropy.eps a i q * Isotropy.rdD1 D1 q j k l
      + Isotropy.eps a j q * Isotropy.rdD1 D1 i q k l
      + Isotropy.eps a k q * Isotropy.rdD1 D1 i j q l
      + Isotropy.eps a l q * Isotropy.rdD1 D1 i j k q) = 0)
    (hD3 : ∀ a i j k l m p, ∑ q, (Isotropy.eps a i q * Isotropy.rdD3 D3 q j k l m p
      + Isotropy.eps a j q * Isotropy.rdD3 D3 i q k l m p
      + Isotropy.eps a k q * Isotropy.rdD3 D3 i j q l m p
      + Isotropy.eps a l q * Isotropy.rdD3 D3 i j k q m p
      + Isotropy.eps a m q * Isotropy.rdD3 D3 i j k l q p
      + Isotropy.eps a p q * Isotropy.rdD3 D3 i j k l m q) = 0) :
    ∃ d e f : ℝ, ∀ V n : Fin 3 → ℝ, n 0 ^ 2 + n 1 ^ 2 + n 2 ^ 2 = 1 → ∀ i j,
      ∑ k, ∑ l, Isotropy.rdD1 D1 i j k l * V k * n l
          + ∑ k, ∑ l, ∑ m, ∑ p, Isotropy.rdD3 D3 i j k l m p * V k * n l * n m * n p
        = d * (∑ k, V k * n k) * n i * n j + e * (V i * n j + V j * n i)
          + f * (∑ k, V k * n k) * (if i = j then 1 else 0) :=
  Isotropy.harm_tensor D1 D3 hD1 hD3

/-! ## §6.1：棒上 `κ₁` 的公式由 AB 的度规函数得到（`ABHorizon.lean`） -/

/-- AB 原文式 (5)、(7)：离开棒时 `H/(ρ²f)` 约去零因子后等于有理式 `kapRatio`（前提是同一点的两组
坐标给出同一个 `ρ²`）。 -/
theorem ab_kappa_ratio (x1 c1 x2 c2 s1 s2 g D : ℝ)
    (hρ : (x1 ^ 2 - s1 ^ 2) * (1 - c1 ^ 2) = (x2 ^ 2 - s2 ^ 2) * (1 - c2 ^ 2))
    (h1 : x1 ^ 2 - s1 ^ 2 ≠ 0) (h2 : x2 ^ 2 - s2 ^ 2 ≠ 0) (hc : 1 - c1 ^ 2 ≠ 0) (hD : D ≠ 0)
    (hf1 : x1 ^ 2 - s1 ^ 2 * c1 ^ 2 ≠ 0) (hf2 : x2 ^ 2 - s2 ^ 2 * c2 ^ 2 ≠ 0) :
    ((x1 ^ 2 - s1 ^ 2 + g ^ 2 * (1 - c2 ^ 2)) * (x2 ^ 2 - s2 ^ 2 + g ^ 2 * (1 - c1 ^ 2)) / D ^ 2)
        / ((x1 ^ 2 - s1 ^ 2) * (1 - c1 ^ 2)
          * (D ^ 2 / ((x1 ^ 2 - s1 ^ 2 * c1 ^ 2) * (x2 ^ 2 - s2 ^ 2 * c2 ^ 2))))
      = ABHorizon.kapRatio x1 c1 x2 c2 s1 s2 g D :=
  ABHorizon.ab_kappa_ratio x1 c1 x2 c2 s1 s2 g D hρ h1 h2 hc hD hf1 hf2

/-- `kapRatio` 在棒上（`x₁ = σ₁`，`cosθ₂ = -1`）的值正是正文所用的 `κ₁²`。 -/
theorem ab_kappa_rod (c x2 s1 s2 g D : ℝ) (h2 : x2 ^ 2 - s2 ^ 2 ≠ 0) (hc : 1 - c ^ 2 ≠ 0)
    (hD : D ≠ 0) :
    ABHorizon.kapRatio s1 c x2 (-1) s1 s2 g D
      = (s1 * ((x2 ^ 2 - s2 ^ 2) + g ^ 2 * (1 - c ^ 2)) / D ^ 2) ^ 2 :=
  ABHorizon.ab_kappa_rod c x2 s1 s2 g D h2 hc hD

/-! ## §3.5、§4.4：宇称计数与单极修正（`FirstOrder.lean`、`Matrix.lean`） -/

/-- §3.5 的宇称与时间反演乘法表：只有 `c × 电型` 与 `c_{0i} × 磁型` 落入决定运动的块。 -/
theorem parity_table :
    let cls : Fin 4 → ℤ × ℤ := ![(-1, 1), (1, -1), (1, 1), (-1, -1)]
    ∀ x y : Fin 4, ((cls x).1 * (cls y).1 = -1 ∧ (cls x).2 * (cls y).2 = 1)
      ↔ ((x = 0 ∧ y = 2) ∨ (x = 2 ∧ y = 0) ∨ (x = 1 ∧ y = 3) ∨ (x = 3 ∧ y = 1)) :=
  FirstOrder.parity_table

/-- §4.4：背景沿参数变化时，线性化算子对参数的一次项是 `2𝓠[δG, X]`。 -/
theorem mono_coeff {V W : Type*} [AddCommGroup V] [Module ℝ V] [AddCommGroup W] [Module ℝ W]
    (E₁ : V →ₗ[ℝ] W) (Q : V →ₗ[ℝ] V →ₗ[ℝ] W) (C : V →ₗ[ℝ] V →ₗ[ℝ] V →ₗ[ℝ] W)
    (δG R X : V) (μ : ℝ) :
    let δ := μ • δG + (μ ^ 2) • R
    E₁ X + (2 : ℝ) • Q δ X + (3 : ℝ) • C δ δ X
      = E₁ X + μ • ((2 : ℝ) • Q δG X)
        + (μ ^ 2) • ((2 : ℝ) • Q R X + (3 : ℝ) • C (δG + μ • R) (δG + μ • R) X) :=
  FirstOrder.mono_coeff E₁ Q C δG R X μ

/-- §4.4：单极修正经 `w₁` 投影为 `4(δq E - δM a)`，即零阶关系中 `M`、`q` 的一阶变分。 -/
theorem mono_matrix (δM δq a E : ℚ) :
    ∑ j, lmul w₁ (AD δM δq) j * (![-2 * a, 0, 0, 0, E, 0] : Fin 6 → ℚ) j
      = 4 * (δq * E - δM * a) :=
  mono_matrix' δM δq a E

/-! ## §3.1、§5.4：可解条件的必要性与真空中无二次项 -/

/-- §3.1、§3.3：若 `A_D d + U u = s` 有解，则 `w₁·(A_D d) = w₁·s`，即可解条件是必要条件。 -/
theorem solv_necessary (M q : ℚ) (d : Fin 6 → ℚ) (u : Fin 9 → ℚ) (s : Fin 9 → ℚ)
    (h : rmul (AD M q) d + rmul U u = s) :
    ∑ j, lmul w₁ (AD M q) j * d j = ∑ i, w₁ i * s i :=
  solv_necessary' M q d u s h

/-- §5.4：真空背景的 P 规范中近区一阶场为零，逐阶方程中的二次项与三次项全部为零。 -/
theorem vac_no_quadratic {V W : Type*} [AddCommGroup V] [Module ℝ V] [AddCommGroup W]
    [Module ℝ W] (Q : V →ₗ[ℝ] V →ₗ[ℝ] W) (C : V →ₗ[ℝ] V →ₗ[ℝ] V →ₗ[ℝ] W) (G₁ G₂ : V)
    (h : G₁ = 0) :
    Q G₁ G₁ = 0 ∧ (2 : ℝ) • Q G₁ G₂ + C G₁ G₁ G₁ = 0 :=
  FirstOrder.vac_no_quadratic Q C G₁ G₂ h

end ChargedBH
