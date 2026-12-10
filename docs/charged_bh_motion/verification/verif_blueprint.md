# 结论依赖图（blueprint）

论文：*The Motion of a Small Charged Black Hole in Electrovacuum*。对应计划 `docs/charged_bh_motion/verification/verif_plan.md` 的阶段 1。节点的位置用节号和 LaTeX 标签写，中英两版共用。2026-11-29 起草，待 Codex 复查。

## Lean 形式化的现状与限制

物理论文不能像数学定理那样整篇形式化，原因在工具，也在内容。

**工具**：Lean 的数学库 Mathlib 已有黎曼流形上的 Levi-Civita 联络，但还缺少可以直接用于本文的洛伦兹时空 Einstein–Maxwell 论证的一整套现成形式化：洛伦兹度规下的曲率张量、Einstein 张量、Maxwell 方程，以及它们之间的关系。要在 Lean 里正式陈述“$(g,A)$ 是 Einstein–Maxwell 方程的解”，得先把这一整套搭起来，这是一个很大的工程。所以本计划不在流形上陈述场方程。

**变通**：把几何量写成坐标分量的代数式。度规及其一、二阶导数在一点的取值当作数组（“jet”），联络、Ricci、Einstein 张量、能动张量、Maxwell 散度写成这些数组的有理式。这样可以检验“某个代数关系对一切取值成立”，例如常数标度下各量的齐次性（节点 `scalealg`）。它不涉及流形、光滑性和解的存在。

**进展（2026-12-02）**：在一点处的 jet 层面，曲率本身已经进了 Lean：`FermiCubic.lean` 由度规的 jet 定义 Riemann 张量、它的导数和协变导数，推出 $g_{00}$ 的三阶 Fermi 系数；`Eom2.lean` 在截断幂级数中展开 Lorentz 力方程，证明二阶运动方程的显式形式。所以“缺洛伦兹几何”不是一点处代数的障碍。仍未进 Lean 的张量计算，障碍是场随位置变化：近区计算的场是 $\bar r$ 的 Laurent 多项式乘角向结构，需要在其上建立求导、球谐投影和逐阶求解，工作量大；这些节点改为独立重算（🔵）。

**内容**：论文里大量步骤本来就不是代数，例如解族的极限与光滑性、匹配渐近展开、推迟解的微局部分析、视界正则性与解的完备性、二阶的协变论证。这些即使有了几何库，也要另做大量分析学的形式化，不在本计划内。

**因此本计划的分工**：大规模张量计算由独立实现重算（🔵），从计算结果出发的有限代数在 Lean 中证明（✅），Lean 定理都写成“给定某个计算结果或方程之后的代数结论”。分析论证（📝）、假设（⚠️）和文献结果（📖）留在文中，在依赖图中如实标出。“文中论证”节点的再分类（哪些其实是代数、哪些其实是定义）见 `docs/charged_bh_motion/verification/verif_plan.md` 的“文中论证节点的再分类”。

## 文中论证节点：为什么留在文中

下面 19 个 📝 节点逐个复核过（2026-12-02）。凡能拆出的有限代数都已单独进 Lean（括号中列出），剩下的部分按性质分为七类。这一节是集中说明，查表时不必逐条追问。

1. **解族、极限与光滑性**：`conseq`、`ordmatch`、`ordH`、`scaling`。由假设 (iii) 的联合光滑性推出带余项的展开、近区零阶的稳态性、多极量的阶次，以及“逐点成立的代数在整个场上成立”，都是分析（Taylor 余项、极限、一致性）。已证的代数：(9)→(10) 的代入（`ordalg`）、逐点标度（`scalealg`）。
2. **微局部分析与奇异场结构**：`far1`、`data2`。引理 B 是 normally hyperbolic 方程组的奇异性传播；“奇异场不进入决定运动的块”依据 ZP 的耦合 Hadamard 表示的结构。已证的代数：从远区场读出数据（`dataalg`）。
3. **解空间、存在性与完备性**：`classify`、`dip0`、`Pg`。输入的分类依赖阶次对应；诱导偶极为零依赖解的完备性与视界正则性（显式解满足方程已在 `dipsol` 中证明）；P 规范的存在是存在性论证。已证的代数：可解条件的必要性（`solv_necessary`）。
4. **结构对称性**：`sector`、`dimpar`。各块互不混合、线性化算子与二次项保持宇称，需要在函数空间上表述算子与转动、反射、时间反演对易，未做。已证的代数：$\ell=1$ 结构的完备性（`harmalg`）、宇称乘法表（`parity_table`）。
5. **前提与归属**：`vacprem`、`evprem`、`nolocal`。真空中近区一阶场为零、电真空中只含背景的项按 P 规范归属原则处理、ZP 局部力来自正则场，都是把上面的结果组合成物理结论的论证。已证的代数：一阶场为零时二次、三次项为零（`vac_no_quadratic`）。
6. **近似**：`nearext`。静态检验体近似下的量级论证。已证的代数：检验体拉氏量的展开（`r2L`）。
7. **汇总节点**：`eom1`、`eom2vac`、`eom2ev`、`eom2`。它们本身没有新内容，由上游节点组合而成，上游的状态见依赖图。

## 图例

**类别**：O 出发点（场方程与约定） · A 有限代数 · B 显式函数满足方程 · C 大规模张量计算 · D 数值 · E 分析论证 · F 假设 · G 文献

**状态**：🏁 出发点（场方程与约定，不是待验证的推导）· ⚠️ 假设 · 📖 文献 · 📝 文中论证（人工推导，无机器检验）· 🟡 只有我们自己的程序算过（含 Codex 复跑我们的程序）· 🔵 独立方法或工具链算过 · ✅ Lean 已证

✅ 只表示该节点写明的代数陈述已在 Lean 中检验，以上游节点（例如矩阵）为前提。Lean 能检验的部分单列为“代数引理”节点，对应的物理结论节点不因此升级。

“目标”一栏是计划完成后应达到的状态，与当前相同表示本计划不升级该节点。

## 统计

共 97 个节点。🏁 出发点 5 个，⚠️ 假设 5 个，📖 文献 9 个，📝 文中论证 19 个，🔵 独立复算 24 个，✅ Lean 35 个。

**`eom1` 的上游**共 42 个节点（含自身）：🏁 出发点 4，⚠️ 假设 3，📖 文献 3，📝 文中论证 9，🔵 独立复算 8，✅ Lean 15。
其中 🟡 节点 0 个，计划升级的：无。不升级的：无。

**`eom2vac` 的上游**共 38 个节点（含自身）：🏁 出发点 4，⚠️ 假设 3，📖 文献 1，📝 文中论证 9，🔵 独立复算 11，✅ Lean 10。
其中 🟡 节点 0 个，计划升级的：无。不升级的：无。

**`eom2ev` 的上游**共 43 个节点（含自身）：🏁 出发点 4，⚠️ 假设 5，📖 文献 1，📝 文中论证 9，🔵 独立复算 14，✅ Lean 10。
其中 🟡 节点 0 个，计划升级的：无。不升级的：无。

## 节点表

### 前提

| id | 陈述 | 位置 | 依赖 | 类别 | 当前 | 目标 | 依据 |
|---|---|---|---|---|---|---|---|
| `A_GW` | GW 型三条极限假设 (i)–(iii)，以 $(g,A)$ 表述，含电磁规范光滑性与零磁荷 | §2.3 | — | F | ⚠️ | ⚠️ | — |
| `A_fam` | 解族存在且光滑，远区各阶扰动存在，匹配渐近展开成立 | §2.2–2.3 | — | F | ⚠️ | ⚠️ | — |
| `A_H` | 假设 (H)：近区零阶为严格次极端 KN，取 $\bar a=0$ 即 RN | §2.5 | — | F | ⚠️ | ⚠️ | 动机：KN 唯一性（`L_KN`），文献不能推出 (H) |
| `A_Prule` | 二阶只含背景的局部项归入奇异场（P 规范归属原则） | §5.2、§5.5 | — | F | ⚠️ | ⚠️ | — |
| `A_ext` | 磁场、含时背景中的只含背景项按同一原则推断 | §5.5、表 3 | `A_Prule` | F | ⚠️ | ⚠️ | — |

### 文献

| id | 陈述 | 位置 | 依赖 | 类别 | 当前 | 目标 | 依据 |
|---|---|---|---|---|---|---|---|
| `L_KN` | KN 的多极结构：相对质心电偶极为零、$g=2$；电真空黑洞唯一性 | §2.5 | — | G | 📖 | 📖 | Carter 1968；Lopes Costa 2010；Adamo–Newman 2014 |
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
| `conv` | 场方程与约定 `eq:T`、`eq:EMdef`、`eq:EM` | §2.1 | — | O | 🏁 | 🏁 | 出发点：Einstein–Maxwell 场方程本身及符号、单位约定，不是推导。可检查的只有约定的一致性：Codex 验算 $4\pi$ 因子；三次盲算按同一约定从度规和势直接算曲率与 Maxwell 方程，RN 展开与矩阵 135 元逐元一致 |
| `scaled` | 近区场的定义 `eq:scaled` | §2.2 | — | O | 🏁 | 🏁 | 出发点：定义，不是推导（2026-11-30 由 `scaling` 拆出） |
| `scalealg` | 代数引理：在 $(g,A)\to(c^2g,cA)$ 下联络、Ricci、Einstein 张量与 $4\pi T$ 不变，$\nabla_bF^{ab}$ 乘 $c^{-3}$，故场方程在每一点被保持；`eq:scaled-comp` 中的分量缩放（坐标变换的 $\lambda$ 因子与场的缩放相消）。均在坐标 jet 层面，场的取值点对应与从一点回到整个场留在文中 | §2.2 | `conv` | A | ✅ | ✅ | Lean `scale_inverse`、`scale_einstein`、`scale_stress`、`scale_maxwell`、`scale_solution`、`scaled_components`（`lean/ChargedBH/Scaling.lean`）；`lean/scaling_defs_check.py` 用同样的式子验证 RN 满足方程、Schwarzschild 的 Ricci 为零，去掉 Coulomb 场的反例不满足；Codex 验算 $c^{-3}$ |
| `scaling` | 常数标度对称把解映为解 `eq:scaling-sym`，近区场仍满足场方程 | §2.2 | `conv`、`scalealg`、`scaled` | E | 📝 | 📝 | 逐点的代数在 `scalealg` 中由 Lean 证明；从 jet 回到场只需 $\partial(c^2g)=c^2\partial g$，留在文中 |
| `conseq` | 直接推论：背景光滑，一阶远区至多 $1/r$，近区零阶稳态渐近平直 `eq:beta-exp`、`eq:nearzone-bg` | §2.4 | `A_GW`、`scaling` | E | 📝 | 📝 | — |
| `ordalg` | 代数引理：代入 $\alpha=\lambda\bar r$、$\beta=1/\bar r$ 后 $\lambda^j r^{i-j}$ 化为 $\lambda^i\bar r^{i-j}$，即 `eq:double-exp` 到 `eq:double-near` 的重新编号（有限截断） | §2.4 | `scaled` | A | ✅ | ✅ | Lean `double_near`（`lean/ChargedBH/Scaling.lean`） |
| `ordmatch` | 远近区阶次对应：双重渐近展开 `eq:double-exp` 逐有限阶成立，并在近区写成 `eq:double-near` | §2.4 | `A_GW`、`ordalg` | E | 📝 | 📝 | 逐有限阶成立的渐近展开由假设 (iii) 的联合光滑性给出（不保证无穷级数收敛）；代入一步在 `ordalg` 中由 Lean 证明；Codex 核对 |
| `ordH` | 多极量级计数：自旋与偶极进入一阶，诱导偶极 $(\lambda M)^3F$ 进入二阶 | §2.5 | `A_H`、`L_KN` | E | 📝 | 📝 | — |

