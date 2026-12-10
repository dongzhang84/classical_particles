# 形式化验证计划

论文：*The Motion of a Small Charged Black Hole in Electrovacuum*（英文定稿 `papers/charged_bh_motion/paper_en.tex`，中文 `papers/charged_bh_motion/paper_cn.tex`）
起草：2026-11-29，在 Claude Console 初稿的基础上修订。式号用 LaTeX 标签写（如 `eq:matrix`），避免两版编号不一致。

---

## 进度（随时更新）

| 阶段 | 状态 | 文档 |
|---|---|---|
| 1 依赖图 | 完成（2026-11-29，Codex 两轮复查） | `docs/charged_bh_motion/verification/verif_blueprint.md`、`docs/charged_bh_motion/verification/verif_blueprint.pdf` |
| 2 盲重算 | **完成，验收通过**（2026-11-29）。Maxima ctensor 独立实现与我们的程序逐元一致：B0 RN 展开、B1 矩阵 135 元、B2 近区一阶解、B3 源项九行与 $w_1Q$；B5 与 `eq:dip-ode` 一致。依赖图 7 个节点升为 🔵 | `docs/charged_bh_motion/verification/blind/verif_blind_spec.md`、`docs/charged_bh_motion/verification/blind/verif_blind_report.md`、`derivations/p1/code/blind_compare.py` |
| 3 Lean | **完成**（2026-11-29）。L1–L10 共 23 条定理，`check.sh` 通过（零警告，只依赖三条标准公理），`numeric_check.py` 通过，Codex 复查陈述通过。依赖图 8 个节点升为 ✅，`eom1` 上游不再有 🟡 | `lean/README.md`、`lean/ChargedBH/Statement.lean` |
| 4 第 5 节（二阶） | **完成**（2026-11-30）。独立复算两轮：V1–V3 通过（V1 限 $q\neq0$），V4 运动条件通过（三条辅助条件不做规范映射，见问题记录）。Lean S1–S8、S11、S12 经 Codex 复查通过（共 38 条定理）；S6 不含 $I_2,I_3$ 的方程组；S9、S10 暂不做 | `docs/charged_bh_motion/verification/blind/verif_blind2_*.md`、`docs/charged_bh_motion/verification/blind/verif_blind3_*.md`、`lean/ChargedBH/Statement.lean` |
| 4′ 第三轮盲算 | **最终交付**（2026-12-02，Codex；程序隔离、非认知盲算）：`T1`、`naive`、`psi`、`Gcorr`、`l0mass` 一致，升为 🔵（`l0mass` 在同一规范下一致，附录 B.5 补写规范与 Misner–Sharp 平均方式）；`B2` 因规格中 $R$ 的定义写错、`bgX`、`mpX` 因规格缺规范输入未完成，仍为 🟡（pending）。见 `docs/charged_bh_motion/verification/blind/verif_blind4_report.md` | `docs/charged_bh_motion/verification/blind/verif_blind4_spec.md` |
| 4″ 第五轮盲算 | **完成**（2026-12-02，全新子代理，认知盲算）：`B2`（规格订正 $R$ 后，$B_1$ 逐位一致，$B_2$ 在 MP 处的斜率一致）、`bgX`（$X$ 表达式逐项相同，12 个生成元下不变）、`mpX`（三个值相同），升为 🔵。依赖图不再有 🟡 节点。我们一方从头重跑 $X$ 链（修正 `ck2iii_struct.py` 读取的文件名），复现正文数值。见 `docs/charged_bh_motion/verification/blind/verif_blind5_report.md` | `docs/charged_bh_motion/verification/blind/verif_blind5_spec.md` |
| 5 系数 1/5 | **完成到固定 $Q$**（2026-11-30）。六个有理 $Q$ 下 $R$ 依赖精确推出，$R^{-3}$ 系数都是 $(Q^2-1)^2/5$。一般 $Q$ 的闭式 `eq:Deltapfull` 是由这些精确结果归纳、再精确抽查的，尚非符号 $Q$ 推导（Codex 2026-11-30 指出），正文已按此措辞。符号 $Q$ 推导试过一次未跑通（见阶段 5 结果段），保留“归纳”措辞 | `derivations/p1/code/ab_fifth_*` |
| 6 Lean（v2） | **大部分完成**（2026-12-02）。按“能进 Lean 的都进”，陆续加入标度对称、近区逐阶方程与唯一性、一阶远区数据、规范协变、AB 视界与 $B_1$、$g_{00}$ 三阶系数、二阶显式方程 `eq:eom2x`–`eq:Nhh`（含逆度规与平方根的接口）、`ℓ = 1` 结构完备性 `eq:harm` 等，现共 94 条定理，`check.sh` 通过；依赖图 35 个节点 ✅ | `lean/README.md`、`lean/ChargedBH/Statement.lean` |
| 附录 D | **完成**，随 Lean 与依赖图同步更新（现为 97 个节点、94 条定理） | `papers/charged_bh_motion/paper_cn.tex`、`papers/charged_bh_motion/paper_en.tex` 附录 D |

每一步的经过记在仓库根目录的 `CHANGELOG.md`。

## 0. 目标与原则

**目标**：放上 dongxiv 之前加固这篇论文，回应“AI 算出来的东西是否可信”。不是把整篇论文搬进证明助手。

**完成标准**（✅ 只表示节点写明的代数陈述在 Lean 中检验过，物理结论节点不因此升级）：每一步计算都有机器背书（独立重算，或 Lean 检验），每一步分析都标明是已证、引用文献，还是假设。

**原则**
1. 只做主线。计划外的计算不做，发现的新问题记进 本文件末尾的“问题记录”一节，不展开。
2. 不改结论去迁就验证。出现不一致先停下报告，不自行修改论文或代码去对齐。
3. 独立性优先。重算由看不到我们代码和推导的一方完成，比对由第三方完成，独立性要能事后审计。
4. 每个阶段有交付物和验收标准。论文的任何改动中英两版同步。

**对初稿的修订**（相对 Claude Console 版本）
- 盲重算的范围从矩阵扩到一阶主线上的另外两项：近区一阶解的 $\bar r^0$ 系数和源项 $w_1s$。否则从假设到 `eq:eom1` 的路径上仍有未独立验证的节点，过不了阶段 1 的验收。
- 改正 L3 的陈述：$w_1$ 作用在数据块上给出 $(2M,-4M,0,0,4q,-4q)$（列序 $D^A,D^C,D^E,D^F,E^0,E^C$）。
- L9 按附录 C.2 的实际内容重写。
- 工具链按本机实际情况选定（见 2.2、3.0）。
- 盲 agent 的独立性用“隔离目录加事后审计其文件访问记录”保证，不只靠提示词。

---

## 阶段 1：结论依赖图（blueprint）

**负责**：CC 起草，审阅者（Claude Console / Codex）核对。

### 节点
把全文拆成约 50 个节点，至少包括：

