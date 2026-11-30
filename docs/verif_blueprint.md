# 结论依赖图（blueprint）

论文：*The Motion of a Small Charged Black Hole in Electrovacuum*。对应计划 `docs/verif_plan.md` 的阶段 1。节点的位置用节号和 LaTeX 标签写，中英两版共用。2026-11-29 起草，待 Codex 复查。

## 图例

**类别**：A 有限代数 · B 显式函数满足方程 · C 大规模张量计算 · D 数值 · E 分析论证 · F 假设 · G 文献

**状态**：⚠️ 假设 · 📖 文献 · 📝 文中论证（人工推导，无机器检验）· 🟡 只有我们自己的程序算过（含 Codex 复跑我们的程序）· 🔵 独立方法或工具链算过 · ✅ Lean 已证

“目标”一栏是计划完成后应达到的状态，与当前相同表示本计划不升级该节点。

## 统计

共 76 个节点。⚠️ 假设 5 个，📖 文献 9 个，📝 文中论证 25 个，🟡 我们的程序 36 个，🔵 独立复算 1 个。

**`eom1` 的上游**共 33 个节点（含自身）：⚠️ 假设 3，📖 文献 4，📝 文中论证 15，🟡 我们的程序 10，🔵 独立复算 1。
其中 🟡 节点 10 个，计划升级的：`RN`、`mat_Dg`、`mat_De`、`mat_U`、`mat_Mx`、`master`、`lor0`、`near1`、`w1s`、`eom1`。不升级的：无。

**`eom2` 的上游**共 37 个节点（含自身）：⚠️ 假设 5，📖 文献 2，📝 文中论证 13，🟡 我们的程序 16，🔵 独立复算 1。
其中 🟡 节点 16 个，计划升级的：`RN`、`mat_Dg`、`mat_De`、`mat_U`、`mat_Mx`、`master`、`lor0`、`near1`、`dmag`、`dinv`、`ddecay`。不升级的：`mass`、`ck15`、`cross0`、`bgX`、`mpX`。

## 节点表

### 前提

| id | 陈述 | 位置 | 依赖 | 类别 | 当前 | 目标 | 依据 |
|---|---|---|---|---|---|---|---|
| `A_GW` | GW 型三条极限假设 (i)–(iii)，以 $(g,A)$ 表述，含电磁规范光滑性与零磁荷 | §2.3 | — | F | ⚠️ | ⚠️ | — |
| `A_fam` | 解族存在且光滑，远区各阶扰动存在，匹配渐近展开成立 | §2.2–2.3 | — | F | ⚠️ | ⚠️ | — |
| `A_H` | 假设 (H)：近区零阶为严格次极端 KN，取 $\bar a=0$ 即 RN | §2.4 | `L_KN` | F | ⚠️ | ⚠️ | — |
| `A_Prule` | 二阶只含背景的局部项归入奇异场（P 规范归属原则） | §5.2、§5.5 | — | F | ⚠️ | ⚠️ | — |
| `A_ext` | 磁场、含时背景中的只含背景项按同一原则推断 | §5.5、表 2 | `A_Prule` | F | ⚠️ | ⚠️ | — |

### 文献

| id | 陈述 | 位置 | 依赖 | 类别 | 当前 | 目标 | 依据 |
|---|---|---|---|---|---|---|---|
| `L_KN` | KN 的多极结构：相对质心电偶极为零、$g=2$；电真空黑洞唯一性 | §2.4 | — | G | 📖 | 📖 | Carter 1968；Lopes Costa 2010；Adamo–Newman 2014 |
| `L_micro` | normally hyperbolic 方程组的奇异性传播（偏振集沿零双特征线） | §4.1 引理 B | — | G | 📖 | 📖 | Hörmander；Dencker 1982；Fewster 2025；Sahlmann–Verch 2001（二手整理） |
| `L_ZPhad` | 耦合问题的 Hadamard 表示与 DW 奇异场的局部结构 | §4.1、§4.3 | — | G | 📖 | 📖 | ZP 2014 |
| `L_ZPloc` | ZP 正则场局部项系数（$\tfrac53M^2\boldsymbol E\times\boldsymbol B$、$qM(11-2q^2/M^2)\dot{\boldsymbol E}$） | §4.7 | — | G | 📖 | 📖 | ZP 2014，本文未独立推导 |
| `L_Fermi` | 加速 Fermi 坐标中的背景度规展开，及背景势的规范 | §3.1 `eq:fermiacc`、`eq:Abg` | — | G | 📖 | 📖 | Manasse–Misner 1963；Poisson–Pound–Vega 2011（Codex 符号验算） |
| `L_G12` | Gralla 2012 的 P 规范构造与二阶规范论证 | §5.2–5.3 | — | G | 📖 | 📖 | Gralla 2012 |
| `L_AB` | AB 精确解及平衡条件 `eq:AB`、$\sigma_k$ 的定义 | §6.1 | — | G | 📖 | 📖 | Alekseev–Belinski 2007（Codex 对照原文） |
| `L_Bonnor` | RN 中带电检验体的 Bonnor 平衡条件 | §6.1 | — | G | 📖 | 📖 | Bonnor 1993 |
| `L_FE` | 两极端黑洞的模空间度规 | §6.4 | — | G | 📖 | 📖 | Ferrell–Eardley 1987 |