### §3 结构

| id | 陈述 | 位置 | 依赖 | 类别 | 当前 | 目标 | 依据 |
|---|---|---|---|---|---|---|---|
| `RNalg` | 代数引理：各向同性坐标中 RN 闭式（$r=\bar r+M+(M^2-q^2)/(4\bar r)$）展开到 $1/\bar r^2$ 即 `eq:RN`，差为 $\bar r^{-3}$ 乘正则有理式 | §3.1 | `A_H` | A | ✅ | ✅ | Lean `rn_iso`（`lean/ChargedBH/Hierarchy.lean`）；闭式本身是已知解 |
| `RN` | RN 各向同性展开 `eq:RN` 与线性阶背景 `eq:bgOM` | §3.1 | `A_H`、`RNalg` | B | 🔵 | 🔵 | level2.py；Codex 验算三个系数；阶段 2 盲 agent 独立给出完整的 `eq:RN`（含 $1/\bar r^2$ 系数）和 `eq:bgOM`；Maxima ctensor 独立实现，逐元一致，见 `docs/charged_bh_motion/verification/blind/verif_blind_report.md` |
| `nearexp` | 近区展开 `eq:nearexp` 的系数 $\bar G^{(m)}$ 与场方程展开 `eq:Eexpand` 中 $\mathcal E^{(1)}$、$\mathcal Q$、$\mathcal C$ 的定义 | §3.1 | — | O | 🏁 | 🏁 | 出发点：定义（2026-11-30 由 `hier` 拆出）。`eq:nearexp` 作为逐有限阶渐近展开的存在依赖假设 (ii)；`eq:Eexpand` 成立是因为场方程是场及其导数的有理式 |
| `hieralg` | 代数引理：把 $\delta=\lambda G_1+\lambda^2G_2+\lambda^3G_3$ 代入 `eq:Eexpand`，$\lambda$、$\lambda^2$、$\lambda^3$ 的系数即 `eq:hier` 三行（含对称性给出的因子 2），其余为 $\lambda^4$ 乘多项式 | §3.1 | `nearexp` | A | ✅ | ✅ | Lean `hier`（`lean/ChargedBH/Hierarchy.lean`） |
| `hier` | 逐阶近区方程 `eq:hier`：若截断到三阶的近区场使 `eq:Eexpand` 左边为 $O(\lambda^4)$，则各阶系数为零（渐近展开的唯一性） | §3.1 | `conv`、`scaling`、`conseq`、`A_fam`、`nearexp`、`hieralg` | A | ✅ | ✅ | Lean `hier_unique`（`lean/ChargedBH/Hierarchy.lean`）。前提 $O(\lambda^4)$ 来自 $\mathcal E[\bar G]=0$ 与展开的余项（`nearexp`：假设 (ii) 与场方程的有理性），不在 Lean 中 |
| `classify` | 输入分为远区数据与未知齐次项，可解条件为必要条件 | §3.1 | `ordmatch`、`hier` | E | 📝 | 📝 | — |
| `harmalg` | 代数引理：`eq:harm` 中 $\ell=1$ 电宇称结构的完备性（标量、矢量、对称张量；系数张量在无穷小转动下不变、$|n|=1$），`eq:block-output` 同理 | §3.2 `eq:harm`、`eq:block-output` | — | A | ✅ | ✅ | Lean `harm_scalar`、`harm_vector`、`harm_tensor`（`lean/ChargedBH/Isotropy.lean`）：精确有理消元给出证书 |
| `sector` | 约化到 $\ell=1$ 电型时间偶块 `eq:harm`、`eq:block-input`、`eq:block-output` | §3.2 | `RN`、`hier`、`harmalg` | E | 📝 | 📝 | 推导见 `papers/charged_bh_motion/paper-notes.pdf` 的 N4。阶段 2 的盲算规格直接给出了 (19) 这个拟设，所以矩阵的独立重算检验的是拟设给定以后的计算，不检验拟设本身 |
| `dimpar` | 对无自旋带电黑洞，决定运动的块中近区不产生不含远区数据的项（量纲、宇称、时间反演） | §3.5 | `sector`、`A_H` | E | 📝 | 📝 | — |
| `Qid` | 微分同胚恒等式 `eq:Qident`：$\mu_1\mu_2$ 系数为 $\mathcal E^{(1)}[\mathcal L_\xi G_2]+2\mathcal Q[\mathcal L_\xi G_0,G_2]$，由协变性为零 | §3.6 | `hier`、`conv` | A | ✅ | ✅ | Lean `qident_coeff`、`qident`（`lean/ChargedBH/FirstOrder.lean`）；前提“场方程的微分同胚协变”是理论本身的性质（`conv`），不在 Lean 中；Codex 验算因子 2 |

### §3 矩阵

| id | 陈述 | 位置 | 依赖 | 类别 | 当前 | 目标 | 依据 |
|---|---|---|---|---|---|---|---|
| `mat_Dg` | 矩阵块一：度规数据列 $D^A,D^C,D^E,D^F$ × Einstein 行 | §3.3 `eq:matrix`，附录 A.3 | `sector`、`RN` | C | 🔵 | 🔵 | level2.py、level2_detail.py（分解与直接两种算法）；Codex 复跑；Maxima ctensor 独立实现，逐元一致，见 `docs/charged_bh_motion/verification/blind/verif_blind_report.md` |
| `mat_De` | 矩阵块二：电磁数据列 $E^0,E^C$（全部 9 行） | §3.3 `eq:matrix`，附录 A.4 | `sector`、`RN`、`conv` | C | 🔵 | 🔵 | 同上；Maxima ctensor 独立实现，逐元一致，见 `docs/charged_bh_motion/verification/blind/verif_blind_report.md` |
| `mat_U` | 矩阵块三：未知列 $H,\dot K,H',\dot K'$（全部 9 行） | §3.3 `eq:matrix`，附录 A.2、A.4 | `sector`、`RN` | C | 🔵 | 🔵 | 同上；Maxima ctensor 独立实现，逐元一致，见 `docs/charged_bh_motion/verification/blind/verif_blind_report.md` |
| `mat_Mx` | 矩阵块四：度规数据列 × Maxwell 行（$qD$ 项） | §3.3 `eq:matrix`，附录 A.4 | `sector`、`RN`、`conv` | C | 🔵 | 🔵 | 同上；Maxima ctensor 独立实现，逐元一致，见 `docs/charged_bh_motion/verification/blind/verif_blind_report.md` |
| `gauge3` | 纯规范检验：生成元给出的列组合落在零空间（表 6） | §3.4，附录 A.5 | `mat_Dg`、`mat_De`、`mat_U`、`mat_Mx` | A | ✅ | ✅ | level2.py；Lean L5；Lean 已证（`lean/ChargedBH/Statement.lean`，Codex 复查通过）：L5（11 条，9 条非平凡） |
| `null` | 可解条件见 `eq:matrixform`、`eq:solv`，未知块秩 5，左零空间 4 维，基 $w_1\dots w_4$ 见 `eq:wnull1`、`eq:wnull2` | §3.3 | `mat_U` | A | ✅ | ✅ | Codex 另行核算；Lean L1、L2；Lean 已证（`lean/ChargedBH/Statement.lean`，Codex 复查通过）：L1、L2a、L2b |
| `master` | 主关系 `eq:master`：$2MD^A-4MD^C+4q\,E^{\rm eff}=w_1s$ | §3.3 | `null`、`mat_Dg`、`mat_De`、`classify` | A | ✅ | ✅ | level2.py；Codex 复跑；Lean L3；Lean 已证（`lean/ChargedBH/Statement.lean`，Codex 复查通过）：L3 |
| `mxfree` | Maxwell 行不给独立约束，$w_2,w_3,w_4$ 为恒等式 | §3.3 | `null`、`mat_Mx`、`mat_U`、`mat_Dg`、`mat_De` | A | ✅ | ✅ | Lean L4；Lean 已证（`lean/ChargedBH/Statement.lean`，Codex 复查通过）：L4 |
| `lor0` | 零阶 Lorentz 力 $M\boldsymbol a=q\boldsymbol E$ 是近区一阶的可解条件 | §3.3 | `master` | A | ✅ | ✅ | Lean L6；Lean 已证（`lean/ChargedBH/Statement.lean`，Codex 复查通过）：L6 |

### 附录 C

| id | 陈述 | 位置 | 依赖 | 类别 | 当前 | 目标 | 依据 |
|---|---|---|---|---|---|---|---|
| `GWcorr` | GW 矩阵 5 个系数的订正（表 8）。Lean 检验的是代数部分：五个印值与本文矩阵各不相同，且换入后通不过纯规范检验；本文值本身的正确性来自 `mat_Dg` | 附录 C.1 | `gauge3`、`mat_Dg` | A | ✅ | ✅ | level1.py；Lean 已证（`lean/ChargedBH/Statement.lean`，Codex 复查通过）：L8、L8nz、L8coef |
| `Gcoef` | 代数引理：Gralla 2012 印出的潮汐系数不满足由方程定出的关系 | 附录 C.2 | `l2tid` | A | ✅ | ✅ | Lean L9 只证这一代数比较；Lean 已证（`lean/ChargedBH/Statement.lean`，Codex 复查通过）：L9 |
| `Gcorr` | Gralla 2012 的三处订正（潮汐系数、规范矢量因子 $M$、$a_{22}$），含原始张量计算与量纲判断 | 附录 C.2 | `Gcoef`、`l2tid`、`L_G12` | C | 🔵 | 🔵 | 第四次独立重算（程序隔离，复算者读过论文，非认知盲算）：潮汐解两系数、$a_{22}$（$c=\tfrac12$，$d=-\tfrac16$，$k=-8$，$g=0$）、规范矢量的因子 $M$ 都一致。另：level1.py、ckpt1_l2.py、ckpt1_a22.py |

### §4 一阶