- **背景与结构**：Fermi 展开 `eq:fermiacc`、势的规范 `eq:Abg`、RN 近区解 `eq:RN`、线性阶背景 `eq:bgOM`、逐阶方程 `eq:hier`、$\ell=1$ 电型时间偶块的分解 `eq:harm`、`eq:block-input`、`eq:block-output`
- **矩阵**：`eq:matrix` 分块（度规数据列、电磁数据列、未知列、Maxwell 行），未知块的秩，左零空间 $w_1\dots w_4$，纯规范列（§3.4）
- **主关系与一阶**：`eq:master`、微分同胚恒等式 `eq:Qident`、零阶 $M\boldsymbol a=q\boldsymbol E$、远区奇异场 `eq:Sr0`、近区一阶解的 $\bar r^0$ 系数、远区数据 `eq:DAC`、`eq:e2`、源项 `eq:w1s`、一阶运动 `eq:eom1`、“近区不产生局部力”（§3.5）、规范协变检验（§4.6）
- **引理 B**（推迟解加光滑场）
- **二阶**：诱导偶极（`eq:dip-mag`、`eq:dip-ode`、$I_1,I_2,I_3$、衰减解 $H_0=r\int D^{-2}$）、P 规范、`eq:Rdef`、`eq:eom2`、真空情形 `eq:ck15`、`eq:ck15a2`、交叉项排除、只含背景项的归属、质量不变（通量论证）、与 Gralla 定义之差 `eq:ck2C`
- **精确解**：AB 不变量、Bonnor 极限、$B_1$ 闭式 `eq:ABB1`、$B_2$ 数值、一阶检验 $T$、MP 检验、剩余量 `eq:Deltap` 与系数 1/5、近极端 `eq:r2L` 与 $B_2/(e_2-m_2)$
- **附录 C**：GW 矩阵的 5 个系数、Gralla 2012 的规范矢量因子 $M$ 与 $a_{22}$

### 必须写成显式节点的前提
GW 型三条极限假设与 (H)；解族存在与匹配渐近展开的合法性；引理 B 依赖的微局部结果（Fewster 对 Dencker 的整理）；ZP 正则场局部项的系数（$\tfrac53M^2\boldsymbol E\times\boldsymbol B$、$qM(11-2q^2/M^2)\dot{\boldsymbol E}$）；二阶只含背景项归入奇异场的 P 规范规则；§5.5 磁场与含时情形“按同一原则推断”。

### 每个节点的字段
`id`、陈述、位置（节与标签）、依赖、类别、当前状态、目标状态、所用脚本。

- 类别：A 有限代数 / B 显式函数满足方程 / C 大规模张量计算 / D 数值 / E 分析论证 / F 假设 / G 文献
- 状态：⚠️ 假设 · 📖 文献 · 🟡 仅我们的程序算过· 🔵 独立工具链复算一致 · ✅ Lean 已证

### 工具与交付
节点写在 `docs/charged_bh_motion/verification/verif_blueprint.md`（表格），依赖图用 graphviz 生成后同样放在 `docs/`。阶段 3 有了 Lean 项目后再考虑迁到 `leanblueprint`。

**验收**：正文每个带编号的结论都在图里；从假设到 `eq:eom1`、`eq:eom2` 的每条路径上，没有“🟡 且未计划升级”的节点，例外须写明理由。

---

## 阶段 2：盲重算（一阶主线上的三项）

**负责**：规格由 CC 写，Codex 审查规格；计算由 CC 启动的全新子代理（下称“盲算方”）完成；比对由 Codex 完成。CC 不参与计算和比对。
**状态**：方案已经作者同意（2026-11-29）。

### 2.1 为什么要盲重算

一阶主线上的系数矩阵、近区一阶解和源项，目前只有我们自己的程序算过（SymPy 加自写的截断级数工具 `trunc.py`）。可能出错的地方分三层：

1. **约定与设定**：对称化是否含 1/2，读系数的 $\bar r$ 幂次，$T_{ab}$ 中保留哪些交叉项，$\dot K$ 的含义等。这一层最容易出错。
2. **我们自己的代码**：$\ell=1$ 投影、截断级数、规范处理。
3. **计算机代数系统本身**：SymPy 化简出错。概率最低。

Codex 复跑我们的程序，三层都查不出。盲重算让盲算方只按论文写下的定义从头计算，查前两层；换用另一个计算机代数系统，再查第三层。

### 2.2 重算对象

| 编号 | 对象 | 论文位置 | 依赖图节点 |
|---|---|---|---|
| B0 | RN 在各向同性半径下的展开（含 $1/\bar r^2$ 系数）与线性阶背景 | `eq:RN`、`eq:bgOM` | `RN` |
| B1 | 系数矩阵：9 行 × 15 列，135 个元素 | `eq:matrix`，附录 A | `mat_Dg`、`mat_De`、`mat_U`、`mat_Mx` |
| B2 | 近区一阶解的 $\bar r^0$ 系数：由 $m=1$ 的矩阵方程（大 $\bar r$ 处）求出的 $H^A$、$H^D+H^F$、$H'$，磁型的 $h_{0i}$、$a_i$ 系数，以及加速度 $\boldsymbol a$ | §4.2 | `near1` |
| B3 | 源项：常数场 $c_{\alpha\beta}$ 与外场部分的二次项 $Q$ 在 9 个输出行上的投影，以及它在 $w_1$ 组合上的值 | `eq:w1s`，附录 B.1 | `w1s` |
| B4（自检用） | 纯规范检验：盲算方自己写出各生成元的输入，代入自己的矩阵，确认为零 | §3.4 | `gauge3` |
| B5（仲裁用） | 由完整 RN 背景推出 §5.1 的 $\ell=1$ 静态电型方程 | `eq:dip-ode` | `dinv`、`ddecay` |

B0–B3 是比对对象。B4 和 B5 不直接比对：B4 是盲算方的自检，是必要条件，通过它不能说明其余矩阵元正确，也不用来裁决比对中的分歧；B5 交给 Codex 与正文的方程对照。

### 2.3 工具：Maxima 加 ctensor

- **首选**：Maxima 的 `ctensor` 包（`brew install maxima`，几十 MB）。它由 Lisp 写成，用了几十年，与 SymPy 没有共同代码。它的设计用途就是给定度规分量，计算 Christoffel 符号、Riemann 张量和 Ricci 张量。
- **要求**：必须从度规分量和势出发计算曲率和 Maxwell 方程，不得使用现成的线性化公式。按 $\epsilon$、$M$、$q$ 的截断由盲算方自己用 `taylor` 或逐项展开实现。
- **退路**：如果 Maxima 在合理时间内（一天）走不通，改用盲算方自写的 SymPy 程序。这时只能查前两层错误，写进论文时如实说明“独立实现（同一计算机代数系统）”。
- **不用**：SageMath（安装体积大）；Mathematica 加 xAct（本机没有许可）。

### 2.4 规格文件 `docs/charged_bh_motion/verification/blind/verif_blind_spec.md`

由 CC 从论文摘出定义，补齐隐含约定，**不写任何结果**。内容如下。

**(a) 约定**
- 号差 $(-,+,+,+)$，$G=c=1$，高斯单位。
- 场方程：`eq:T`、`eq:EMdef`；Christoffel、Riemann、Ricci 的符号约定写成显式公式。
- 输出用 $R_{ab}-8\pi T_{ab}$ 而不是 $G_{ab}-8\pi T_{ab}$，并说明理由（电磁应力张量无迹）。