### §2 解族

| id | 陈述 | 位置 | 依赖 | 类别 | 当前 | 目标 | 依据 |
|---|---|---|---|---|---|---|---|
| `conv` | 场方程与约定 `eq:T`、`eq:EMdef`、`eq:EM` | §2.1 | — | E | 📝 | 📝 | Codex 验算 $4\pi$ 因子 |
| `scaling` | 常数标度对称与近区场 `eq:scaling-sym`、`eq:scaled`、`eq:scaled-comp` | §2.2 | `conv` | E | 📝 | 📝 | Codex 验算 $c^{-3}$ |
| `conseq` | 直接推论：背景光滑，一阶远区至多 $1/r$，近区零阶稳态渐近平直 `eq:beta-exp`、`eq:nearzone-bg` | §2.5 | `A_GW`、`scaling` | E | 📝 | 📝 | — |
| `ordmatch` | 远近区阶次对应 `eq:double-exp`、`eq:double-near` | §2.5 | `A_GW` | E | 📝 | 📝 | Codex 核对 |
| `ordH` | 多极量级计数：自旋与偶极进入一阶，诱导偶极 $(\lambda M)^3F$ 进入二阶 | §2.4 | `A_H`、`L_KN` | E | 📝 | 📝 | — |

### §3 结构

| id | 陈述 | 位置 | 依赖 | 类别 | 当前 | 目标 | 依据 |
|---|---|---|---|---|---|---|---|
| `RN` | RN 各向同性展开 `eq:RN` 与线性阶背景 `eq:bgOM` | §3.1 | `A_H` | B | 🟡 | 🔵 | level2.py；Codex 验算三个系数；阶段 2 盲 agent 自行确认 `eq:bgOM` |
| `hier` | 逐阶近区方程 `eq:nearexp`、`eq:Eexpand`、`eq:hier` | §3.1 | `conv`、`scaling`、`conseq`、`A_fam` | E | 📝 | 📝 | — |
| `classify` | 输入分为远区数据与未知齐次项，可解条件为必要条件 | §3.1 | `ordmatch`、`hier` | E | 📝 | 📝 | — |
| `sector` | 约化到 $\ell=1$ 电型时间偶块 `eq:harm`、`eq:block-input`、`eq:block-output` | §3.2 | `RN`、`hier` | E | 📝 | 📝 | — |
| `dimpar` | 对无自旋带电黑洞，决定运动的块中近区不产生不含远区数据的项（量纲、宇称、时间反演） | §3.5 | `sector`、`A_H` | E | 📝 | 📝 | — |
| `Qid` | 微分同胚恒等式 `eq:Qident` | §3.6 | `hier` | E | 📝 | 📝 | Codex 验算因子 2 |

### §3 矩阵