| id | 陈述 | 位置 | 依赖 | 类别 | 当前 | 目标 | 依据 |
|---|---|---|---|---|---|---|---|
| `gaugedef` | 两种规范变换 `eq:gauge1` 的定义：$h\to h-\mathcal L_\xi g$，$a\to a-\mathcal L_\xi A-\mathrm d\chi$ | §4.1 | — | O | 🏁 | 🏁 | 出发点：定义（2026-12-01 由 `far1` 拆出） |
| `LieA` | 代数引理：$\mathcal L_\xi A=\xi\cdot F+\mathrm d(\xi\cdot A)$（坐标 jet 层面） | §4.1 | `gaugedef` | A | ✅ | ✅ | Lean `lie_A`（`lean/ChargedBH/FirstOrder.lean`）；paper-notes N5(a) 的 SymPy 验算 |
| `far1` | 远区一阶场为点源分布解，等于推迟解加光滑场（引理 B） | §4.1 | `conseq`、`lor0`、`L_micro`、`gaugedef` | E | 📝 | 📝 | — |
| `Sr0` | 远区奇异场的 $r^0$ 项 `eq:Sr0` | §4.1 | `far1`、`L_ZPhad`、`L_Fermi` | C | 🔵 | 🔵 | 由 Hadamard 展开手算。独立核对（2026-12-01，Codex，`docs/charged_bh_motion/verification/verif_sr0_check.md`）：以 ZP 公布的奇异势通式 (6.19) 与电真空 Hadamard 系数 (8.4) 为输入，在 Fermi 同时面独立取出 $r^0$ 阶、降指标、迹反转，五项均一致，含 Lorenz 规范下 $h_{ij}$ 两种结构的分配；ZP 的 Hadamard 系数本身未重新推导。另有交叉检验：由方程定出的系数与独立重算的近区一阶解逐项一致（`match1`） |
| `testbody` | 检验体 Lorentz 力方程的线性化 `eq:testbody`：给定文中列出的联络、红移与场强（含扰动），在零阶方程下一次项即 `eq:testbody` | §4.1 | `L_Fermi` | A | ✅ | ✅ | Lean `testbody`（`lean/ChargedBH/FirstOrder.lean`）。成分本身（Fermi 坐标中的联络与红移、扰动的修正）取自文献与文中，不在 Lean 中 |
| `near1` | 近区一阶解的 $\bar r^0$ 系数 `eq:near1`（$H^A=5q\boldsymbol E$ 等，含磁型） | §4.2 `eq:near1` | `mat_Dg`、`mat_De`、`mat_U`、`mat_Mx`、`lor0` | C | 🔵 | 🔵 | level4_l1.py；Maxima ctensor 独立实现，逐元一致，见 `docs/charged_bh_motion/verification/blind/verif_blind_report.md` |
| `match1` | 近区一阶解与远区奇异场逐项一致：`eq:Sr0` 的电型部分按调和基 `eq:harm` 分解，系数等于近区解的 $H^A$、$H^D+H^F$、$H\prime$；磁型部分按 $(\boldsymbol B\times n)_i$ 的系数对照，$2q$、$M$ 等于近区解的磁宇称系数 | §4.2 `eq:near1-S` | `near1`、`Sr0` | A | ✅ | ✅ | Lean `sr0_harm`（电型）、`sr0_mag`（磁型）（`lean/ChargedBH/FirstOrder.lean`）；两侧的数值（近区解已独立重算，`eq:Sr0` 为手算）作为输入；level4_l1.py |
| `cconst` | 近区一阶场的常数度规 `eq:cconst`：$g_{00}=-(1+a\cdot x)^2$ 在位移点的展开与 $dx^i$ 的变换给出 $-2a\cdot\zeta$、$\dot\zeta_i$ | §4.2 | `near1`、`L_Fermi` | A | ✅ | ✅ | Lean `cconst`（`lean/ChargedBH/FirstOrder.lean`）；近区一阶场分成四部分的说明留在文中 |
| `dataalg` | 代数引理：近区坐标的张量变换与远区场在 $\gamma$ 附近的展开，读出 `eq:DAC` 的 $D^A$、$D^C$ 与 `eq:e2` 的 $E^{\rm eff}$（$E^{\rm eff}$ 由场强 $\bar F_{i0}$ 读出，与背景势的规范无关） | §4.3 | `L_Fermi`、`cconst` | A | ✅ | ✅ | Lean `data_DA`、`pullback_i0`、`data_DC`、`pullback_F`、`data_e`（`lean/ChargedBH/FirstOrder.lean`）；推导见 paper-notes N6。远区场的展开形式（`eq:fermiacc`、正则场的 Taylor 展开）是输入 |
| `data2` | 近区二阶的远区数据只含正则场：奇异场不进入决定运动的那一块 | §4.3 | `far1`、`Sr0`、`L_ZPhad`、`sector`、`dataalg` | E | 📝 | 📝 | 依据 ZP 的 Hadamard 表示：奇异场的 $O(r)$ 项只有 $x^ix^j/s$ 型与 $s$ 乘常数型，在 $h_{00}$、$h_{ij}$、$\mathcal A_0$ 中为偶，在 $h_{0i}$、$\mathcal A_i$ 中静态，再由 (18)–(20) 的宇称与时间反演分类排除 |
| `mono` | 单极修正只重定义 $M$、$q$ | §4.4 | `master` | A | ✅ | ✅ | Lean `mono_coeff`（背景沿参数变化时线性化算子的一次项为 $2\mathcal Q[\delta G,X]$）、`mono_matrix`（$w_1\cdot AD(\delta M,\delta q)\cdot d_0=4(\delta q E-\delta M a)$）；矩阵已独立重算 |
| `w1s` | 源项 `eq:w1s`：$w_1s=2q\,c_{00}\boldsymbol E$（经规范矢量 `eq:xic`） | §4.4，附录 B.1 | `Qid`、`cconst`、`near1`、`master`、`dimpar`、`mono` | C | 🔵 | 🔵 | level4_Q.py、level4_checks.py（恒等式与直接计算两法）；Codex 复跑；Lean L7 检验相消一步；Maxima ctensor 独立实现，逐元一致，见 `docs/charged_bh_motion/verification/blind/verif_blind_report.md` |
| `eom1alg` | 代数引理：把 `eq:DAC`、`eq:e2`、`eq:cconst`、`eq:w1s` 代入 `eq:master` 恰好化成 `eq:eom1` | §4.5 | `master`、`data2`、`cconst`、`w1s`、`lor0` | A | ✅ | ✅ | Codex 复得；Lean L10 只证这一步代入；Lean 已证（`lean/ChargedBH/Statement.lean`，Codex 复查通过）：L10 |
| `eom1` | 一阶运动方程 `eq:eom1`（主结果，物理推导） | §4.5 | `eom1alg`、`data2`、`cconst`、`w1s`、`testbody`、`lor0` | E | 📝 | 📝 | 由上游节点组合而成，本身不做机器检验 |
| `gcov1` | 一阶方程的规范协变 | §4.6 | `eom1` | A | ✅ | ✅ | Lean `gauge_cov`（规范模式满足 `eq:eom1` 的齐次方程，jet 层面，背景取 Fermi 坐标在 $\gamma$ 上的值）与 `gauge_cov_coeff`（耦合项系数换成 $c$ 时残差为 $(c+\tfrac12)qE_i(\mathcal L_\xi g)_{00}$，故只有 $-\tfrac12$ 协变）（`lean/ChargedBH/GaugeCov.lean`）；level4_gauge.py |
| `nolocal` | ZP 局部力全部来自正则场（无自旋带电黑洞） | §4.7 | `dimpar`、`eom1`、`L_ZPloc` | E | 📝 | 📝 | — |
| `limits` | 表 1：各极限下自力部分的形式（$q=0$、$E=0$、度规扰动乘 $G\to0$） | §4.5 | `eom1` | A | ✅ | ✅ | Lean `limits`（`lean/ChargedBH/FirstOrder.lean`）；哪些场是尾场、局部项是否消失属于文中论证 |

### §5 二阶