**(b) 背景**
- RN 解在 Schwarzschild 型坐标中的形式，以及各向同性半径的定义。
- 只给定义，不给 `eq:RN`、`eq:bgOM` 的展开结果，由盲算方自己算出（对象 B0）。

**(c) 输入与输出的分解**
- `eq:harm` 的张量结构，`eq:block-input` 中 15 个输入矢量的定义，`eq:block-output` 中 9 个输出系数矢量的定义，以及各自对应的 $\bar r$、$\bar t$ 幂次。
- 必须写明的约定：
  - $X_{(i}n_{j)}$ 含因子 1/2；
  - $\dot K$、$\dot K'$ 在本阶作为独立的常矢量处理；
  - 时间偶分量在 $1/\bar r^2$ 读取，时间奇分量在 $\bar t/\bar r^3$ 读取；
  - 数据列只经 $O(M,q)$ 背景进入，未知列只经平直算子进入（只说明计数规则，不给数值）；
  - $T_{ab}$ 线性化时保留 Coulomb 场与均匀场的交叉项。

**(d) 对象 B2、B3 所需的设定**
- B2：近区 $m=1$ 的外场数据（$h_{00}=-2\boldsymbol a\cdot\bar{\boldsymbol x}$、$a_0=\boldsymbol E\cdot\bar{\boldsymbol x}$、$a_i=\tfrac12(\boldsymbol B\times\bar{\boldsymbol x})_i$），把 $\boldsymbol a$ 也当未知量，在大 $\bar r$ 处由 $m=1$ 的矩阵方程求出 $\bar r^0$ 系数（与论文 §4.2 的做法相同）。不加视界正则条件：截断的渐近计算不能判断视界行为，视界正则属于 §5.1 的完整 RN 响应问题，不在本阶段。只写这些设定，不写 $\boldsymbol a=q\boldsymbol E/M$ 这个结果。
- B3：常数场 $c_{\alpha\beta}$ 的构造（规范矢量 `eq:xic`），二次项的定义与要取的阶（$\mu_1\mu_2$、$M,q$ 的一次、$1/\bar r^2$），以及 $w_1$ 的定义。$w_1$ 是未知块的左零向量中作用在数据列上不为零的那一个，归一化规定为 $R^E$ 行的权重为 1，其他分量不给，由盲算方从自己的矩阵求出。场方程写成 $\mathcal E^{(1)}[\cdot]+Q=0$，源项 $s=-Q$，这一符号关系在规格中写明。为了比对不依赖 $w_1$ 的选取（左零向量可以加上其他零向量的组合），盲算方同时报告 $Q$ 在 9 个输出行上的全部分量。

**(e) 输出格式**

一个 JSON 文件：
- B0：各系数是 $M$、$q$ 的有理多项式字符串；
- B1：键为 `"R^A,D^A"` 这样的行列对，值为 $M$、$q$ 的多项式字符串；
- B2：各系数的表达式；
- B3：$Q$ 在 9 个输出行上的全部分量（$x$ 分量），盲算方所用的 $w_1$，以及 $w_1Q$；
- B4：每个生成元代入后的残差。

另附全部 Maxima 源文件和运行日志。

**(f) 规格的审查**

规格写好后先交 Codex 审查一件事：有没有泄露任何结果，包括矩阵元、$5q\boldsymbol E$、$-2q\,c_{00}E_x$、RN 的展开系数，以及会暗示答案的措辞。审查通过后才交给盲算方。

### 2.5 盲算方的运行方式与独立性

1. CC 用 Agent 工具启动一个全新的子代理。它不继承本对话，不知道任何结果。
2. 工作目录设在仓库之外，即本次作业的临时目录 `$CLAUDE_JOB_DIR/tmp/blind/`，里面只放 `spec.md`。
3. 提示词写明：只能读这个目录；不得读取 `~/Projects/classical_particles/` 下的任何文件；不得联网查找论文或 Zimmerman–Poisson、Gralla–Wald 的系数。
4. 运行结束后，CC 导出盲算方的全部工具调用记录，逐条检查文件路径和网络访问，结果写进比对报告的“访问审计”一节。只要有一次读取了仓库或相关文献，本次盲算作废重做。
5. 盲算方交出 JSON 和源文件后，CC 把它们原样复制进报告附件，不做任何修改。

### 2.6 比对协议（由 Codex 执行）

1. Codex 拿到两份结果：盲算方的 JSON，以及从我们的程序导出的同格式 JSON（CC 导出，导出脚本一并提供）。
2. 逐元精确比对，比的是有理系数，不用数值。
3. 出现差异时按顺序处理：
   1. 先核对约定（归一化、符号、对称化、读取的幂次）。差异如果能由一个明确写出的约定变换消除，列出变换，重新比对。
   2. 仍不一致，就报告具体的元素、两边的值，以及两边纯规范检验（B4 和我们的表 6）的结果，作为参考信息。纯规范检验只是必要条件，不用它裁决哪一方正确。
   3. 这种情况下不验收，不自动采信任何一方，也**不自行修改论文或代码**，交作者决定下一步（例如手算该元素，或请第三种方法）。
4. B5 由 Codex 与正文 `eq:dip-ode` 对照，结论写进报告。

### 2.7 交付物

| 文件 | 内容 |
|---|---|
| `docs/charged_bh_motion/verification/blind/verif_blind_spec.md` | 规格（经 Codex 审查无泄露） |
| `docs/charged_bh_motion/verification/blind/verif_blind_report.md` | 比对报告：逐元比对表、差异与处理、B4 和 B5 的结论、访问审计 |
| 报告附件 | 盲算方的 JSON 与 Maxima 源文件、我们一方的 JSON 与导出脚本；放在 `derivations/p1/code/` 下，用 `blind_` 前缀命名，不新开文件夹 |

### 2.8 验收

- B0–B3 全部一致，或经明确列出的约定变换后一致；
- 两边的纯规范检验都通过；
- 访问审计干净；
- 依赖图中 `RN`、`mat_Dg`、`mat_De`、`mat_U`、`mat_Mx`、`near1`、`w1s` 从 🟡 改为 🔵，并在“依据”栏写明“Maxima ctensor 独立实现，比对报告见 `docs/charged_bh_motion/verification/blind/verif_blind_report.md`”。

### 2.9 步骤与时间

| 步骤 | 内容 | 负责 | 预计 |
|---|---|---|---|
| 1 | 安装 Maxima，跑通一个已知例子（Schwarzschild 的 Ricci 为零） | CC | 半小时 |
| 2 | 写规格 | CC | 半天 |
| 3 | 审查规格有无泄露 | Codex | 视 Codex |
| 4 | 盲算 | 盲算方 | 半天到一天 |
| 5 | 访问审计、导出我们一方的 JSON | CC | 1 小时 |
| 6 | 比对与报告 | Codex | 视 Codex |
| 7 | 更新依赖图，记 CHANGELOG | CC | 半小时 |

### 2.10 风险