| id | 陈述 | 位置 | 依赖 | 类别 | 当前 | 目标 | 依据 |
|---|---|---|---|---|---|---|---|
| `mat_Dg` | 矩阵块一：度规数据列 $D^A,D^C,D^E,D^F$ × Einstein 行 | §3.3 `eq:matrix`，附录 A.3 | `sector`、`RN` | C | 🟡 | 🔵 | level2.py、level2_detail.py（分解与直接两种算法）；Codex 复跑 |
| `mat_De` | 矩阵块二：电磁数据列 $E^0,E^C$（全部 9 行） | §3.3 `eq:matrix`，附录 A.4 | `sector`、`RN`、`conv` | C | 🟡 | 🔵 | 同上 |
| `mat_U` | 矩阵块三：未知列 $H,\dot K,H',\dot K'$（全部 9 行） | §3.3 `eq:matrix`，附录 A.2、A.4 | `sector`、`RN` | C | 🟡 | 🔵 | 同上 |
| `mat_Mx` | 矩阵块四：度规数据列 × Maxwell 行（$qD$ 项） | §3.3 `eq:matrix`，附录 A.4 | `sector`、`RN`、`conv` | C | 🟡 | 🔵 | 同上 |
| `gauge3` | 纯规范检验：生成元给出的列组合落在零空间（表 5） | §3.4，附录 A.5 | `mat_Dg`、`mat_De`、`mat_U`、`mat_Mx` | A | 🟡 | ✅ | level2.py；Lean L5 |
| `null` | 未知块秩 5，左零空间 4 维，基 $w_1\dots w_4$（`eq:matrixform`、`eq:solv`） | §3.3 | `mat_U` | A | 🔵 | ✅ | Codex 另行核算；Lean L1、L2 |
| `master` | 主关系 `eq:master`：$2MD^A-4MD^C+4q\,e=w_1s$ | §3.3 | `null`、`mat_Dg`、`mat_De`、`classify` | A | 🟡 | ✅ | level2.py；Codex 复跑；Lean L3 |
| `mxfree` | Maxwell 行不给独立约束，$w_2,w_3,w_4$ 为恒等式 | §3.3 | `null`、`mat_Mx`、`mat_U` | A | 🟡 | ✅ | Lean L4 |
| `lor0` | 零阶 Lorentz 力 $M\boldsymbol a=q\boldsymbol E$ 是近区一阶的可解条件 | §3.3 | `master` | A | 🟡 | ✅ | Lean L6 |

### 附录 C

| id | 陈述 | 位置 | 依赖 | 类别 | 当前 | 目标 | 依据 |
|---|---|---|---|---|---|---|---|
| `GWcorr` | GW 矩阵 5 个系数的订正（表 7） | 附录 C.1 | `gauge3`、`mat_Dg` | A | 🟡 | ✅ | level1.py；Lean L8 |
| `Gcorr` | Gralla 2012 的三处订正（潮汐系数、规范矢量因子 $M$、$a_{22}$） | 附录 C.2 | `l2tid`、`L_G12` | C | 🟡 | ✅ | level1.py、ckpt1_l2.py、ckpt1_a22.py；Lean L9 只检验系数部分 |

### §4 一阶

| id | 陈述 | 位置 | 依赖 | 类别 | 当前 | 目标 | 依据 |
|---|---|---|---|---|---|---|---|
| `far1` | 远区一阶场为点源分布解，等于推迟解加光滑场（引理 B），两种规范变换 `eq:gauge1` | §4.1 | `conseq`、`lor0`、`L_micro` | E | 📝 | 📝 | — |
| `Sr0` | 远区奇异场的 $r^0$ 项 `eq:Sr0` | §4.1 | `far1`、`L_ZPhad`、`L_Fermi` | E | 📝 | 📝 | 由 Hadamard 展开写出，与近区解对照 |
| `testbody` | 检验体 Lorentz 力方程的线性化 `eq:testbody` | §4.1 | `L_Fermi` | E | 📝 | 📝 | — |
| `near1` | 近区一阶解的 $\bar r^0$ 系数（$H^A=5q\boldsymbol E$ 等，含磁型） | §4.2 | `mat_Dg`、`mat_De`、`mat_U`、`mat_Mx`、`lor0` | C | 🟡 | 🔵 | level4_l1.py |
| `match1` | 近区一阶解与远区奇异场逐项一致 | §4.2 | `near1`、`Sr0` | A | 🟡 | 🟡 | level4_l1.py |
| `cconst` | 近区一阶场的组成与 `eq:cconst` | §4.2 | `near1`、`L_Fermi` | E | 📝 | 📝 | — |
| `data2` | 近区二阶的远区数据 `eq:DAC`、`eq:e2`，奇异场不进入 | §4.3 | `far1`、`Sr0`、`L_ZPhad`、`sector` | E | 📝 | 📝 | — |
| `mono` | 单极修正只重定义 $M$、$q$ | §4.4 | `master` | E | 📝 | 📝 | — |
| `w1s` | 源项 `eq:w1s`：$w_1s=2q\,c_{00}\boldsymbol E$（经规范矢量 `eq:xic`） | §4.4，附录 B.1 | `Qid`、`cconst`、`near1`、`master`、`dimpar`、`mono` | C | 🟡 | 🔵 | level4_Q.py、level4_checks.py（恒等式与直接计算两法）；Codex 复跑；Lean L7 检验相消一步 |
| `eom1` | 一阶运动方程 `eq:eom1`（主结果） | §4.5 | `master`、`data2`、`cconst`、`w1s`、`testbody`、`lor0` | E | 🟡 | ✅ | Codex 由主关系和源项复得；建议计划增补 Lean L10：把 `eq:DAC`、`eq:e2`、`eq:cconst`、`eq:w1s` 代入 `eq:master` 化成 `eq:eom1` 的多项式恒等式 |
| `gcov1` | 一阶方程的规范协变 | §4.6 | `eom1` | C | 🟡 | 🟡 | level4_gauge.py（改系数即失败） |
| `nolocal` | ZP 局部力全部来自正则场（无自旋带电黑洞） | §4.7 | `dimpar`、`eom1`、`L_ZPloc` | E | 📝 | 📝 | — |
| `limits` | 表 1：各极限下的形式 | §4.5 | `eom1` | E | 📝 | 📝 | — |