| id | 陈述 | 位置 | 依赖 | 类别 | 当前 | 目标 | 依据 |
|---|---|---|---|---|---|---|---|
| `dipsol` | 代数引理：磁型三个解满足 `eq:dip-mag`，$H_0=r$ 与降阶第二解（及极端闭式）满足 `eq:dip-ode`，$I_1$ 满足该方程，$q=M$ 时三个不变量的形式；不含 $I_2,I_3$ 各自的方程组 | §5.1，附录 B.2 | `RN` | B | ✅ | ✅ | Codex 代入残差为零；Lean S4–S8（S4 三个磁型解、S5 H₀ 方程与降阶、S6 不变量、S7 代数部分、S8 极端闭式）已写成，待 Codex 复查陈述；Lean 已证（Codex 复查通过）：S4–S8 |
| `dmag` | 磁型扇区只有三个视界正则解，$\chi=0$，$g=2$ `eq:dip-mag`（含完备性与视界条件） | §5.1，附录 B.2 | `dipsol`、`RN` | C | 🔵 | 🔵 | l1_response.py、l1_solve.py；阶段 4 独立复算；Maxima ctensor 独立实现（阶段 4 第一轮），方程与三个解一致，见 `docs/charged_bh_motion/verification/blind/verif_blind2_report.md` |
| `dinv` | 电型规范不变量 $I_1,I_2,I_3$ 为有限多项式 | §5.1，附录 B.2 | `dipsol`、`RN` | C | 🔵 | 🔵 | l1_gauge.py；Codex 代入残差为零；阶段 4 独立复算；Maxima ctensor 独立实现（阶段 4 第一轮），不变量与通解一致，见 `docs/charged_bh_motion/verification/blind/verif_blind2_report.md` |
| `ddecay` | 衰减解 $H_0=r\int D^{-2}$ 在视界发散 `eq:dip-ode` | §5.1，附录 B.2 | `dipsol`、`RN` | E | 🔵 | 🔵 | l1_decaying.py；Codex 检验。方程 `eq:dip-ode` 由盲算方从完整 RN 背景独立推出（$q
eq0$），视界发散的判断也由阶段 4 第一轮盲算方独立分析非 Laurent 解在非极端与极端情形的视界奇性得到，结论与正文一致（`docs/charged_bh_motion/verification/blind/verif_blind2_report.md` V2），2026-11-30 升为 🔵。方程由 Einstein 与 Maxwell 方程的组合得到（正文已订正措辞） |
| `dip0` | 诱导电偶极与磁偶极严格为零（含极端，MP 解释） | §5.1 | `dmag`、`dinv`、`ddecay`、`lor0` | E | 📝 | 📝 | — |
| `Pg` | 电真空中 P 规范存在 | §5.2 | `dip0`、`master`、`L_G12` | E | 📝 | 📝 | — |
| `Rdef` | 二阶正则场定义 `eq:Rdef` | §5.2 | `Pg` | O | 🏁 | 🏁 | 出发点：定义（2026-11-30 由文中论证改归） |
| `mass` | 质量到所需阶不变（通量恒等式加零源） | §5.3 | `hier`、`near1` | C | 🔵 | 🔵 | mass_flux_identity.py、mass_flux_l0.py；Codex 复跑；阶段 4 独立复算；Maxima ctensor 独立实现（阶段 4 第一轮），通量系数与 $(0i)$ 零源一致，见 `docs/charged_bh_motion/verification/blind/verif_blind2_report.md` |
| `g00cubic` | $g_{00}$ 在加速 Fermi 坐标中的三阶系数 `eq:g00cubic` | §5.3 `eq:g00cubic` | `L_Fermi` | A | ✅ | ✅ | fermi_g00_cubic.py（SymPy）、fermi_g00_cubic_schw.py（Schwarzschild 静止观测者的精确 Fermi $g_{00}$ 沿任意方向）；Lean `g00_cubic`、`fermi_riem_E`（`lean/ChargedBH/FermiCubic.lean`）：jet 层面，Riemann 与其协变导数由度规 jet 写成定义，Fermi 形式不确定的三阶分量任意，前提只有 Riemann 张量的代数对称性 |
| `eom2x` | 二阶运动方程的显式形式：`eq:LP`（算子 $\mathcal K_i$、$\mathcal P_i$）、`eq:eom2x`（方程）、`eq:NZZ`、`eq:NZh`、`eq:Nhh`（三块二次项）；Lorentz 力方程在正则场中展开到 $\lambda^2$（加速 Fermi 坐标） | §5.3 `eq:LP`、`eq:eom2x`、`eq:NZZ`、`eq:NZh`、`eq:Nhh` | `eom2`、`testbody`、`L_Fermi`、`g00cubic` | C | ✅ | ✅ | Lean `eom2x`、`eom2x_c0`、`eom2x_c1`、`nzz_nabla`、`eom2x_inverse`、`eom2x_sqrt`（`lean/ChargedBH/Eom2.lean`；后两条证明展开所用的逆度规与平方根确满足定义式）：截断代数中展开坐标时 Lorentz 力方程，$\lambda^2$ 系数等于正文，$\lambda^1$ 即 `eq:eom1`；前提只有零阶方程与 Riemann 对称性。另：eom2_explicit_derive.py（SymPy 展开）、eom2_explicit_verify.py（与写出的式子逐项一致，用到 $M\boldsymbol a=q\boldsymbol E$ 与 Riemann 对称性；背景系数含 $\dot R_{0jik}$；$q=0$ 真空极限不用 $M\boldsymbol a=q\boldsymbol E$ 单独核对；Codex 复查补出 $\tfrac23\dot R_{0jik}Z^jZ^k$；$g_{00}$ 三阶系数 `eq:g00cubic` 由 fermi_g00_cubic.py 推出，fermi_g00_cubic_schw.py 用 Schwarzschild 静止观测者的精确 Fermi $g_{00}$ 沿任意方向核对）；$\lambda^1$ 给出 `eq:eom1`；P 规范、$Z=0$ 时化为 $\mathcal P[j^{\rm H},k^{\rm H}]=0$ |
| `eom2vac` | 真空背景中二阶运动由 `eq:eom2` 给出 | §5.3–5.4 | `Rdef`、`Pg`、`mass`、`L_G12`、`vacprem` | E | 📝 | 📝 | — |
| `eom2ev` | 一般电真空中二阶运动由 `eq:eom2` 给出（以归属原则为前提） | §5.3、§5.5 | `Rdef`、`Pg`、`mass`、`L_G12`、`evprem` | E | 📝 | 📝 | — |
| `eom2` | 二阶结论汇总：`eq:eom2`，真空直接确立，电真空以归属原则为前提 | §5.3，第 5 节末小结 | `eom2vac`、`eom2ev` | E | 📝 | 📝 | 汇总节点，两条路径各自成立 |
| `ck15` | 真空 $m=3$ 条件 `eq:ck15`、`eq:ck15a2` | §5.4，附录 B.3 | `master`、`RN` | C | 🔵 | 🔵 | ckpt15_l1.py、ckpt15_l1_order3.py、ckpt15_analyse3.py（对 $M,q$ 符号求解）；Codex 数值行空间检验；阶段 4 独立复算；Maxima ctensor 独立实现（阶段 4 第一轮），$q\neq0$ 时三阶条件按行空间一致，含 $\boldsymbol a_2$ 的条件即 `eq:ck15`；$q=0$ 尚未单独消元，见 `docs/charged_bh_motion/verification/blind/verif_blind2_report.md` |
| `ck15alg` | 代数引理：`eq:ck15` 的规范依赖抵消，`h_E=h_F=0` 时化为 `eq:ck15a2`，且 `eq:ck15a2` 即主关系（S1–S3） | §5.4 | `ck15`、`master` | A | ✅ | ✅ | Lean S1–S3 已写成，待 Codex 复查陈述；Lean 已证（Codex 复查通过）：S1–S3 |
| `massalg` | 代数引理：给定通量系数与 ADM 质量，源为零推出质量不变（S11） | §5.3 | `mass` | A | ✅ | ✅ | Lean S11 已写成，待 Codex 复查陈述；Lean 已证（Codex 复查通过）：S11 |
| `crosscert` | 代数引理：盲算三阶双线性方程组中五条不含源的方程线性组合出 $a_2$ 条件（S12 证书） | §5.5，附录 B.4 | `cross0` | A | ✅ | ✅ | Lean S12 已写成，待 Codex 复查陈述；Lean 已证（Codex 复查通过）：S12 |
| `vacprem` | 真空中前提成立，近区无局部项 | §5.4 | `ck15`、`master` | E | 📝 | 📝 | — |
| `l2tid` | $\ell=2$ 潮汐解与已知闭式解一致 | §5.4，附录 B.3 | `RN` | C | 🔵 | 🔵 | ckpt15_l2.py、rn_l2_known_*.py；与 Cardoso 等 2017、Rai–Santoni 2024 一致；阶段 4 第一轮（V2）独立求解并比较；Maxima ctensor 独立实现（阶段 4 第一轮），通解经规范参数映射后十组系数一致，见 `docs/charged_bh_motion/verification/blind/verif_blind2_report.md` |
| `cross0` | 背景场与物体一阶场的交叉项为零（电、磁、加速度，静态） | §5.5，附录 B.4 | `dip0`、`ck15` | C | 🔵 | 🔵 | ck2nz.py；阶段 4 独立复算；Maxima ctensor 独立实现（阶段 4 第二轮）：$\boldsymbol a_2$ 的运动条件逐系数一致、无双线性源，另 18 条条件一致；三条 Maxwell 辅助条件（约束远区 $r^2$ 数据，不进入 $a_2$）因低阶场代表不同尚未做规范映射，见 `docs/charged_bh_motion/verification/blind/verif_blind3_report.md` |
| `bgX` | 只含背景项 $X\neq0$（静态轴对称纯电），12 个规范生成元下不变 | §5.5，附录 B.4 | `dip0`、`ck15` | C | 🔵 | 🔵 | 第五次独立重算（全新代理，认知盲算）：$X$ 作为背景数据的表达式与我们从头重跑的结果逐项相同；12 个生成元下含 $a_2$ 的条件全部不变（变体 N 与 R）；另：ckpt2_axi.py --light、ck2iii_struct.py、ck2iii_gauge.py |
| `mpX` | MP 检验：朴素约定下 $X\neq0$，$X$ 依赖约定 | §5.5，附录 B.4 | `bgX` | C | 🔵 | 🔵 | 第五次独立重算（全新代理，认知盲算）：$L=3,5,9$ 的 $X/M^3$ 为 $-\tfrac{221}{20480}$、$-\tfrac{19}{14580}$、$-\tfrac{47}{500000}$，与正文逐个相同；另：ck2iii_mp.py；Codex 复现三个分数 |
| `evprem` | 一般电真空中前提成立（依赖归属原则） | §5.5，表 3 | `cross0`、`bgX`、`mpX`、`A_Prule`、`A_ext` | E | 📝 | 📝 | — |
| `gdiff` | 与 Gralla 正则场定义之差 `eq:ck2C` | §5.6 | `eom2`、`L_G12` | A | ✅ | ✅ | Lean `gralla_diff`（`lean/ChargedBH/GaugeCov.lean`）：jet 层面，$\xi$ 的各阶导数任意，H 场取 P 规范在 $\gamma$ 附近的形式，只用 $M\boldsymbol a_1=q\boldsymbol f$ 及其时间导数；ck2_corrections.py |
| `l0mass` | 近区二阶 $\ell=0$ 响应：有效质量解释不成立 | 附录 B.5 | `dip0` | C | 🔵 | 🔵 | 第四次独立重算（程序隔离，复算者读过论文，非认知盲算）：在同一一阶规范下常数项与我们的程序一致；附录 B.5 补写规范的剩余自由度与 Misner–Sharp 的平均方式。另：mass2_*.py；Codex 复现四个常数项 |

### §6 精确解