- **盲算方算错**：这是盲重算本身的风险。B4 自检能发现一部分这类错误；如果 B4 不通过，先让盲算方自行排查，不提示答案。B4 通过也不保证其余元素正确，最终以逐元比对为准。
- **规格本身写错**：比如把某个约定写错了，导致两边都按错的约定算出一致的结果。缓解办法是规格中的每一条约定都注明出自论文的哪一处，由 Codex 审查时对照论文核对。
- **Maxima 走不通**：按 2.3 的退路处理，报告中如实说明。


## 阶段 3：Lean 检验有限代数（类别 A）

**负责**：CC 写 Lean 项目与生成脚本；Codex 复查“定理陈述是否与论文一致”。
**前提**：阶段 2 已完成，矩阵 `eq:matrix` 已由两套独立实现逐元一致。

### 3.1 目标与边界

阶段 3 证明的是：**给定矩阵 `eq:matrix` 之后**，从它到一阶运动方程的每一步有限代数都成立。

- **在 Lean 里**：左零空间的结构、主关系的左边、规范列的零化、零阶 Lorentz 力、源项中的相消、最后一步代入，以及附录 C 中两处可以写成代数比较的订正。
- **不在 Lean 里**：矩阵本身的计算（阶段 2 已独立复算）；张量微积分；文中的分析论证与假设（`dimpar`、引理 B 等）；附录 C.2 中规范矢量缺因子 $M$ 的量纲判断。
- **状态的含义**：节点升为 ✅，只表示该节点写明的代数陈述在 Lean 中检验过，并以上游节点（矩阵、数据式）为前提。物理结论节点 `eom1`、`Gcorr` 等不因此升级。

### 3.2 环境与版本

- 项目位置：仓库根目录 `lean/`，库名 `ChargedBH`（作者确认，2026-11-29）。
- 版本：与 `geometry-research/lean` 相同，Lean `leanprover/lean4:v4.37.0-rc1`，Mathlib tag `v4.37.0-rc1`、提交 `31ce06eaadf4`。工具链已在 `~/.elan`，不另装。之后不随意升级。
- Mathlib 缓存：用 APFS 克隆（`cp -c -R`）从 `geometry-research/lean/.lake/packages` 复制，约 19 秒，不重新下载、不占额外磁盘。`.lake/` 不进仓库。
- 搭建已完成：冒烟测试 `ChargedBH/Smoke.lean` 编译通过（`lake build` 约 45 秒）。

### 3.3 输入如何进入 Lean

一切数值输入由脚本自动生成，不手抄：

- 生成脚本 `lean/lean_gen.py` 读取 `derivations/p1/code/blind_results.json`（阶段 2 中与我们一方逐元一致的结果），写出 Lean 文件 `Data.lean`，其中包括：
  - 9×15 矩阵，拆成数据块 $A_D$（9×6，元素是 $M$、$q$ 的一次式）和未知块 $U$（9×9，元素是有理数）；行序 $R^A,\dots,R^Z$，列序同规格第 4 节；
  - 纯规范输入（见 3.5 L5）；
  - 附录 C 的印刷值（见 L8、L9）。
- $M$、$q$ 用有理数变量表示，矩阵定义成以 $(M,q)$ 为参数的函数，定理写成“对所有 $M,q\in\mathbb Q$ 成立”。
- 零向量 $w_1,\dots,w_4$ 取正文 §3.3 给出的形式：$w_1=-\tfrac23(B)+\tfrac23(D)+(E)$，$w_2=-(A)-\tfrac23(B)+(D)+(F)$，$w_3=(B)+3(C)$，$w_4=(Y)+3(Z)$。
- Python 只负责生成文件，不参与证明。Lean 只做检验，不做搜索（证书式）。

### 3.4 证明工具

只用 Mathlib 的标准自动化：`norm_num`、`ring`、`linear_combination`、`simp`（展开矩阵乘法和有限求和）、`decide`。不引入新公理，不用 `sorry`、`native_decide`。

### 3.5 定理清单（精确陈述）

记 $\mathsf A=(A_D\;|\;U)$ 为 9×15 矩阵，行向量左乘。数据矢量的列序为 $(D^A,D^C,D^E,D^F,E^0,E^C)$。

| 编号 | 精确陈述 | 证明方式 | 对应 |
|---|---|---|---|
| L1 | 对 $k=1,\dots,4$，$w_kU=0$ | 展开后 `norm_num` | §3.3 |
| L2 | (a) $w_1,\dots,w_4$ 线性无关：若 $\sum_k\lambda_kw_k=0$ 则所有 $\lambda_k=0$。(b) 张成：任一 $w\in\mathbb Q^9$ 若满足 $wU=0$，则 $w=\sum_k\lambda_kw_k$，其中 $\lambda_k$ 由 $w$ 的分量显式给出（例如 $\lambda_1=w_E$ 等，由生成脚本给出公式）。合起来即“$U$ 的左零空间恰好是这 4 个向量张成的 4 维空间”，等价于 $\operatorname{rank}U=5$ | (a) 比较分量，`linarith`；(b) 由 $wU=0$ 的 9 个分量方程，用 `linear_combination` 推出每个分量 | §3.3 |
| L3 | 对所有 $M,q$：$w_1A_D=(2M,\,-4M,\,0,\,0,\,4q,\,-4q)$；因此对任意数据 $d$，$w_1A_Dd=2MD^A-4MD^C+4q(E^0-E^C)$，即 `eq:master` 的左边 | `simp` 展开后 `ring` | `eq:master` |
| L4 | 对所有 $M,q$ 与 $k=2,3,4$：$w_kA_D=0$，即这三个组合给出的关系是恒等式，Maxwell 行不提供额外约束 | 同上 | §3.3 |
| L5 | 对每个纯规范输入 $(d,u)$，对所有 $M,q$ 与常矢量分量，$A_Dd+Uu=0$（9 行全为零）。输入共两组：附录 A 表 6 的 4 个生成元；盲算 B4 的 7 组完整 15 列输入（取自 `blind_results.json`） | `ring` | §3.4，表 6 |
| L6 | 对所有 $M,q,\boldsymbol a,\boldsymbol E$：取 $d=(-2\boldsymbol a,\,0,\,0,\,0,\,\boldsymbol E,\,0)$、源 $s=0$，则 `eq:master` 等价于 $M\boldsymbol a=q\boldsymbol E$ | 由 L3 得 $-4M\boldsymbol a+4q\boldsymbol E=0$，`linear_combination` | `lor0` |
| L7 | 对所有 $M,q$、所有 3×3 对称矩阵 $c_{ij}$、常数 $c_{00}$ 与矢量 $\boldsymbol a,\boldsymbol E$：若 $M\boldsymbol a=q\boldsymbol E$，令 $D^{A\prime}=2c_{00}\boldsymbol a-c\,\boldsymbol a$、$E^{\rm eff\prime}=\tfrac12c\,\boldsymbol E-\tfrac12c_{00}\boldsymbol E$，则 $2MD^{A\prime}+4q\,E^{\rm eff\prime}=2q\,c_{00}\boldsymbol E$ | `linear_combination`（用前提 $M\boldsymbol a=q\boldsymbol E$ 的倍数） | `eq:w1s` |
| L8 | 把 $A_D$ 中表 8 的五个元素换成 GW 原印值（$R^A$ 行 $D^C$ 列为 $0$；$R^F$ 行的 $D^A,D^C,D^E,D^F$ 列为 $0,-\tfrac32M,\tfrac32M,-\tfrac92M$），得到矩阵 $\mathsf A_{\rm GW}$。对表 6 第一个生成元 $\xi_0=t\,(c\cdot x)$ 的输入，$\mathsf A_{\rm GW}$ 的 $R^A$ 行残差等于 $Mc$，$R^F$ 行残差等于 $\tfrac12Mc$，对 $M\ne0$、$c\ne0$ 不为零；而本文矩阵的残差为零（L5） | `ring` 算出残差，再由 $M\ne0$、$c\ne0$ 得非零 | 附录 C.1 |
| L9 | Gralla 2012 印出的值 $c=-3$、$d=\tfrac{10}3$、$(e,f,g,k)=(-6,-1,8,0)$ 不满足由方程定出的 $c=\tfrac12$、$d=-\tfrac16$、$e=1+\tfrac k2$、$f=-k$（逐条给出不等式） | `norm_num` | 附录 C.2（只此代数比较） |
| L10 | 把 `eq:DAC`、`eq:e2`、`eq:cconst`、`eq:w1s` 代入 `eq:master`，在 $M\boldsymbol a=q\boldsymbol E$ 下化成 `eq:eom1`。其中正则场的取值与导数（$h^{\rm R}_{00}$、$h^{\rm R}_{00,i}$、$h^{\rm R}_{i0,0}$、$f^{\rm R}_{i0}$）、$R_{0i0j}$、$F_{ij}$、$\partial_kF_{i0}$、$\zeta,\dot\zeta,\ddot\zeta$ 都当作独立的有理数变量（每个分量一个），等式对它们恒成立 | `linear_combination` | `eom1alg` |