### §5 二阶

| id | 陈述 | 位置 | 依赖 | 类别 | 当前 | 目标 | 依据 |
|---|---|---|---|---|---|---|---|
| `dmag` | 磁型扇区的三个视界正则解，$\chi=0$，$g=2$ `eq:dip-mag` | §5.1，附录 B.2 | `RN` | B | 🟡 | ✅ | l1_response.py、l1_solve.py；Codex 代入检验；v2 Lean |
| `dinv` | 电型规范不变量 $I_1,I_2,I_3$ 为有限多项式 | §5.1，附录 B.2 | `RN` | B | 🟡 | ✅ | l1_gauge.py；Codex 代入残差为零；v2 Lean |
| `ddecay` | 衰减解 $H_0=r\int D^{-2}$ 在视界发散 `eq:dip-ode` | §5.1，附录 B.2 | `RN` | B | 🟡 | ✅ | l1_decaying.py；Codex 检验；v2 Lean |
| `dip0` | 诱导电偶极与磁偶极严格为零（含极端，MP 解释） | §5.1 | `dmag`、`dinv`、`ddecay`、`lor0` | E | 📝 | 📝 | — |
| `Pg` | 电真空中 P 规范存在 | §5.2 | `dip0`、`master`、`L_G12` | E | 📝 | 📝 | — |
| `Rdef` | 二阶正则场定义 `eq:Rdef` | §5.2 | `Pg` | E | 📝 | 📝 | — |
| `mass` | 质量到所需阶不变（通量恒等式加零源） | §5.3 | `hier`、`near1` | C | 🟡 | 🟡 | mass_flux_identity.py、mass_flux_l0.py；Codex 复跑 |
| `eom2` | 二阶运动 `eq:eom2`（协变论证，以 $m=3$ 可解条件为前提） | §5.3 | `Rdef`、`Pg`、`mass`、`L_G12`、`vacprem`、`evprem` | E | 📝 | 📝 | — |
| `ck15` | 真空 $m=3$ 条件 `eq:ck15`、`eq:ck15a2` | §5.4，附录 B.3 | `master`、`RN` | C | 🟡 | 🟡 | ckpt15_l1.py、ckpt15_l1_order3.py、ckpt15_analyse3.py（对 $M,q$ 符号求解）；Codex 数值行空间检验 |
| `vacprem` | 真空中前提成立，近区无局部项 | §5.4 | `ck15`、`master` | E | 📝 | 📝 | — |
| `l2tid` | $\ell=2$ 潮汐解与已知闭式解一致 | §5.4，附录 B.3 | `RN` | C | 🟡 | 🟡 | ckpt15_l2.py、rn_l2_known_*.py；与 Cardoso 等 2017、Rai–Santoni 2024 一致 |
| `cross0` | 背景场与物体一阶场的交叉项为零（电、磁、加速度，静态） | §5.5，附录 B.4 | `dip0`、`ck15` | C | 🟡 | 🟡 | ck2nz.py |
| `bgX` | 只含背景项 $X\neq0$（静态轴对称纯电），12 个规范生成元下不变 | §5.5，附录 B.4 | `dip0`、`ck15` | C | 🟡 | 🟡 | ckpt2_axi.py --light、ck2iii_struct.py、ck2iii_gauge.py |
| `mpX` | MP 检验：朴素约定下 $X\neq0$，$X$ 依赖约定 | §5.5，附录 B.4 | `bgX` | C | 🟡 | 🟡 | ck2iii_mp.py；Codex 复现三个分数 |
| `evprem` | 一般电真空中前提成立（依赖归属原则） | §5.5，表 2 | `cross0`、`bgX`、`mpX`、`A_Prule`、`A_ext` | E | 📝 | 📝 | — |
| `gdiff` | 与 Gralla 正则场定义之差 `eq:ck2C` | §5.6 | `eom2`、`L_G12` | C | 🟡 | 🟡 | ck2_corrections.py |
| `l0mass` | 近区二阶 $\ell=0$ 响应：有效质量解释不成立 | 附录 B.6 | `dip0` | C | 🟡 | 🟡 | mass2_*.py；Codex 复现四个常数项 |