| id | 陈述 | 位置 | 依赖 | 类别 | 当前 | 目标 | 依据 |
|---|---|---|---|---|---|---|---|
| `ABinvalg` | 代数引理：给定棒上 $\kappa_1(c)$ 的公式，在平衡条件与 $\sigma_1^2$ 关系下 $\kappa_1(c)=\kappa_1(0)$（在分母不为零的参数范围内，对任意 $\varepsilon$ 精确）；棒中点 $\sigma_1/\kappa_1$ 化为正文 `eq:rplus` 的 $\mathcal D^2/(\ell^2-\sigma_2^2+\varpi^2)$ | §6.1 `eq:rplus` | `L_AB` | A | ✅ | ✅ | Lean `ab_kappa_const`、`ab_rplus`（`lean/ChargedBH/ABHorizon.lean`），多项式证书由 SymPy 求出 |
| `ABinv` | AB 解的不变量表述：棒上 $\kappa_1$ 的公式（由度规函数取极限）、$\kappa_1A_1=4\pi\sigma_1$、$r_+$、$\mu$、$N$ 的定义；$\kappa_1$ 沿视界为常数 | §6.1 `eq:rplus` | `L_AB`、`ABinvalg` | C | ✅ | ✅ | Lean `ab_kappa_ratio`、`ab_kappa_rod`（`lean/ChargedBH/ABHorizon.lean`）：由 AB 原文式 (5)(7) 的 $H$、$f$ 推出棒上 $\kappa_1$ 的公式，前提为 $\kappa^2=\lim H/(\rho^2f)$；与 `ABinvalg` 合起来覆盖本节点的代数。另：ab_invariants.py（$\kappa^2=\lim H/(\rho^2f)$，在 Schwarzschild 上核对）、ab_numeric.py；Codex 复跑。“为常数”与 $r_+^2$ 的代数在 `ABinvalg` 中由 Lean 证明；公式的推导与面积关系不在 Lean 中 |
| `Bon0` | 检验体极限回到 Bonnor 条件（`eq:Bexp` 零阶 $B=1$） | §6.1 | `ABinv`、`L_Bonnor` | A | ✅ | ✅ | Lean `bonnor_limit`（`lean/ChargedBH/ABExact.lean`）：在 ab_closed2.py 的有理参数化下，由平衡条件一阶解与各量首项（`Real.sqrt`）算出 $B_0=1$。AB 解本身、不变量定义与首项的读出不在 Lean 中；ab_numeric.py |
| `B1` | $B_1$ 闭式 `eq:ABB1` | §6.1 | `ABinv` | A | ✅ | ✅ | Lean `ab_B1`（`lean/ChargedBH/ABExact.lean`）：各量的一阶系数按积、商与 $\sqrt x$ 的求导规则写成定义，平衡条件解到二阶，Lean 检验由这些定义导出 `eq:ABB1` 的有理恒等式；求导规则及其应用（这些定义确是各量关于 $\varepsilon$ 的导数）未形式化。AB 解与不变量定义不在 Lean 中；ab_closed2.py（解析与 60 位数值一致）；Codex 复现 |
| `B2` | $B_2$ 数值，MP 处线性消失 | §6.1、§6.4 | `ABinv` | D | 🔵 | 🔵 | 第五次独立重算（全新代理，认知盲算，`docs/charged_bh_motion/verification/blind/verif_blind5_report.md`）：$B_1$ 在四个参数点与 `eq:ABB1` 逐位一致；$B_2/(e_2-m_2)$ 在 $R=11,21,41,81$ 的极限为 2.904、2.4255、2.2063、2.1016，与正文一致；另：ab_B2_mp_slope.py |
| `T1` | 一阶检验：检验体在正则场中静止（静态），偏差 `eq:Tdef` | §6.2 `eq:Tdef` | `ABinv`、`eom1` | D | 🔵 | 🔵 | ab_first_num.py；第四次独立重算（程序隔离，复算者读过论文，非认知盲算）（2026-12-02，`docs/charged_bh_motion/verification/blind/verif_blind4_report.md`）：$T/\varepsilon=0.146334\ldots$、$T/\varepsilon^2=-0.059772\ldots$，与我们一致 |
| `naive` | 朴素切分：$\Delta\to0.0049$，MP 检验失败 | §6.3 | `ABinv` | D | 🔵 | 🔵 | ab_second_num.py；第四次独立重算（程序隔离，复算者读过论文，非认知盲算）：$\Delta=0.011003\ldots$，MP 极限 $0.0049314\ldots$，与我们一致 |
| `psi` | $\psi$ 切分：MP 极限严格闭合，非极端残余 | §6.3、图 3 | `ABinv` | D | 🔵 | 🔵 | ab_rule3p.py、ab_mp_limit.py；第四次独立重算（程序隔离，复算者读过论文，非认知盲算）：$\Delta'=4.563942\ldots\times10^{-4}$，与 `eq:Deltapfull` 一致，趋近极端的幂次为 2 |
| `fifth` | 剩余量的闭式 `eq:Deltapfull` 与大距离首项系数 1/5 `eq:Deltap`（🔵 限六个有理 $e_2$，$R$ 依赖精确推出；一般 $e_2$ 的闭式是归纳，尚无符号 $e_2$ 推导） | §6.3 | `psi` | D | 🔵 | 🔵 | ab_rule3p_asym.py（数值外推）；阶段 5 符号推导 ab_fifth_symbolic.py（截断级数，精确有理运算，CC 自写，非盲算）：六个有理 $Q$ 下 $l$ 取符号得精确闭式，$R^{-3}$ 系数均为 $(Q^2-1)^2/5$；在 $Q=3/2,R=11$ 与数值程序 18 位一致；一般 $Q$ 的闭式由点值归纳，另在三个新点精确检验（ab_fifth_check.py） |
| `r2L` | 近极端检验体拉氏量 `eq:r2L`：检验体拉氏量在 $\eta=\delta=v^2=0$ 处的值与三个一阶偏导数 | §6.4 | `L_FE`、`L_Bonnor` | B | ✅ | ✅ | Lean `r2L_zero`、`r2L_kinetic`、`r2L_delta`、`r2L_eta`（`lean/ChargedBH/NearExtremal.lean`）；拉氏量的形式是出发点，二阶余项不在 Lean 中；r2_testbody.py；Codex 独立展开验证势能项 |
| `nearext` | 近极端无新主导阶结构（静态检验体近似） | §6.4 | `B1`、`B2`、`r2L` | E | 📝 | 📝 | — |

## 依赖图

竖排的依赖图见 [`verif_blueprint.pdf`](verif_blueprint.pdf)（矢量图，可任意放大），下面是同一张图的位图预览。图中只画传递约简后的边，对假设与文献的依赖不画箭头，写在节点内的“依据”一行。完整依赖以上面的节点表为准。

![结论依赖图](verif_blueprint.png)

## 节点与论文的对应

按论文中的先后（中文版页码，同页按方程编号）列出每个节点在论文中的位置，前提与文献等没有页码的节点排在最前。小节标题取自中文版，方程编号与页码由 `paper_cn.aux`、`paper_en.aux` 读出（两版方程编号相同）。“页码”一栏写“中文版 / 英文版”，有方程时取方程所在页，否则取小节首页。没有对应小节或方程的节点（例如文献前提）只列文中位置。

“状态”一栏的色块与依赖图的填色对应（填色 = 当前状态）：🟪 出发点，🟥 假设，⬜ 文献，🟨 文中论证，🟧 只有我们的程序算过，🟦 独立复算，🟩 Lean 已证。

“能否进 Lean”一栏说明每个节点为什么能或不能写成 Lean 定理。理由见文档开头“Lean 形式化的现状与限制”，以及 `docs/charged_bh_motion/verification/verif_plan.md` 的“文中论证节点的再分类”。