L1、L2、L4、L5 合起来，就是“规范变换在右零空间、Bianchi 型恒等式在左零空间”这条结构的机器证明。

### 3.6 项目结构

照 `geometry-research/lean` 的做法，陈述与证明分开：

```
lean/
  lakefile.toml, lean-toolchain, lake-manifest.json, .gitignore
  ChargedBH.lean                 库入口
  ChargedBH/Smoke.lean           冒烟测试
  ChargedBH/Data.lean            由 lean_gen.py 生成，勿手改
  ChargedBH/Statement.lean       L1–L10 的形式陈述（Codex 复查只看这个文件）
  ChargedBH/Matrix.lean          L1–L5 的证明
  ChargedBH/Motion.lean          L6、L7、L10 的证明
  ChargedBH/Literature.lean      L8、L9 的证明
  lean_gen.py                    读 blind_results.json，生成 Data.lean
  numeric_check.py               证明之前用随机有理数核对每条陈述
  check.sh                       编译（零错误零警告）、搜自定义公理、#print axioms
  README.md                      版本、搭建命令、定理—论文标签—依赖图节点对照表
```

### 3.7 复查

交 Codex 复查一件事：**每条 Lean 定理的陈述是否恰好是论文对应的结论**。重点看：
- 前提有没有多写或少写（例如 L7 是否只用了 $M\boldsymbol a=q\boldsymbol E$）；
- 变量的取值范围（“对所有 $M,q$”还是只在 $M\ne0$ 时）；
- `Data.lean` 是否确由脚本从 `blind_results.json` 生成（复跑脚本，比较文件）。

证明本身由 Lean 内核检验，不需要人工复查。

### 3.8 交付与验收

- `./check.sh` 全部通过：编译零错误零警告；没有自定义公理、`unsafe`、`implemented_by`；`Statement.lean` 每条定理的 `#print axioms` 只依赖 `propext`、`Classical.choice`、`Quot.sound`（`sorry`、`native_decide` 会在这一步暴露）。
- `numeric_check.py` 在证明之前通过。
- README 的对照表列出 L1–L10 各自的 Lean 定理名、论文标签和依赖图节点。
- 复查通过后，依赖图中 `null`、`master`、`mxfree`、`lor0`、`gauge3`、`GWcorr`、`eom1alg`、`Gcoef` 升为 ✅，进度表与 CHANGELOG 更新。

### 3.9 步骤与时间

| 步骤 | 内容 | 预计 |
|---|---|---|
| 1 | 搭建 `lean/`（已完成：沿用工具链，克隆缓存，冒烟测试通过） | 已完成 |
| 2 | 写 `lean_gen.py`，生成 `Data.lean` | 半天 |
| 3 | L1–L5 | 1 天 |
| 4 | L6–L10 | 半天 |
| 5 | `#print axioms` 检查、README、交 Codex 复查 | 半天 |
| 6 | 更新依赖图、进度表、CHANGELOG | 1 小时 |

### 3.10 风险

- **矩阵运算在 Lean 中展开很慢**：9×9 的显式矩阵乘法用 `simp` 展开可能很重。缓解办法是把向量写成显式的 9 元组，按分量逐条陈述（9 个标量等式），避免一般的矩阵 API。
- **定理陈述写偏**：这是最大的风险，由 3.7 的复查专门处理。
- **Mathlib 版本变动导致策略名变化**：版本一经记下就固定。

---

## 阶段 4：第 5 节（二阶）的独立复算与 Lean

**起因**：阶段 2、3 只覆盖一阶。第 5 节的计算节点（`ck15`、`dmag`、`dinv`、`ddecay`、`mass`、`cross0`、`bgX`、`mpX`、`gdiff`）都只有我们自己的程序算过，也没有直接的 Lean 定理；已有的 L3、L6 只验证了第 5 节再次使用的矩阵主关系，没有证明三阶近区计算给出 (ck15)，也没有证明交叉项消失。本阶段补上这一缺口。

**原则**：先独立复算，再做 Lean。Lean 定理一律写成“给定某个条件或方程之后的代数验证”，不代替对该条件来源的核查。这里缺的是现成工具和把大计算转成可核验证书的工作量，不是原则上无法形式化；本阶段不做后者。

### 4.1 独立复算（照阶段 2 的流程）

盲算方用 Maxima ctensor，在仓库外的目录工作，CC 写规格、Codex 审查规格、盲算后 CC 做访问审计、Codex 比对。分两轮：**第一轮** V1–V3 合成一份规格，一次盲算完成，先比对验收；**第二轮** 单独做 V4（电真空三阶计算范围明显更大，分开便于先验收真空二阶与质量结果，也便于定位差异）。第二轮的盲算方可以复用第一轮盲算方自己独立得到的背景定义和计算方法，但不得读取我们一方的结果。