### §6 精确解

| id | 陈述 | 位置 | 依赖 | 类别 | 当前 | 目标 | 依据 |
|---|---|---|---|---|---|---|---|
| `ABinv` | AB 解的不变量表述：$r_+$、$\mu$、$N$，$\kappa_1$ 沿视界为常数 | §6.1 | `L_AB` | C | 🟡 | 🟡 | ab_numeric.py；Codex 复跑 |
| `Bon0` | 检验体极限回到 Bonnor 条件（`eq:Bexp` 零阶 $B=1$） | §6.1 | `ABinv`、`L_Bonnor` | C | 🟡 | 🟡 | ab_numeric.py |
| `B1` | $B_1$ 闭式 `eq:ABB1` | §6.1 | `ABinv`、`Bon0` | C | 🟡 | 🟡 | ab_closed2.py（解析与 60 位数值一致）；Codex 复现 |
| `B2` | $B_2$ 数值，MP 处线性消失 | §6.1、§6.4 | `ABinv` | D | 🟡 | 🟡 | ab_B2_mp_slope.py |
| `T1` | 一阶检验：检验体在正则场中静止（静态） | §6.2 | `ABinv`、`eom1` | D | 🟡 | 🟡 | ab_first_num.py；Codex 复现残差 |
| `naive` | 朴素切分：$\Delta\to0.0049$，MP 检验失败 | §6.3 | `ABinv` | D | 🟡 | 🟡 | ab_second_num.py |
| `psi` | $\psi$ 切分：MP 极限严格闭合，非极端残余 | §6.3、图 3 | `ABinv` | D | 🟡 | 🟡 | ab_rule3p.py、ab_mp_limit.py；Codex 复现趋势 |
| `fifth` | 剩余量大距离首项系数 1/5 `eq:Deltap` | §6.3 | `psi` | D | 🟡 | 🔵 | ab_rule3p_asym.py（数值外推）；阶段 4 求解析 |
| `r2L` | 近极端检验体拉氏量 `eq:r2L` | §6.4 | `L_FE`、`L_Bonnor` | B | 🟡 | 🟡 | r2_testbody.py；Codex 独立展开验证势能项 |
| `nearext` | 近极端无新主导阶结构（静态检验体近似） | §6.4 | `B1`、`B2`、`r2L` | E | 📝 | 📝 | — |

## 依赖图

箭头从被依赖的节点指向依赖它的节点。颜色表示当前状态。GitHub 会直接渲染下面的 Mermaid 图。