| 节点 | 状态 | 内容 | 论文中的位置 | 方程 | 页码（中 / 英） | 能否进 Lean |
|---|---|---|---|---|---|---|
| `A_fam` | 🟥 假设 | 解族存在且光滑，远区各阶扰动存在，匹配渐近展开成立 | 2.2 解族与标度；2.3 三条极限假设 | — | 8 / 8 | 不证明：假设 |
| `conv` | 🟪 出发点 | 场方程与约定 式 (1)、式 (2)、式 (3) | 2.1 约定与场方程 | (1) `eq:T`、(2) `eq:EMdef`、(3) `eq:EM` | 8 / 8 | 不需要：定义或约定 |
| `scaling` | 🟨 文中论证 | 常数标度对称把解映为解 式 (4)，近区场仍满足场方程 | 2.2 解族与标度 | (4) `eq:scaling-sym` | 8 / 8 | 部分：逐点代数已证（`scalealg`）；从一点回到整个场留在文中 |
| `scaled` | 🟪 出发点 | 近区场的定义 式 (5) | 2.2 解族与标度 | (5) `eq:scaled` | 8 / 8 | 不需要：定义或约定 |
| `scalealg` | 🟩 Lean 已证 | 代数引理：在 $(g,A)\to(c^2g,cA)$ 下联络、Ricci、Einstein 张量与 $4\pi T$ 不变，$\nabla_bF^{ab}$ 乘 $c^{-3}$，故场方程在每一点被保持；式 (6) 中的分量缩放（坐标变换的 $\lambda$ 因子与场的缩放相消）。均在坐标 jet 层面，场的取值点对应与从一点回到整个场留在文中 | 2.2 解族与标度 | (6) `eq:scaled-comp` | 8 / 8 | 已证 |
| `A_GW` | 🟥 假设 | GW 型三条极限假设 (i)–(iii)，以 $(g,A)$ 表述，含电磁规范光滑性与零磁荷 | 2.3 三条极限假设 | — | 9 / 9 | 不证明：假设 |
| `conseq` | 🟨 文中论证 | 直接推论：背景光滑，一阶远区至多 $1/r$，近区零阶稳态渐近平直 式 (7)、式 (8) | 2.4 直接推论 | (7) `eq:beta-exp`、(8) `eq:nearzone-bg` | 10 / 10 | 否：由假设 (iii) 的光滑性推出带余项的展开 (7) 并读出近区零阶 (8) 的稳态性，是分析（Taylor 余项与极限）。Mathlib 有一元和多元的 Taylor 公式（多元为积分余项），但把 (iii) 在角点 $(\alpha,\beta)=(0,0)$ 的联合光滑性转成本文所需、对角度与时间一致的展开和余项估计，还要在其上自建大量分析，代价大、风险低 |
| `ordalg` | 🟩 Lean 已证 | 代数引理：代入 $\alpha=\lambda\bar r$、$\beta=1/\bar r$ 后 $\lambda^j r^{i-j}$ 化为 $\lambda^i\bar r^{i-j}$，即 式 (9) 到 式 (10) 的重新编号（有限截断） | 2.4 直接推论 | (9) `eq:double-exp`、(10) `eq:double-near` | 10 / 10 | 已证 |
| `ordmatch` | 🟨 文中论证 | 远近区阶次对应：双重渐近展开 式 (9) 逐有限阶成立，并在近区写成 式 (10) | 2.4 直接推论 | (9) `eq:double-exp`、(10) `eq:double-near` | 10 / 10 | 部分已证：(9)→(10) 的代入在 `ordalg` 中证明（有限截断）。逐有限阶成立的双重渐近展开 (9) 由假设 (iii) 的光滑性给出，属分析（理由同 `conseq`） |
| `A_H` | 🟥 假设 | 假设 (H)：近区零阶为严格次极端 KN，取 $\bar a=0$ 即 RN | 2.5 黑洞的附加假设 | — | 11 / 11 | 不证明：假设 |
| `L_KN` | ⬜ 文献 | KN 的多极结构：相对质心电偶极为零、$g=2$；电真空黑洞唯一性 | 2.5 黑洞的附加假设 | — | 11 / 11 | 不证明：文献结果 |
| `ordH` | 🟨 文中论证 | 多极量级计数：自旋与偶极进入一阶，诱导偶极 $(\lambda M)^3F$ 进入二阶 | 2.5 黑洞的附加假设 | — | 11 / 11 | 否：量级估计依赖解族的光滑性与标度 |
| `classify` | 🟨 文中论证 | 输入分为远区数据与未知齐次项，可解条件为必要条件 | 3.1 近区的逐阶方程 | — | 15 / 15 | 部分已证：“可解条件是解存在的必要条件”的代数在 `solv_necessary` 中证明（由 $w_1U=0$ 消去未知项）。输入按阶次对应分为数据与未知项，依赖解族的光滑性（分析） |
| `L_Fermi` | ⬜ 文献 | 加速 Fermi 坐标中的背景度规展开，及背景势的规范 | 3.1 近区的逐阶方程 | (11) `eq:fermiacc`、(12) `eq:Abg` | 15 / 15 | 不证明：文献结果 |
| `nearexp` | 🟪 出发点 | 近区展开 式 (13) 的系数 $\bar G^{(m)}$ 与场方程展开 式 (15) 中 $\mathcal E^{(1)}$、$\mathcal Q$、$\mathcal C$ 的定义 | 3.1 近区的逐阶方程 | (13) `eq:nearexp`、(15) `eq:Eexpand` | 15 / 15 | 不需要：定义或约定 |
| `RNalg` | 🟩 Lean 已证 | 代数引理：各向同性坐标中 RN 闭式（$r=\bar r+M+(M^2-q^2)/(4\bar r)$）展开到 $1/\bar r^2$ 即 式 (14)，差为 $\bar r^{-3}$ 乘正则有理式 | 3.1 近区的逐阶方程 | (14) `eq:RN` | 15 / 15 | 已证 |
| `RN` | 🟦 独立复算 | RN 各向同性展开 式 (14) 与线性阶背景 式 (17) | 3.1 近区的逐阶方程 | (14) `eq:RN`、(17) `eq:bgOM` | 15 / 15 | 部分已证：闭式展开到 $1/\bar r^2$ 的代数在 `RNalg` 中证明；闭式本身是已知解，已独立重算 |
| `hieralg` | 🟩 Lean 已证 | 代数引理：把 $\delta=\lambda G_1+\lambda^2G_2+\lambda^3G_3$ 代入 式 (15)，$\lambda$、$\lambda^2$、$\lambda^3$ 的系数即 式 (16) 三行（含对称性给出的因子 2），其余为 $\lambda^4$ 乘多项式 | 3.1 近区的逐阶方程 | (15) `eq:Eexpand`、(16) `eq:hier` | 15 / 15 | 已证 |
| `hier` | 🟩 Lean 已证 | 逐阶近区方程 式 (16)：若截断到三阶的近区场使 式 (15) 左边为 $O(\lambda^4)$，则各阶系数为零（渐近展开的唯一性） | 3.1 近区的逐阶方程 | (16) `eq:hier`、(15) `eq:Eexpand` | 15 / 15 | 已证（`hier_unique`），以 $O(\lambda^4)$ 为前提；前提来自展开的存在与余项，属分析（见 `nearexp`） |
| `harmalg` | 🟩 Lean 已证 | 代数引理：式 (18) 中 $\ell=1$ 电宇称结构的完备性（标量、矢量、对称张量；系数张量在无穷小转动下不变、$|n|=1$），式 (20) 同理 | 3.2 决定运动的那一块 | (18) `eq:harm`、(20) `eq:block-output` | 16 / 17 | 已证 |
| `sector` | 🟨 文中论证 | 约化到 $\ell=1$ 电型时间偶块 式 (18)、式 (19)、式 (20) | 3.2 决定运动的那一块 | (18) `eq:harm`、(19) `eq:block-input`、(20) `eq:block-output` | 16 / 17 | 部分已证：(18) 的结构完备性与 (20) 的形式在 `harmalg` 中证明（Lean `harm_*`）。(19) 中远区数据为 $\bar x$ 的多项式来自远区场的光滑性（分析）；各块互不混合依赖线性化算子与转动、反射、时间反演对易（在 Lean 中需要在函数空间上表述算子的对称性，未做） |
| `mxfree` | 🟩 Lean 已证 | Maxwell 行不给独立约束，$w_2,w_3,w_4$ 为恒等式 | 3.3 系数矩阵与可解条件 | — | 17 / 18 | 已证 |
| `lor0` | 🟩 Lean 已证 | 零阶 Lorentz 力 $M\boldsymbol a=q\boldsymbol E$ 是近区一阶的可解条件 | 3.3 系数矩阵与可解条件 | — | 17 / 18 | 已证 |
| `mat_Dg` | 🟦 独立复算 | 矩阵块一：度规数据列 $D^A,D^C,D^E,D^F$ × Einstein 行 | 3.3 系数矩阵与可解条件 | (21) `eq:matrix` | 17 / 18 | 原则上可以，未做：近区场随 $\bar r$ 变化，需在 Laurent 多项式上建立求导、球谐投影与逐阶求解（一点处的曲率已进 Lean，障碍不在曲率本身），工作量大。已独立重算 |
| `mat_De` | 🟦 独立复算 | 矩阵块二：电磁数据列 $E^0,E^C$（全部 9 行） | 3.3 系数矩阵与可解条件 | (21) `eq:matrix` | 17 / 18 | 原则上可以，未做：近区场随 $\bar r$ 变化，需在 Laurent 多项式上建立求导、球谐投影与逐阶求解（一点处的曲率已进 Lean，障碍不在曲率本身），工作量大。已独立重算 |
| `mat_U` | 🟦 独立复算 | 矩阵块三：未知列 $H,\dot K,H',\dot K'$（全部 9 行） | 3.3 系数矩阵与可解条件 | (21) `eq:matrix` | 17 / 18 | 原则上可以，未做：近区场随 $\bar r$ 变化，需在 Laurent 多项式上建立求导、球谐投影与逐阶求解（一点处的曲率已进 Lean，障碍不在曲率本身），工作量大。已独立重算 |
| `mat_Mx` | 🟦 独立复算 | 矩阵块四：度规数据列 × Maxwell 行（$qD$ 项） | 3.3 系数矩阵与可解条件 | (21) `eq:matrix` | 17 / 18 | 原则上可以，未做：近区场随 $\bar r$ 变化，需在 Laurent 多项式上建立求导、球谐投影与逐阶求解（一点处的曲率已进 Lean，障碍不在曲率本身），工作量大。已独立重算 |
| `null` | 🟩 Lean 已证 | 可解条件见 式 (22)、式 (23)，未知块秩 5，左零空间 4 维，基 $w_1\dots w_4$ 见 式 (24)、式 (25) | 3.3 系数矩阵与可解条件 | (22) `eq:matrixform`、(23) `eq:solv`、(24) `eq:wnull1`、(25) `eq:wnull2` | 17 / 18 | 已证 |
| `master` | 🟩 Lean 已证 | 主关系 式 (26)：$2MD^A-4MD^C+4q\,E^{\rm eff}=w_1s$ | 3.3 系数矩阵与可解条件 | (26) `eq:master` | 17 / 18 | 已证 |
| `gauge3` | 🟩 Lean 已证 | 纯规范检验：生成元给出的列组合落在零空间（表 6） | 3.4 纯规范扰动的检验 | — | 19 / 19 | 已证 |
| `dimpar` | 🟨 文中论证 | 对无自旋带电黑洞，决定运动的块中近区不产生不含远区数据的项（量纲、宇称、时间反演） | 3.5 量纲与宇称：哪些项能进入 | — | 19 / 20 | 部分已证：宇称与时间反演的乘法表 `parity_table`。各类近区一阶场的宇称归属、线性化算子与二次项保持宇称、量纲计数中的阶次约束是结构性论证，留在文中 |
| `Qid` | 🟩 Lean 已证 | 微分同胚恒等式 式 (27)：$\mu_1\mu_2$ 系数为 $\mathcal E^{(1)}[\mathcal L_\xi G_2]+2\mathcal Q[\mathcal L_\xi G_0,G_2]$，由协变性为零 | 3.6 二次项与微分同胚恒等式 | (27) `eq:Qident` | 20 / 20 | 已证 |
| `L_micro` | ⬜ 文献 | normally hyperbolic 方程组的奇异性传播（偏振集沿零双特征线） | 4.1 远区一阶场与检验体的答案 | — | 21 / 21 | 不证明：文献结果 |
| `L_ZPhad` | ⬜ 文献 | 耦合问题的 Hadamard 表示与 DW 奇异场的局部结构 | 4.1 远区一阶场与检验体的答案；4.3 近区二阶的远区数据 | — | 21 / 21 | 不证明：文献结果 |
| `LieA` | 🟩 Lean 已证 | 代数引理：$\mathcal L_\xi A=\xi\cdot F+\mathrm d(\xi\cdot A)$（坐标 jet 层面） | 4.1 远区一阶场与检验体的答案 | — | 21 / 21 | 已证 |
| `far1` | 🟨 文中论证 | 远区一阶场为点源分布解，等于推迟解加光滑场（引理 B） | 4.1 远区一阶场与检验体的答案 | — | 21 / 21 | 否：微局部分析（引理 B） |
| `gaugedef` | 🟪 出发点 | 两种规范变换 式 (28) 的定义：$h\to h-\mathcal L_\xi g$，$a\to a-\mathcal L_\xi A-\mathrm d\chi$ | 4.1 远区一阶场与检验体的答案 | (28) `eq:gauge1` | 21 / 21 | 不需要：定义或约定 |
| `Sr0` | 🟦 独立复算 | 远区奇异场的 $r^0$ 项 式 (29) | 4.1 远区一阶场与检验体的答案 | (29) `eq:Sr0` | 21 / 21 | 否：Hadamard 展开的手算，是计算而非代数，应独立核对（与 ZP 对照，或盲算）而非进 Lean |
| `testbody` | 🟩 Lean 已证 | 检验体 Lorentz 力方程的线性化 式 (30)：给定文中列出的联络、红移与场强（含扰动），在零阶方程下一次项即 式 (30) | 4.1 远区一阶场与检验体的答案 | (30) `eq:testbody` | 21 / 21 | 已证 |
| `cconst` | 🟩 Lean 已证 | 近区一阶场的常数度规 式 (33)：$g_{00}=-(1+a\cdot x)^2$ 在位移点的展开与 $dx^i$ 的变换给出 $-2a\cdot\zeta$、$\dot\zeta_i$ | 4.2 近区一阶解 | (33) `eq:cconst` | 22 / 23 | 已证 |
| `match1` | 🟩 Lean 已证 | 近区一阶解与远区奇异场逐项一致：式 (29) 的电型部分按调和基 式 (18) 分解，系数等于近区解的 $H^A$、$H^D+H^F$、$H\prime$；磁型部分按 $(\boldsymbol B\times n)_i$ 的系数对照，$2q$、$M$ 等于近区解的磁宇称系数 | 4.2 近区一阶解 | (32) `eq:near1-S`、(29) `eq:Sr0`、(18) `eq:harm` | 23 / 24 | 已证 |
| `near1` | 🟦 独立复算 | 近区一阶解的 $\bar r^0$ 系数 式 (31)（$H^A=5q\boldsymbol E$ 等，含磁型） | 4.2 近区一阶解 | (31) `eq:near1` | 23 / 23 | 原则上可以，未做：近区场随 $\bar r$ 变化，需在 Laurent 多项式上建立求导、球谐投影与逐阶求解（一点处的曲率已进 Lean，障碍不在曲率本身），工作量大。已独立重算 |
| `data2` | 🟨 文中论证 | 近区二阶的远区数据只含正则场：奇异场不进入决定运动的那一块 | 4.3 近区二阶的远区数据 | — | 24 / 24 | 否：依据 ZP 的 Hadamard 表示的结构与对称性分类的论证；读出数据的代数在 `dataalg` 中证明 |
| `mono` | 🟩 Lean 已证 | 单极修正只重定义 $M$、$q$ | 4.4 源项 | — | 24 / 25 | 已证：`mono_coeff`、`mono_matrix`；数据块即线性化算子中对 $M$、$q$ 线性的部分，按矩阵的定义成立 |
| `dataalg` | 🟩 Lean 已证 | 代数引理：近区坐标的张量变换与远区场在 $\gamma$ 附近的展开，读出 式 (34) 的 $D^A$、$D^C$ 与 式 (35) 的 $E^{\rm eff}$（$E^{\rm eff}$ 由场强 $\bar F_{i0}$ 读出，与背景势的规范无关） | 4.3 近区二阶的远区数据 | (34) `eq:DAC`、(35) `eq:e2` | 24 / 24 | 已证 |
| `w1s` | 🟦 独立复算 | 源项 式 (37)：$w_1s=2q\,c_{00}\boldsymbol E$（经规范矢量 式 (36)） | 4.4 源项；B.1 一阶源项的直接计算 | (37) `eq:w1s`、(36) `eq:xic` | 24 / 25 | 原则上可以，未做：近区场随 $\bar r$ 变化，需在 Laurent 多项式上建立求导、球谐投影与逐阶求解（一点处的曲率已进 Lean，障碍不在曲率本身），工作量大。已独立重算 |
| `limits` | 🟩 Lean 已证 | 表 1：各极限下自力部分的形式（$q=0$、$E=0$、度规扰动乘 $G\to0$） | 4.5 运动方程 | — | 25 / 26 | 已证 |
| `eom1alg` | 🟩 Lean 已证 | 代数引理：把 式 (34)、式 (35)、式 (33)、式 (37) 代入 式 (26) 恰好化成 式 (38) | 4.5 运动方程 | (34) `eq:DAC`、(35) `eq:e2`、(33) `eq:cconst`、(37) `eq:w1s`、(26) `eq:master`、(38) `eq:eom1` | 25 / 26 | 已证 |
| `eom1` | 🟨 文中论证 | 一阶运动方程 式 (38)（主结果，物理推导） | 4.5 运动方程 | (38) `eq:eom1` | 25 / 26 | 汇总节点，由上游组合而成 |
| `L_ZPloc` | ⬜ 文献 | ZP 正则场局部项系数（$\tfrac53M^2\boldsymbol E\times\boldsymbol B$、$qM(11-2q^2/M^2)\dot{\boldsymbol E}$） | 4.7 与 ZP、LFW 的比较：近区不产生局部力 | — | 26 / 27 | 不证明：文献结果 |
| `gcov1` | 🟩 Lean 已证 | 一阶方程的规范协变 | 4.6 规范协变的检验 | — | 26 / 27 | 已证 |
| `nolocal` | 🟨 文中论证 | ZP 局部力全部来自正则场（无自旋带电黑洞） | 4.7 与 ZP、LFW 的比较：近区不产生局部力 | — | 26 / 27 | 否：论证 |
| `dinv` | 🟦 独立复算 | 电型规范不变量 $I_1,I_2,I_3$ 为有限多项式 | 5.1 近区一阶解对 M、q 精确：诱导偶极为零；B.2 诱导偶极 | — | 28 / 29 | 原则上可以，未做：近区场随 $\bar r$ 变化，需在 Laurent 多项式上建立求导、球谐投影与逐阶求解（一点处的曲率已进 Lean，障碍不在曲率本身），工作量大。已独立重算 |
| `dip0` | 🟨 文中论证 | 诱导电偶极与磁偶极严格为零（含极端，MP 解释） | 5.1 近区一阶解对 M、q 精确：诱导偶极为零 | — | 28 / 29 | 否：解的完备性与视界正则性 |
| `dipsol` | 🟩 Lean 已证 | 代数引理：磁型三个解满足 式 (39)，$H_0=r$ 与降阶第二解（及极端闭式）满足 式 (40)，$I_1$ 满足该方程，$q=M$ 时三个不变量的形式；不含 $I_2,I_3$ 各自的方程组 | 5.1 近区一阶解对 M、q 精确：诱导偶极为零；B.2 诱导偶极 | (39) `eq:dip-mag`、(40) `eq:dip-ode` | 28 / 29 | 已证 |
| `dmag` | 🟦 独立复算 | 磁型扇区只有三个视界正则解，$\chi=0$，$g=2$ 式 (39)（含完备性与视界条件） | 5.1 近区一阶解对 M、q 精确：诱导偶极为零；B.2 诱导偶极 | (39) `eq:dip-mag` | 28 / 29 | 否：计算部分是线性化 Einstein–Maxwell 方程的张量计算，完备性与视界条件是分析 |
| `ddecay` | 🟦 独立复算 | 衰减解 $H_0=r\int D^{-2}$ 在视界发散 式 (40) | 5.1 近区一阶解对 M、q 精确：诱导偶极为零；B.2 诱导偶极 | (40) `eq:dip-ode` | 28 / 29 | 否：$r\int D^{-2}$ 在视界发散的分析判断（积分的发散），Mathlib 原则上可做但需自建。已有第一轮盲算方的独立分析 |
| `A_Prule` | 🟥 假设 | 二阶只含背景的局部项归入奇异场（P 规范归属原则） | 5.2 P 规范与二阶世界线；5.5 一般电真空：近区验证与它的范围 | — | 30 / 31 | 不证明：假设 |
| `L_G12` | ⬜ 文献 | Gralla 2012 的 P 规范构造与二阶规范论证 | 5.2 P 规范与二阶世界线；5.3 协变论证：二阶运动方程 | — | 30 / 31 | 不证明：文献结果 |
| `Pg` | 🟨 文中论证 | 电真空中 P 规范存在 | 5.2 P 规范与二阶世界线 | — | 30 / 31 | 否：存在性论证 |
| `mass` | 🟦 独立复算 | 质量到所需阶不变（通量恒等式加零源） | 5.3 协变论证：二阶运动方程 | — | 30 / 32 | 原则上可以，未做：近区场随 $\bar r$ 变化，需在 Laurent 多项式上建立求导、球谐投影与逐阶求解（一点处的曲率已进 Lean，障碍不在曲率本身），工作量大。已独立重算 |
| `massalg` | 🟩 Lean 已证 | 代数引理：给定通量系数与 ADM 质量，源为零推出质量不变（S11） | 5.3 协变论证：二阶运动方程 | — | 30 / 32 | 已证 |
| `Rdef` | 🟪 出发点 | 二阶正则场定义 式 (41) | 5.2 P 规范与二阶世界线 | (41) `eq:Rdef` | 30 / 31 | 不需要：定义或约定 |
| `eom2vac` | 🟨 文中论证 | 真空背景中二阶运动由 式 (42) 给出 | 5.3 协变论证：二阶运动方程；5.4 真空背景中的带电黑洞 | (42) `eq:eom2` | 30 / 32 | 汇总节点 |
| `eom2ev` | 🟨 文中论证 | 一般电真空中二阶运动由 式 (42) 给出（以归属原则为前提） | 5.3 协变论证：二阶运动方程；5.5 一般电真空：近区验证与它的范围 | (42) `eq:eom2` | 30 / 32 | 汇总节点 |
| `eom2` | 🟨 文中论证 | 二阶结论汇总：式 (42)，真空直接确立，电真空以归属原则为前提 | 5.3 协变论证：二阶运动方程 | (42) `eq:eom2` | 30 / 32 | 汇总节点 |
| `eom2x` | 🟩 Lean 已证 | 二阶运动方程的显式形式：式 (43)（算子 $\mathcal K_i$、$\mathcal P_i$）、式 (44)（方程）、式 (45)、式 (47)、式 (48)（三块二次项）；Lorentz 力方程在正则场中展开到 $\lambda^2$（加速 Fermi 坐标） | 5.3 协变论证：二阶运动方程 | (43) `eq:LP`、(44) `eq:eom2x`、(45) `eq:NZZ`、(47) `eq:NZh`、(48) `eq:Nhh` | 31 / 32 | 已证。`eom2x`：Lorentz 力方程展开的 $\lambda^2$ 系数等于 (43)、(44)、(45)、(47)、(48) 合起来的右边；`nzz_nabla`：(45) 中 $T$ 写法与 $\nabla R$ 写法一致；`eom2x_c0`、`eom2x_c1`：$\lambda^0$ 为零、$\lambda^1$ 即 (38)；`eom2x_inverse`、`eom2x_sqrt`：所用逆度规与平方根满足定义式；截断代数 `jet2_*`。(46) 见 `g00cubic` |
| `g00cubic` | 🟩 Lean 已证 | $g_{00}$ 在加速 Fermi 坐标中的三阶系数 式 (46) | 5.3 协变论证：二阶运动方程 | (46) `eq:g00cubic` | 31 / 33 | 已证 |
| `A_ext` | 🟥 假设 | 磁场、含时背景中的只含背景项按同一原则推断 | 5.5 一般电真空：近区验证与它的范围 | — | 34 / 36 | 不证明：假设 |
| `crosscert` | 🟩 Lean 已证 | 代数引理：盲算三阶双线性方程组中五条不含源的方程线性组合出 $a_2$ 条件（S12 证书） | 5.5 一般电真空：近区验证与它的范围；B.4 一般电真空中的二阶近区计算 | — | 34 / 36 | 已证 |
| `vacprem` | 🟨 文中论证 | 真空中前提成立，近区无局部项 | 5.4 真空背景中的带电黑洞 | — | 34 / 35 | 部分已证：近区一阶场为零时逐阶方程的二次、三次项全部为零（`vac_no_quadratic`）。“真空 P 规范中近区一阶场为零”是论证（奇异场无 $r^0$ 项、正则场的值被规范吸收、单极修正吸收进 $M$、$q$） |
| `l2tid` | 🟦 独立复算 | $\ell=2$ 潮汐解与已知闭式解一致 | 5.4 真空背景中的带电黑洞；B.3 真空背景中带电黑洞的二阶近区计算 | — | 34 / 35 | 原则上可以，未做：近区场随 $\bar r$ 变化，需在 Laurent 多项式上建立求导、球谐投影与逐阶求解（一点处的曲率已进 Lean，障碍不在曲率本身），工作量大。已独立重算 |
| `cross0` | 🟦 独立复算 | 背景场与物体一阶场的交叉项为零（电、磁、加速度，静态） | 5.5 一般电真空：近区验证与它的范围；B.4 一般电真空中的二阶近区计算 | — | 34 / 36 | 原则上可以，未做：近区场随 $\bar r$ 变化，需在 Laurent 多项式上建立求导、球谐投影与逐阶求解（一点处的曲率已进 Lean，障碍不在曲率本身），工作量大。已独立重算 |
| `bgX` | 🟦 独立复算 | 只含背景项 $X\neq0$（静态轴对称纯电），12 个规范生成元下不变 | 5.5 一般电真空：近区验证与它的范围；B.4 一般电真空中的二阶近区计算 | — | 34 / 36 | 原则上可以，未做：近区场随 $\bar r$ 变化，需在 Laurent 多项式上建立求导、球谐投影与逐阶求解（一点处的曲率已进 Lean，障碍不在曲率本身），工作量大。已独立重算 |
| `mpX` | 🟦 独立复算 | MP 检验：朴素约定下 $X\neq0$，$X$ 依赖约定 | 5.5 一般电真空：近区验证与它的范围；B.4 一般电真空中的二阶近区计算 | — | 34 / 36 | 原则上可以，未做：近区场随 $\bar r$ 变化，需在 Laurent 多项式上建立求导、球谐投影与逐阶求解（一点处的曲率已进 Lean，障碍不在曲率本身），工作量大。已独立重算 |
| `evprem` | 🟨 文中论证 | 一般电真空中前提成立（依赖归属原则） | 5.5 一般电真空：近区验证与它的范围 | — | 34 / 36 | 否：论证 |
| `ck15` | 🟦 独立复算 | 真空 $m=3$ 条件 式 (49)、式 (50) | 5.4 真空背景中的带电黑洞；B.3 真空背景中带电黑洞的二阶近区计算 | (49) `eq:ck15`、(50) `eq:ck15a2` | 34 / 35 | 原则上可以，未做：近区场随 $\bar r$ 变化，需在 Laurent 多项式上建立求导、球谐投影与逐阶求解（一点处的曲率已进 Lean，障碍不在曲率本身），工作量大。已独立重算 |
| `ck15alg` | 🟩 Lean 已证 | 代数引理：式 (49) 的规范依赖抵消，`h_E=h_F=0` 时化为 式 (50)，且 式 (50) 即主关系（S1–S3） | 5.4 真空背景中的带电黑洞 | (49) `eq:ck15`、(50) `eq:ck15a2` | 34 / 35 | 已证 |
| `L_Bonnor` | ⬜ 文献 | RN 中带电检验体的 Bonnor 平衡条件 | 6.1 Alekseev--Belinski 平衡解与它的不变量表述 | — | 36 / 39 | 不证明：文献结果 |
| `B2` | 🟦 独立复算 | $B_2$ 数值，MP 处线性消失 | 6.1 Alekseev--Belinski 平衡解与它的不变量表述；6.4 近极端极限 | — | 36 / 39 | 否：高精度数值结果。进 Lean 需要经验证的区间算术，未做。已独立重算（第五次） |
| `gdiff` | 🟩 Lean 已证 | 与 Gralla 正则场定义之差 式 (51) | 5.6 与 Gralla 的正则场定义的关系 | (51) `eq:ck2C` | 36 / 37 | 已证 |
| `L_AB` | ⬜ 文献 | AB 精确解及平衡条件 式 (52)、$\sigma_k$ 的定义 | 6.1 Alekseev--Belinski 平衡解与它的不变量表述 | (52) `eq:AB` | 36 / 39 | 不证明：文献结果 |
| `Bon0` | 🟩 Lean 已证 | 检验体极限回到 Bonnor 条件（式 (54) 零阶 $B=1$） | 6.1 Alekseev--Belinski 平衡解与它的不变量表述 | (54) `eq:Bexp` | 36 / 39 | 已证 |
| `B1` | 🟩 Lean 已证 | $B_1$ 闭式 式 (55) | 6.1 Alekseev--Belinski 平衡解与它的不变量表述 | (55) `eq:ABB1` | 36 / 39 | 已证 |
| `ABinvalg` | 🟩 Lean 已证 | 代数引理：给定棒上 $\kappa_1(c)$ 的公式，在平衡条件与 $\sigma_1^2$ 关系下 $\kappa_1(c)=\kappa_1(0)$（在分母不为零的参数范围内，对任意 $\varepsilon$ 精确）；棒中点 $\sigma_1/\kappa_1$ 化为正文 式 (53) 的 $\mathcal D^2/(\ell^2-\sigma_2^2+\varpi^2)$ | 6.1 Alekseev--Belinski 平衡解与它的不变量表述 | (53) `eq:rplus` | 37 / 39 | 已证 |
| `ABinv` | 🟩 Lean 已证 | AB 解的不变量表述：棒上 $\kappa_1$ 的公式（由度规函数取极限）、$\kappa_1A_1=4\pi\sigma_1$、$r_+$、$\mu$、$N$ 的定义；$\kappa_1$ 沿视界为常数 | 6.1 Alekseev--Belinski 平衡解与它的不变量表述 | (53) `eq:rplus` | 37 / 39 | 已证：$\kappa_1$ 公式由 AB 的 $H$、$f$ 推出（`ab_kappa_ratio`、`ab_kappa_rod`），沿视界为常数与 $r_+^2$ 见 `ABinvalg`；$\kappa_1A_1=4\pi\sigma_1$ 与 $\kappa^2=\lim H/(\rho^2f)$ 是 Weyl 静态度规的标准结论，$\mu$、$N$ 是定义 |
| `naive` | 🟦 独立复算 | 朴素切分：$\Delta\to0.0049$，MP 检验失败 | 6.3 二阶：切分约定与 Majumdar--Papapetrou 检验 | — | 38 / 41 | 否：高精度数值结果。进 Lean 需要经验证的区间算术，未做。已独立重算（第四次） |
| `psi` | 🟦 独立复算 | $\psi$ 切分：MP 极限严格闭合，非极端残余 | 6.3 二阶：切分约定与 Majumdar--Papapetrou 检验 | — | 38 / 41 | 否：高精度数值结果。进 Lean 需要经验证的区间算术，未做。已独立重算（第四次） |
| `T1` | 🟦 独立复算 | 一阶检验：检验体在正则场中静止（静态），偏差 式 (56) | 6.2 一阶：检验体在正则场中静止 | (56) `eq:Tdef` | 38 / 40 | 否：高精度数值结果。进 Lean 需要经验证的区间算术，未做。已独立重算（第四次） |
| `fifth` | 🟦 独立复算 | 剩余量的闭式 式 (57) 与大距离首项系数 1/5 式 (58)（🔵 限六个有理 $e_2$，$R$ 依赖精确推出；一般 $e_2$ 的闭式是归纳，尚无符号 $e_2$ 推导） | 6.3 二阶：切分约定与 Majumdar--Papapetrou 检验 | (57) `eq:Deltapfull`、(58) `eq:Deltap` | 38 / 41 | 否：六个有理 $e_2$ 的精确截断级数推导，由我们自写的符号程序完成，与数值程序是不同方法但不是盲算。Lean 只能检验结果的有理式恒等，检验不了推导；一般 $e_2$ 的闭式是归纳 |
| `L_FE` | ⬜ 文献 | 两极端黑洞的模空间度规 | 6.4 近极端极限 | — | 40 / 42 | 不证明：文献结果 |
| `nearext` | 🟨 文中论证 | 近极端无新主导阶结构（静态检验体近似） | 6.4 近极端极限 | — | 40 / 42 | 否：静态检验体近似下的论证 |
| `r2L` | 🟩 Lean 已证 | 近极端检验体拉氏量 式 (59)：检验体拉氏量在 $\eta=\delta=v^2=0$ 处的值与三个一阶偏导数 | 6.4 近极端极限 | (59) `eq:r2L` | 40 / 42 | 已证 |
| `l0mass` | 🟦 独立复算 | 近区二阶 $\ell=0$ 响应：有效质量解释不成立 | B.5 近区二阶的 l=0 响应 | — | 51 / 55 | 原则上可以，未做：近区场随 $\bar r$ 变化，需在 Laurent 多项式上建立求导、球谐投影与逐阶求解（一点处的曲率已进 Lean，障碍不在曲率本身），工作量大。已独立重算 |
| `GWcorr` | 🟩 Lean 已证 | GW 矩阵 5 个系数的订正（表 8）。Lean 检验的是代数部分：五个印值与本文矩阵各不相同，且换入后通不过纯规范检验；本文值本身的正确性来自 `mat_Dg` | C.1 GW 的 l=1 系数矩阵 | — | 52 / 56 | 已证 |
| `Gcoef` | 🟩 Lean 已证 | 代数引理：Gralla 2012 印出的潮汐系数不满足由方程定出的关系 | C.2 Gralla (2012) 中的几处系数 | — | 53 / 56 | 已证 |
| `Gcorr` | 🟦 独立复算 | Gralla 2012 的三处订正（潮汐系数、规范矢量因子 $M$、$a_{22}$），含原始张量计算与量纲判断 | C.2 Gralla (2012) 中的几处系数 | — | 53 / 56 | 部分已证：比较印值的代数在 `Gcoef` 中证明（L9）；把印出的式子代入线性化真空方程是张量计算。第四次独立重算已核对全部三处订正（程序隔离，非认知盲算）；规范矢量缺因子 $M$ 是量纲判断 |