| 编号 | 对象 | 论文位置 | 依赖图节点 | 优先级 |
|---|---|---|---|---|
| V1 | 真空背景中近区 $m=3$ 的可解条件 `eq:ck15`，从场方程直接算出，含 $h_E$、$h_F$ 规范项的系数 | §5.4，附录 B.3 | `ck15` | **必做，第一** |
| V2 | 诱导偶极的完整 RN 问题。磁型：推出耦合方程 `eq:dip-mag` 并求视界正则解。电型：通解、不变量 $I_1,I_2,I_3$、衰减解及其视界行为（在阶段 2 的 B5 基础上扩展）。另外推出静态 $\ell=2$ 潮汐扰动的线性化方程，并在近区所需的阶上独立求出潮汐解（供 S9 使用，并供 Codex 与我们一方的解比较；我们一方的解已与 Cardoso 等 2017、Rai–Santoni 2024 的闭式解一致） | §5.1，§5.4，附录 B.2、B.3 | `dmag`、`dinv`、`ddecay`、`l2tid` | 必做 |
| V3 | 质量不变：通量恒等式（$\bar r^{-2}$ 系数等于 $2\delta\dot M$），以及一阶场乘积的 $\ell=0$ 源为零 | §5.3 | `mass` | 必做 |
| V4 | 一般电真空中背景均匀场、加速度与一阶数据的交叉项为零（静态） | §5.5，附录 B.4 | `cross0` | **必做，第二轮** |
| V5 | 只含背景的项 $X$ 与 MP 检验的三个分数 | 附录 B.4 | `bgX`、`mpX` | 可选（计算量最大，且依赖约定） |
| V6 | 与 Gralla 定义之差 `eq:ck2C` | §5.6 | `gdiff` | 可选 |

完成第一轮（V1–V3）后，真空二阶 `eom2vac` 路径上的计算节点都有独立复算；完成第二轮（V4）后，一般电真空中“没有交叉耦合”也有独立复算。

### 4.2 Lean 定理（每条写明“给定 X 之后”）

| 编号 | 陈述 | 前提 | 不证明的部分 |
|---|---|---|---|
| S1 | `eq:ck15` 的规范依赖抵消：规范矢量 $\xi_i=r^3(c_1v_i+c_2n_i\,n\cdot v)$ 使 $a_2$ 平移 $M(c_1+c_2)$、$\boldsymbol E_2$ 平移 $q(c_1+c_2)$、$h_E+2h_F$ 平移 $6(c_1+c_2)$ 时，`eq:ck15` 左边不变 | 给定 `eq:ck15` 与三个平移量 | `eq:ck15` 的来源（V1） |
| S2 | $h_E=h_F=0$ 时 `eq:ck15` 与 `eq:ck15a2` 等价（$E^{\rm eff}_2=\boldsymbol E_2-\dot{\mathcal A}_C$（旧记号 $e_2$、$a_C$），$\dot h_C=D^C_2$） | 给定 `eq:ck15` | 同上 |
| S3 | `eq:ck15a2` 恰是主关系在源为零、二阶数据 $D^A=-2\boldsymbol a_2$ 下的形式：$w_1A_Dd_2=0\iff$ `eq:ck15a2`（用 L3） | 给定矩阵 | 二阶近区场的结构 |
| S4 | 磁型三个解满足 `eq:dip-mag`。旋转解改用自旋 $J$ 参数化以消去 $1/q$；若保留 $\mu$ 参数化，则加前提 $q\neq0$ | 给定方程（V2 独立推出） | 解的完备性、视界正则性 |
| S5 | $H_0=r$ 满足 `eq:dip-ode`；降阶后 $v'=1/D^2$ 满足降阶方程（全为有理函数，不涉及对数） | 给定方程 | 视界处发散的判断 |
| S6 | 电型不变量 $I_1,I_2,I_3$ 满足对应的方程组，且 $q=M$ 时 $I_1=0$ | 给定方程组（V2） | 由不变量推出“诱导偶极为零”的论证 |
| S7 | `dmag` 的代数部分：所列外场显式解的 $1/r$ 偶极系数为零；线性化 Kerr–Newman 解满足 $\mu=qJ/M$（前提 $M\neq0$；$g$ 按 $\mu=g\,qJ/(2M)$ 定义，故 $g=2$） | 给定三个解（S4） | 物理上的 $\chi=0$：还需要“视界正则的解只有这三个”（奇点附近的级数解分析）和边界条件，留给 V2 与文中论证 |
| S8 | `ddecay` 的极端情形：$q=M$ 时闭式 $H_0=-r/[3(r-M)^3]$ 满足 `eq:dip-ode` | 给定方程 | 非极端时 $\int D^{-2}$ 在视界发散、大 $r$ 处趋于 $-1/(3r^2)$（积分与渐近，属实分析） |
| S9 | `l2tid`：给定的 $\ell=2$ 潮汐解满足所给的线性化方程 | 给定方程（V2 独立推出）与解 | 解的来源与归一化 |
| S10 | `mpX`：给定 $X$ 的公式，代入 $L=3,5,9$ 得到 $-\tfrac{221}{20480}M^3$、$-\tfrac{19}{14580}M^3$、$-\tfrac{47}{500000}M^3$，均不为零 | 给定 $X$ 的公式（来自 `ck2iii_mp.py`，未独立复算） | $X$ 公式本身的计算 |
| S11 | `mass` 的系数代数：给定 $\ell=0$ 拟设下 $\bar r^2\,n^iG_{0i}$ 的球面平均为 $\bar r k_2+g_1+k_1$、空间度规的 ADM 质量为 $(g_1+k_1)/2$，则 $\bar r^{-2}$ 系数等于 $2\,\delta\dot M$；再给定源的 $\ell=0$ 分量各幂次为零，推出 $\delta\dot M=0$ | 给定这两个计算结果（V3 独立复算） | 曲率与源本身的计算；对称性论证 |
| S12 | `cross0` 的条件式：给定三阶近区方程组（线性方程组，含双线性源项），存在一个显式的行组合消去全部未知量，得到的 $a_2$ 关系中双线性项系数为零（证书由脚本给出，Lean 检验） | 给定方程组（从我们的程序导出，V4 独立复算后改为其结果） | 方程组本身的计算 |

S1–S3 只依赖已有矩阵与 V1，S4–S9 依赖 V2 独立推出的方程，S10 依赖我们自己程序给出的 $X$ 公式（V5 若做，再改为依赖独立复算的公式；V5 不做时，$X$ 的来源仍只有原程序），S11 依赖 V3，S12 依赖 V4。

**参数范围与分母**：每条定理把所需前提写进陈述，供 `field_simp` 使用。一般前提是 $M\neq0$；有 $1/q$ 时加 $q\neq0$ 或改参数化；涉及视界的陈述区分非极端（$M>0$，$|q|<M$）与极端（$q=M$）。这些定理放进 `lean/ChargedBH/Statement.lean` 的新一节，证明放新文件 `Second.lean`，照阶段 3 的检查（`check.sh`、`numeric_check.py`、Codex 复查陈述）。依赖图中新增对应的代数引理节点。独立复算完成后，升级的是相应的**计算节点** `ck15`、`dmag`、`dinv`、`mass`、`cross0`、`l2tid`（做了 V5、V6 时再加 `bgX`、`mpX`、`gdiff`）。`ddecay` 中视界发散的判断原定不升级，后来因第一轮盲算方独立分析了视界奇性（`docs/charged_bh_motion/verification/blind/verif_blind2_report.md` V2），2026-11-30 升为 🔵。`dip0`、`eom2vac`、`eom2ev`、`eom2` 等含视界或协变论证的**物理结论节点**保持“文中论证”，不因独立复算或 Lean 而升级。