```mermaid
flowchart LR
  subgraph g0["前提"]
    A_GW["A_GW"]:::F
    A_fam["A_fam"]:::F
    A_H["A_H"]:::F
    A_Prule["A_Prule"]:::F
    A_ext["A_ext"]:::F
  end
  subgraph g1["文献"]
    L_KN["L_KN"]:::G
    L_micro["L_micro"]:::G
    L_ZPhad["L_ZPhad"]:::G
    L_ZPloc["L_ZPloc"]:::G
    L_Fermi["L_Fermi"]:::G
    L_G12["L_G12"]:::G
    L_AB["L_AB"]:::G
    L_Bonnor["L_Bonnor"]:::G
    L_FE["L_FE"]:::G
  end
  subgraph 2_2["§2 解族"]
    conv["conv"]:::E
    scaling["scaling"]:::E
    conseq["conseq"]:::E
    ordmatch["ordmatch"]:::E
    ordH["ordH"]:::E
  end
  subgraph 3_3["§3 结构"]
    RN["RN"]:::Y
    hier["hier"]:::E
    classify["classify"]:::E
    sector["sector"]:::E
    dimpar["dimpar"]:::E
    Qid["Qid"]:::E
  end
  subgraph 3_4["§3 矩阵"]
    mat_Dg["mat_Dg"]:::Y
    mat_De["mat_De"]:::Y
    mat_U["mat_U"]:::Y
    mat_Mx["mat_Mx"]:::Y
    gauge3["gauge3"]:::Y
    null["null"]:::B
    master["master"]:::Y
    mxfree["mxfree"]:::Y
    lor0["lor0"]:::Y
  end
  subgraph _C5["附录 C"]
    GWcorr["GWcorr"]:::Y
    Gcorr["Gcorr"]:::Y
  end
  subgraph 4_6["§4 一阶"]
    far1["far1"]:::E
    Sr0["Sr0"]:::E
    testbody["testbody"]:::E
    near1["near1"]:::Y
    match1["match1"]:::Y
    cconst["cconst"]:::E
    data2["data2"]:::E
    mono["mono"]:::E
    w1s["w1s"]:::Y
    eom1["eom1"]:::Y
    gcov1["gcov1"]:::Y
    nolocal["nolocal"]:::E
    limits["limits"]:::E
  end
  subgraph 5_7["§5 二阶"]
    dmag["dmag"]:::Y
    dinv["dinv"]:::Y
    ddecay["ddecay"]:::Y
    dip0["dip0"]:::E
    Pg["Pg"]:::E
    Rdef["Rdef"]:::E
    mass["mass"]:::Y
    eom2["eom2"]:::E
    ck15["ck15"]:::Y
    vacprem["vacprem"]:::E
    l2tid["l2tid"]:::Y
    cross0["cross0"]:::Y
    bgX["bgX"]:::Y
    mpX["mpX"]:::Y
    evprem["evprem"]:::E
    gdiff["gdiff"]:::Y
    l0mass["l0mass"]:::Y
  end
  subgraph 6_8["§6 精确解"]
    ABinv["ABinv"]:::Y
    Bon0["Bon0"]:::Y
    B1["B1"]:::Y
    B2["B2"]:::Y
    T1["T1"]:::Y
    naive["naive"]:::Y
    psi["psi"]:::Y
    fifth["fifth"]:::Y
    r2L["r2L"]:::Y
    nearext["nearext"]:::E
  end
  L_KN --> A_H
  A_Prule --> A_ext
  conv --> scaling
  A_GW --> conseq
  scaling --> conseq
  A_GW --> ordmatch
  A_H --> ordH
  L_KN --> ordH
  A_H --> RN
  conv --> hier
  scaling --> hier
  conseq --> hier
  A_fam --> hier
  ordmatch --> classify
  hier --> classify
  RN --> sector
  hier --> sector
  sector --> mat_Dg
  RN --> mat_Dg
  sector --> mat_De
  RN --> mat_De
  conv --> mat_De
  sector --> mat_U
  RN --> mat_U
  sector --> mat_Mx
  RN --> mat_Mx
  conv --> mat_Mx
  mat_Dg --> gauge3
  mat_De --> gauge3
  mat_U --> gauge3
  mat_Mx --> gauge3
  mat_U --> null
  null --> master
  mat_Dg --> master
  mat_De --> master
  classify --> master
  null --> mxfree
  mat_Mx --> mxfree
  mat_U --> mxfree
  master --> lor0
  sector --> dimpar
  A_H --> dimpar
  hier --> Qid
  gauge3 --> GWcorr
  mat_Dg --> GWcorr
  conseq --> far1
  lor0 --> far1
  L_micro --> far1
  far1 --> Sr0
  L_ZPhad --> Sr0
  L_Fermi --> Sr0
  L_Fermi --> testbody
  mat_Dg --> near1
  mat_De --> near1
  mat_U --> near1
  mat_Mx --> near1
  lor0 --> near1
  near1 --> match1
  Sr0 --> match1
  near1 --> cconst
  L_Fermi --> cconst
  far1 --> data2
  Sr0 --> data2
  L_ZPhad --> data2
  sector --> data2
  master --> mono
  Qid --> w1s
  cconst --> w1s
  near1 --> w1s
  master --> w1s
  dimpar --> w1s
  mono --> w1s
  master --> eom1
  data2 --> eom1
  cconst --> eom1
  w1s --> eom1
  testbody --> eom1
  lor0 --> eom1
  eom1 --> gcov1
  dimpar --> nolocal
  eom1 --> nolocal
  L_ZPloc --> nolocal
  eom1 --> limits
  RN --> dmag
  RN --> dinv
  RN --> ddecay
  dmag --> dip0
  dinv --> dip0
  ddecay --> dip0
  lor0 --> dip0
  dip0 --> Pg
  master --> Pg
  L_G12 --> Pg
  Pg --> Rdef
  hier --> mass
  near1 --> mass
  Rdef --> eom2
  Pg --> eom2
  mass --> eom2
  L_G12 --> eom2
  vacprem --> eom2
  evprem --> eom2
  master --> ck15
  RN --> ck15
  ck15 --> vacprem
  master --> vacprem
  RN --> l2tid
  dip0 --> cross0
  ck15 --> cross0
  dip0 --> bgX
  ck15 --> bgX
  bgX --> mpX
  cross0 --> evprem
  bgX --> evprem
  mpX --> evprem
  A_Prule --> evprem
  A_ext --> evprem
  eom2 --> gdiff
  L_G12 --> gdiff
  dip0 --> l0mass
  l2tid --> Gcorr
  L_G12 --> Gcorr
  L_AB --> ABinv
  ABinv --> Bon0
  L_Bonnor --> Bon0
  ABinv --> B1
  Bon0 --> B1
  ABinv --> B2
  ABinv --> T1
  eom1 --> T1
  ABinv --> naive
  ABinv --> psi
  psi --> fifth
  L_FE --> r2L
  L_Bonnor --> r2L
  B1 --> nearext
  B2 --> nearext
  r2L --> nearext
  classDef F fill:#f8d7da,stroke:#b02a37;
  classDef G fill:#e2e3e5,stroke:#6c757d;
  classDef E fill:#fff3cd,stroke:#997404;
  classDef Y fill:#ffe69c,stroke:#cc9a06;
  classDef B fill:#cfe2ff,stroke:#0a58ca;
  classDef V fill:#d1e7dd,stroke:#146c43;
```