## 说明

1. 矩阵 `eq:matrix` 按四块列为四个节点，盲重算和 Lean 检验按块对应。附录 A 的中间式子不单列。
2. 状态只按现有记录定。Codex 复跑我们的程序算 🟡，只有它另行核算的左零空间算 🔵。我们自己的内部检验（两种算法互核、纯规范检验、$q=0$ 极限、与文献闭式解一致）写在“依据”一栏，不用来升级状态。
3. 📝 节点是文中的人工论证，本计划不做机器检验。它们之中最关键的是 `dimpar`、`data2`、`eom2`、`dip0`。
4. 第 5 节的计算节点由阶段 4 独立复算：`ck15`、`dmag`、`dinv`、`mass`、`l2tid`（第一轮）与 `cross0`（第二轮），`ddecay` 的视界判断也有第一轮盲算方的独立分析，2026-11-30 升为 🔵。只含背景的项 `bgX`、`mpX` 与 `gdiff` 为可选，精确解的数值节点保持 🟡。
5. 对计划的增补：`RN` 由阶段 2 的盲 agent 独立给出完整的 `eq:RN` 与 `eq:bgOM`；阶段 3 增加 Lean 定理 L10，只检验 `eom1alg` 这一步代入。这样 `eom1` 上游的 🟡 节点全部有升级计划，`eom1` 本身作为物理推导仍是 📝。
6. 二阶分成两条路径：`eom2vac`（真空，由近区计算直接确立）和 `eom2ev`（一般电真空，依赖假设 `A_Prule`、`A_ext`），`eom2` 只是汇总，两条路径各自成立，不是缺一不可。