### 4.3 仍只能靠文中论证的部分

P 规范的存在、协变论证 `eq:eom2`、诱导偶极为零中关于视界与完备性的推理、一般电真空的归属原则，以及磁场与含时情形的类推。依赖图中照实标注。

### 4.4 交付与验收

- 第一轮：规格 `docs/charged_bh_motion/verification/blind/verif_blind2_spec.md`，比对报告 `docs/charged_bh_motion/verification/blind/verif_blind2_report.md`，存档以 `blind2_` 为前缀。第二轮：`docs/charged_bh_motion/verification/blind/verif_blind3_spec.md`、`docs/charged_bh_motion/verification/blind/verif_blind3_report.md`，存档以 `blind3_` 为前缀。存档都放 `derivations/p1/code/`。
- 验收：V1–V3（及所做的 V4–V6）与我们一方逐项一致，访问审计干净；S1–S12 通过 `check.sh` 与 Codex 复查；依赖图中只升级计算节点与代数引理节点，物理结论节点不变；进度表更新。

### 4.5 步骤与时间

| 步骤 | 内容 | 预计 |
|---|---|---|
| 1 | 第一轮：V1–V3 合并规格 → Codex 审查 → 盲算 → 审计 → Codex 比对 | 1–2 天 |
| 2 | S1–S3 | 半天 |
| 3 | S4–S10 | 1–1.5 天 |
| 3′ | S11（V3 之后）、S12（V4 之后，需先导出方程组与证书） | 1 天 |
| 4 | 第二轮：V4 规格 → Codex 审查 → 盲算 → 审计 → Codex 比对 | 1–1.5 天 |
| 5 | 可选：V5、V6 | 视情况 |

---

## 阶段 5：系数 1/5 的解析推导（主线收尾）

**负责**：CC。

- 开始前的状况：`eq:Deltap` 的 1/5 来自数值外推（$R$ 到 2400），是正文唯一只有数值证据的结论。
- 任务：在 MP 适配切分下对 $\Delta'$ 做符号的大 $R$ 渐近展开，读出 $R^{-3}$ 项的精确系数。先做 $m_2=e=1$，再试一般的 $m_2$、$e$，推不出来就停在特例。
- 验收：符号结果与现有数值在所有已算参数点上一致。正文 §6.3 与结论改为“解析得到”，节点升为 🔵。
- 如果得到的不是 1/5，停下报告。

**结果**（2026-11-30）。`ab_fifth_symbolic.py` 把数值程序 `ab_rule3p.py` 的每一步改写为 $\varepsilon$、$r$ 的双变量截断级数，系数是 $c$、$l$ 的精确有理式：平衡条件逐阶解出 $m_1$，局部质量展开到 $\varepsilon^3$，源 2 的 $x_2^2$ 用牛顿迭代，$\psi_1,\psi_2$ 的 $\varepsilon^0$–$\varepsilon^2$ 系数取 $r^0$ 的 $\ell=0$ 与 $r^1$ 的 $\ell=1$ 投影。$Q$ 取符号时局部质量一步跑不动，所以对 $Q=\tfrac12,\tfrac54,\tfrac32,\tfrac74,2,3$ 分别让 $l$ 取符号：

- 六次的 $\varepsilon^1$ 残差都恒为零；$R^{-3}$ 系数分别是 $9/80,\ 81/1280,\ 5/16,\ 1089/1280,\ 9/5,\ 64/5$，都精确等于 $(Q^2-1)^2/5$。$Q=\tfrac12$ 在 $Q<1$ 一侧。
- 由其中四个 $Q$ 读出闭式（$m_2=e=1$，$l=R-1$）
  $$\Delta'=\frac{(Q^2-1)^2}{5}\,\frac{l^2-\tfrac14 l+\tfrac54(Q^2-1)}{(l+1-Q^2)^3\,(l^2+Q^2-1)},$$
  另两个 $Q$ 的全部 $l$ 依赖、以及三个新的 $(Q,l)$ 点都与之精确相等（`ab_fifth_check.py`）。
- 与数值程序的交叉检验：$Q=\tfrac32,\ R=11$ 处符号结果 $317/694575$ 与 `ab_rule3p.py` 在 18 位上一致。
- 符号 $Q$ 的尝试（2026-11-30，`ab_fifth_symbolicQ.py`）：平衡条件改为逐阶精确求解；局部质量中的两个根式 $\sqrt{Q^2-1}$、$\sqrt{l^2+Q^2-1}$ 用有理参数化 $Q=(t^2+1)/(2t)$、$l=\kappa(s^2-1)/(2s)$ 消去（$t,s>1$ 覆盖 $Q>1$、$l>0$）。程序在 $Q=3/2$ 上复现闭式。$Q$ 取符号时平衡条件与源 2 的场在 10 分钟内完成，组装 $H,\Phi$ 一步超过一小时未完成，按事先约定停止。可能的改进：在乘出 $H$ 之前先对 $c$ 投影。
- 限度：每个 $Q$ 的 $l$ 依赖是推导出来的；对一般 $Q$ 的闭式是从有限个 $Q$ 归纳、再用独立点检验，不是 $Q$ 取符号的推导。一般 $m_2$、$e$ 没有做。

---

## 阶段 6（v2，可选）：类别 B 的 Lean 检验

前提是相应的方程已经独立推出。对象：RN 解、$\ell=2$ 潮汐解、近极端拉氏量。诱导偶极的显式解（磁型三个解、$I_1,I_2,I_3$、$H_0$）已并入阶段 4 的 S4–S6。方程写成显式有理函数，Lean 用 `field_simp; ring` 检验。Lean 只证“所列显式解满足方程”，解的完备性仍是分析结论。

---

## 文中论证节点的再分类（2026-11-30）

用户问式 (4)–(6) 为什么是“文中论证”而不进 Lean。逐个检查了当时（拆分 `scaling` 之前）依赖图中的 27 个 📝 节点，分为四类，互不重叠：纯代数 7 个、定义 1 个、手算 1 个、分析或汇总 18 个，合计 27。式 (5) 是 `scaling` 节点里的一部分，不单独计数，后来拆成新节点 `scaled`。拆分以后，📝 节点为 26 个（`Rdef` 改归 🏁，`scaling` 仍为 📝，只剩从 jet 到场一步）。