## 说明

1. 矩阵 `eq:matrix` 按四块列为四个节点，盲重算和 Lean 检验按块对应。附录 A 的中间式子不单列。
2. 状态只按现有记录定。Codex 复跑我们的程序算 🟡，只有它另行核算的左零空间算 🔵。我们自己的内部检验（两种算法互核、纯规范检验、$q=0$ 极限、与文献闭式解一致）写在“依据”一栏，不用来升级状态。
3. 📝 节点是文中的人工论证，本计划不做机器检验。它们之中最关键的是 `dimpar`、`Qid`、`data2`、`eom2`、`dip0`。
4. 二阶电真空的大计算（`bgX`、`mpX`、`cross0`）、真空二阶 `ck15`、质量不变 `mass` 与精确解的数值节点保持 🟡，计划不做盲重算，理由是计算量大，且二阶结论本身已以 `A_Prule` 为前提。它们都在 `eom2` 的上游，这是本计划有意留下的缺口。
5. 对计划的两点增补：`RN` 由阶段 2 的盲 agent 顺带确认（规格里本来就要求它自行验证 `eq:bgOM`）；`eom1` 的最后一步代入是多项式恒等式，建议在阶段 3 增加 Lean 定理 L10。这样 `eom1` 上游的 🟡 节点全部有升级计划。
6. `eom2` 依赖两条前提 `vacprem`、`evprem`，后者又依赖假设 `A_Prule`、`A_ext`。这对应正文“一般电真空的二阶结论以归属原则为前提”。