**一、纯代数，可以写成 Lean 定理（7 个）**。形式上是手写的推理，内容是有限代数，可以按“给定前提之后的代数”写进 Lean。
- `scaling`：式 (4) 的标度对称（联络、Ricci、Einstein 张量、能动张量、Maxwell 散度在 $(g,A)\to(c^2g,cA)$ 下的齐次性，坐标 jet 层面）与式 (6) 的分量关系（坐标变换中 $\lambda$ 相消）。**已完成**（`lean/ChargedBH/Scaling.lean`，6 条定理，Lean 共 44 条；节点拆为 `scaled`（🏁）、`scalealg`（✅）、`scaling`（📝，只剩从 jet 到场一步））。
- `ordmatch`：式 (9)→(10) 的重新编号，$\lambda^j(\lambda\bar r)^{i-j}=\lambda^i\bar r^{i-j}$。展开本身的存在属于假设 (iii)。**已完成**（Lean `double_near`，节点拆为 `ordalg`（✅）与 `ordmatch`（📝，展开的存在））。
- `hier`：式 (16) 由 (13)、(15) 逐阶读系数，含 $2\mathcal Q$ 因子（形式幂级数与对称多线性映射的代数）。**已完成**（Lean `hier`；节点拆为 `nearexp`（🏁 定义）、`hieralg`（✅）、`hier`（渐近展开的唯一性也已进 Lean，`hier_unique`，✅；前提 $O(\lambda^4)$ 留在 `nearexp`））。式 (14) 一并完成（Lean `rn_iso`，新节点 `RNalg`）。
- `Qid`：式 (27) 从 $\phi^*\mathcal E[G]=\mathcal E[\phi^*G]$ 的 $\mu_1\mu_2$ 阶读出恒等式的那一步。前提“场方程的微分同胚协变”本身是几何事实，不在 Lean 中。
- `limits`：表 1 各极限，把 $q=0$、$E=0$ 等代入 \eqref{eq:eom1}。
- `testbody`：Lorentz 力方程在 Fermi 坐标中对位移和扰动的线性化（截断多项式）。
- `cconst`：式 (33)（原 (31)，2026-12-01 近区一阶解编号后顺延）常数度规的组成（背景在位移点的 Taylor 展开）。

**二、其实是定义，应归 🏁 出发点（1 个节点）**：`Rdef` 二阶正则场的定义 `eq:Rdef`（已改归）。另有式 (5) 近区场的定义，原在 `scaling` 节点内，已拆为新节点 `scaled`（🏁），不计入 27。

**三、手算的计算，应独立重算而非进 Lean（1 个）**：`Sr0`，远区奇异场 $r^0$ 项由 Hadamard 展开写出。它与近区一阶解的固定系数逐项一致（`near1` 已 🔵），这是交叉检验，但 Hadamard 一侧没有独立实现。

**四、真正的分析论证或汇总（18 个）**：`conseq`（光滑性推论）、`ordH`（多极量级计数）、`classify`、`sector`（对称性分块）、`dimpar`（量纲与宇称）、`far1`（引理 B）、`data2`、`mono`、`nolocal`、`dip0`（完备性与视界正则）、`Pg`（P 规范存在）、`vacprem`、`evprem`、`nearext`，以及汇总节点 `eom1`、`eom2vac`、`eom2ev`、`eom2`。它们涉及极限、光滑性、解的存在或几条结论的组合，留在文中。

顺序：`scaling`（式 (4)–(6)）与 `ordmatch` 的代入已做。2026-11-30 用户定下原则：能进 Lean 的都要进 Lean。`hier` 的系数归并与 (14) 已做。待做清单以依赖图“能否进 Lean”一栏中标“可以”“原则上可以”的节点为准。2026-12-01 又完成 `testbody`、`cconst`、`limits`、`Qid`（系数一步）、`match1`、`r2L`（`FirstOrder.lean`、`NearExtremal.lean`，共 58 条）。随后完成 `Bon0`（`bonnor_limit`）与 `B1`（`ab_B1`），共 60 条。`ABinv` 原先估计需完整度规函数、数天，与用户商定不做；用户随后让我一试，发现给定棒上 $\kappa_1$ 的公式后，“沿视界为常数”在平衡条件下是精确的多项式恒等式，用 SymPy 证书在 Lean 中完成（`ab_kappa_const`、`ab_rplus`，共 62 条）。至此依赖图中标“可以”“原则上可以”的节点全部进了 Lean。依赖图“节点与论文的对应”表新增“能否进 Lean”一栏，逐个写明理由。

---

## 明确不做

- 在 Lean 里从头定义曲率、做线性化计算
- 形式化解族存在、匹配渐近展开、引理 B 的微局部分析
- 区间算术加固数值（直接做阶段 5 的符号推导）
- ZP 局部系数的独立检验（Ernst 解、Ovcharenko–Podolský 解），属于物理后续工作
- 二阶电真空中只含背景项的大计算（`ckpt2_axi.py` 等，即阶段 4 的 V5）默认不做，列为可选

---

## 写进论文的部分（中英两版同步）

阶段 1–3 完成后：
1. 附录 D（中文）和英文版相应位置加一段：矩阵由独立实现（写明工具）从场方程重算一致；§3.3–3.4 与附录 C 的线性代数结论已在 Lean 4 中检验；全部结论的依赖图及各节点状态见仓库链接。
2. 致谢中的 AI 使用声明：用了哪些模型和工具做推导、符号计算和起草，作者做了哪些核对，代码在哪里。措辞由作者定。
3. 阶段 5 完成后，改 §6.3 与结论中关于 `eq:Deltap` 的表述。

公开仓库属于对外操作，链接写进论文之前先确认。

---

## 顺序与时间

| 阶段 | 内容 | 依赖 | 预计 |
|---|---|---|---|
| 1 | 依赖图 | 无 | 1 天 |
| 2 | 盲重算三项 | 规格（CC 写，审阅者核对） | 1–2 天 |
| 3 | Lean L1–L10 | 阶段 2 的比对 | 3 天 |
| 4 | 第 5 节的独立复算（V1–V4）与 Lean（S1–S12） | 阶段 2、3 | 3–4 天 |
| — | **放上 dongxiv（v1）** | 1–4 完成 | |
| 5 | 1/5 的解析推导 | 无 | 视难度 |
| 6 | 类别 B 的 Lean 检验 | 方程已独立推出 | v2 |

阶段 1、2 可以并行，阶段 5 随时可以开始。

## 需要作者决定的事

1. 盲重算：已定（2026-11-29），由 CC 启动全新子代理并做访问审计，工具用 Maxima ctensor，比对由 Codex 做。
2. 是否同意安装 Lean 工具链与 Mathlib 缓存（数 GB）。
3. 依赖图和 Lean 项目最终是否公开，随代码一起还是单独。

## 问题记录

- 2026-11-30：V4 中三条 Maxwell 辅助条件（$PB_{1,2}-2PC_{1,2}$ 加交叉源）两边系数不同，原因是低阶场的代表（自由参数置零的基）不同，尚未写出两种代表间的规范变换来比较。它们约束远区一阶场的 $r^2$ 系数，不进入二阶运动。附录 B.4 正文给出的 $2a_B-4a_C$ 关系是我们这一代表下的形式，宜注明“在我们的规范代表下”。

- 2026-11-30：第一轮比对发现 V1 的盲算消元以 $q\neq0$ 为前提，$q=0$（Schwarzschild 中的中性物体）需要单独消元才能称为被独立覆盖。纯引力情形的二阶运动已有 Pound、Gralla 的文献结果。

（验证中发现、但不在主线上的问题记在这里，不展开。）
