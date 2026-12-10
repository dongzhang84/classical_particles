# 盲重算比对报告：阶段 4 第一轮（V1–V3）

> 记号对照（2026-12-01）：论文现将电磁势扰动记为 $\mathcal A$（一阶 $\mathcal A^{(1)}$，二阶 $\mathcal A^{(2)}$），远区数据 $e$ 记为 $E^{\rm eff}$，荷质比写作 $|q|/M$。本文件是历史记录，保留原记号：$a\to\mathcal A^{(1)}$，$b\to\mathcal A^{(2)}$，$e\to E^{\rm eff}$。

计划见 `docs/charged_bh_motion/verification/verif_plan.md` 阶段 4，规格见 `docs/charged_bh_motion/verification/blind/verif_blind2_spec.md`。第 1–3 节由 CC 填写，第 4、5 节由 Codex 填写。CC 不参与比对。

## 1. 运行记录（CC）

- 盲算方：CC 用 Agent 工具启动的全新 general-purpose 子代理，不继承本对话。2026-11-30 运行，约 37 分钟，113 次工具调用。
- 工作目录：仓库外的作业临时目录 `…/jobs/7d3554db/tmp/blind2/`，开始时只有交付版规格 `spec.md`。
- 工具：Maxima 5.50.0 加 ctensor。Python 只用于整理输出和编辑 `.mac` 文本。
- 盲算方报告：V2、V3、V1 全部完成，第 5 节自检全部通过，`notes` 中记录 12 处自行判断。
- 盲算方发现的一个工具问题：ctensor 自带的截断模式（`ctayswitch`）在 `ctaypov=N` 时只对 $N-1$ 阶正确。它没有使用这一模式，改为对完整度规调用 `christof`/`ricci`，自己用 `ratweight`/`ratwtlvl` 和截断的逆度规做截断。阶段 2 的盲算没有用到这个模式（见其源文件），不受影响。

## 2. 访问审计（CC）

逐条检查了盲算方的全部 113 次工具调用：

- 112 次 Bash，1 次 Read。Read 的对象是 `…/tmp/blind2/spec.md`。
- Bash 命令中出现的路径只有盲算目录和 `/opt/homebrew`（Maxima）。少数命令不以 `cd …/blind2` 开头：在盲算目录内建子目录、`sleep`、结束自己的 Maxima 进程（`pkill -f`）、查询本机内存与 CPU（`sysctl`）、查看 `maxima --help`，都不涉及其他文件。
- 没有访问 `~/Projects/` 或上一轮的 `…/tmp/blind/`，没有网络访问。

结论：访问审计干净。

## 3. 比对材料

| 文件（均在 `derivations/p1/code/`） | 内容 |
|---|---|
| `blind2_results.json` | 盲算方结果（原样复制） |
| `blind2_V1_m2_eqs.txt`、`blind2_V1_m3_eqs.txt` | V1 两阶的原始线性方程 |
| `blind2_V1_m2_rref.txt`、`blind2_V1_m3_rref.txt` | 行最简形，数据列在最后 |
| `blind2_V1_variables.txt` | 变量顺序与数据、未知列的划分 |
| `blind2_maxima_run.tar.gz` | 盲算方全部源文件、日志、中间数据与规格 |
| `blind2_ours.txt` | 我们一方的结果：依次运行 `l1_response.py`、`l1_solve.py`、`l1_gauge.py`、`l1_decaying.py`（V2 的 $\ell=1$）、`ckpt15_l2.py`（V2 的 $\ell=2$）、`mass_flux_identity.py`、`mass_flux_l0.py`（V3）、`ckpt15_l1.py`、`ckpt15_analyse3.py`（V1）的输出 |
| `blind2_ours_export.sh` | 生成 `blind2_ours.txt` 的脚本 |

**V1 的命名对应**。我们的程序（`ckpt15_l1.py` 的 `l1_form`）用 12 个结构名，加标签 `g`（二阶近区场）或 `k`（三阶拟设）、$\varepsilon$ 的次数、分量号；$t_0$ 导数加后缀 `d`：

| 我们 | 盲算规格 | | 我们 | 盲算规格 |
|---|---|---|---|---|
| `h00` | `A` | | `hMij` | `MH` |
| `hB`、`hC` | `B`、`C` | | `a0` | `P0` |
| `hM` | `MB` | | `aB`、`aC` | `PB`、`PC` |
| `hD`、`hE`、`hF` | `D`、`E`、`F` | | `aM` | `MP` |

$\bar r$ 的幂次 $p$ 由近区阶 $m$ 与 $\varepsilon$ 次数 $k$ 定出：$p=m-k$。例如 `hCg2_1d` 是二阶场 $\varepsilon^2\bar r^0$ 上 `C` 的 $x$ 分量的 $t_0$ 导数，对应盲算的 `dC_2_0_x`；`hEk1_1` 是三阶拟设 $\varepsilon^1\bar r^2$ 上的 `E`，对应 `E_1_2_x`。数据：我们的 `A2`、`F2`、`B2`（二阶）对应 $\boldsymbol a_2$、$\boldsymbol E_2$、$\boldsymbol B_2$；`a`、`E`、`B`（一阶）对应 $\boldsymbol a_1$、$\boldsymbol f$、$\boldsymbol b$。

**比对时请注意**：
- 两边的消元顺序与自由参数的选取不同，V1 的条件应按行空间比较，而不是逐字比较。盲算方在 `notes` 第 10–12 条说明了它的顺序与 $q\neq0$ 的前提。
- 正文 `eq:ck15` 是在我们的变量选择下写出的；两边含 $\boldsymbol a_2$ 的条件若形式不同，需判断差别是否来自变量选择（例如某些二阶自由参数的时间导数），而不是直接视为不一致。
- V2 的 $\ell=2$：盲算方给出含规范参数的通解，需判断我们一方的解是否属于其中。
- V3.2：盲算方用 $G_{ab}-8\pi T_{ab}$，我们一方用 $R_{ab}-8\pi T_{ab}$ 形式。两者相差 $\tfrac12g_{ab}R$，而 $R$ 在一阶解上为零（电磁应力张量无迹），所以 $(0i)$ 分量在所取的阶上应一致，请比对时确认；$E_{00}$ 的 $\ell=0$ 部分只作参考。

## 4. 比对结果（Codex 填写）

以下比较使用仓库中的盲算原始输出与 `blind2_ours.txt`，系数运算均为精确有理式。盲算方的 V1 消元假设 $M,q,q^2+M^2\ne0$；对物理区域 $M>0$、$0<|q|\le M$，这些分母均不为零。特别地，$q=0$ 不在这次 V1 消元的直接覆盖范围内。

### V2：RN 静态响应

- **磁宇称 $\ell=1$：一致。** 两条常微分方程逐项相同。盲算列出的三个 Laurent 解是旋转规范模 $(h_0,w)=(r^2,0)$、自旋模 $((q^2-2Mr)/r^2,q/r)$ 和外场模 $(2qr,(r^2-3q^2)/2)$；它们分别对应我方 `h0[2]`、取 `w[-1]=q`、取 `w[2]=1/2`。盲算还单独分析非 Laurent 解的视界奇性；这部分超出我方导出文件的显式解比对，但与正文的排除结论一致。
- **电宇称 $\ell=1$：一致，注明极端归一化。** 五个规范变换式与 `l1_gauge.py` 一致。盲算在 $r^{-6}$ 至 $r^6$ 的 Laurent 窗口内得到 23 个自由参数，我方较窄窗口得到 13 个；两边都只有一个非规范幅度，其余为随窗口变化的规范参数。盲算的三个不变量以 $I_1=\lambda r$ 归一化；令 $\lambda=\tfrac23\kappa(q^2-M^2)$ 后，$I_1,I_2,I_3$ 与我方输出及正文 §5.1 三个多项式逐项相同。这个 $\lambda$ 归一化在 $q^2=M^2$ 退化，不能直接把盲算结果中的分式代入极端值；先换成 $\kappa$ 归一化再取极限，得到 $I_1=0$、$I_2=2\kappa M(r-M)^2$、$I_3=\kappa Mr^2(r-M)$。盲算的 $H_0$ 方程、解 $r$ 与 $r\int D^{-2}\,dr$、无穷远首项 $-1/(3r^2)$、非极端与极端视界奇性均与正文一致。$q=0$ 单独结果区分了无穷远存在的衰减解与视界正则的外场解：前者含对数并在视界奇异，后者没有诱导偶极。
- **潮汐 $\ell=2$：一致。** 两边都不给潮汐数据附加约束。把盲算通解中磁型规范参数设为零，电型参数按下表选择后，$g_{00},g_{0i},g_{ij},A_0,A_i$ 在 $\varepsilon\bar r$ 与 $\varepsilon^2\bar r^0$ 两阶的十组系数与 `ckpt15_l2.py` **全部逐项相同**。表中的 `E_1,nE_1,0iE_1,0iEn_2,AE_1,AEn_2,E_2,nE_2` 是我方输出中的自由参数；未列的盲算参数取零。

  | 盲算参数 | 对应选择 |
  |---|---|
  | $gE1,gE2$ | $0iE_1,\ AE_1$ |
  | $gE3,gE4$ | $(E_1+4M-nE_1)/2,\ nE_1$ |
  | $gE6,gE7$ | $-2(M\,0iE_1+0iEn_2),\ q\,0iE_1-2AEn_2$ |
  | $gE8,gE9$ | $M(E_1+nE_1+4M)-nE_2,\ E_2$ |
  | $gE5,gE10,gB1,\ldots,gB10$ | $0$ |

**一处正文表述需订正。** 盲算方在 $a_t=K=0$ 规范中找不到单独只含 $H_0$ 的 Einstein 分量；它从 $E_{tt}$ 与 Maxwell 时间分量的组合推出正文 `eq:dip-ode`。我方 `l1_response.py` 印出的单独 Einstein 分量也仍含 $H_2$ 或 $h_1$，支持这一点。方程和解本身一致；正文 §5.1 的“one component of the Einstein equation involves only $H_0$”及附录 B.2 的同类说法应改成“由 Einstein–Maxwell 方程的一个组合得到”。

### V3：质量变化率

- 通量恒等式逐项一致：$r^2\langle n^iG_{0i}\rangle=rk_2+g_1+k_1$，空间度规的 ADM 质量变化率为 $(g_1+k_1)/2$。盲算以具体单极 $m(t)$ 复核了两式。
- 一阶外场部分先独立给出 $M\boldsymbol a=q\boldsymbol E$，其 $\bar r^0$ 响应与我方结果可通过自由规范参数对应。两方的二次源在 $(0i)$ 行球面平均的每个所取 $\varepsilon$、$\bar r$ 幂次上均为零；盲算还报告在其选取的响应延拓中，代入运动条件之前也为零。
- $E_{00}$ 的参考输出不逐值一致，原因是两方分别用 $G_{ab}-8\pi T_{ab}$ 与 $R_{ab}-8\pi T_{ab}$。例如 $\varepsilon^0$ 行两方相差 $q^2|\boldsymbol E|^2/M^2$；它不用于质量通量结论。所比较的 $(0i)$ 二次项没有这个差别：背景 $g_{0i}=0$，且一阶解的标量曲率为零，所以两种场方程在该行的所取阶次一致。

### V1：真空三阶可解条件

- $m=2$：双方唯一的数据条件都是 $M\boldsymbol a_1=q\boldsymbol f$；磁型数据自由。
- $m=3$：双方的自由参数选取不同。用盲算 $m=2$ 行最简形中的关系
  $$\dot C_{2,0}=\frac{\dot{PB}_{3,-1}+\dot{PC}_{3,-1}}q$$
  及其他已解系数的导数式，把我方 `ckpt15_analyse3.py` 的 27 条数据条件改写到盲算变量后，**27 条分别与盲算的 27 条条件作精确有理式恒等比对，全部相同**。盲算另显式列出 $M\dot{\boldsymbol a}_1=q\dot{\boldsymbol f}$ 的三个分量；我方程序在对 $m=2$ 解求导时已将其用于代入，故输出列表少三条。这说明两边的条件空间一致，差异仅在低阶导数条件是否再次列出。
- 特别是含 $\boldsymbol a_2$ 的条件在上述替换后是
  $$6M\boldsymbol a_2-6q\boldsymbol E_2+6M\dot C_{2,0}+6q\dot{PC}_{2,0}-(M^2-q^2)(E_{1,2}+2F_{1,2})=0.$$
  其中 $\dot C_{2,0}=\dot h_C$、$\dot{PC}_{2,0}=\dot a_C$、$E_{1,2}=h_E$、$F_{1,2}=h_F$，正是正文 `eq:ck15`。盲算报告的规范平移 $a_2\mapsto a_2+M(c_1+c_2)v$、$E_2\mapsto E_2+q(c_1+c_2)v$、$E_{1,2}+2F_{1,2}\mapsto E_{1,2}+2F_{1,2}+6(c_1+c_2)v$，代入此条件抵消，亦与正文相同。

保留的限制：盲算的 V1 行最简形需要 $q\ne0$；此次没有用独立 Maxima 消元核对 $q=0$ 时的完整三阶条件。含 $a_2$ 的最终式在 $q\to0$ 时有良好极限，但这不自动证明特殊点没有额外条件。

## 5. 结论（Codex 填写）

**第一轮盲重算在上述参数范围内通过比对。** V1 的 `eq:ck15`、V2 的偶极方程与显式响应、$\ell=2$ 潮汐解、V3 的质量通量系数与零源，均得到独立 Maxima 计算支持。此结论只升级相应计算节点的证据；诱导偶极为零和二阶运动方程仍包含视界正则性、P 规范、协变及归属原则等分析步骤，不能称为 Lean 已证。

交给 CC 的两项后续处理：第一，订正 §5.1／附录 B.2 对 `eq:dip-ode` 来源的描述；第二，如要声称 `ck15` 的独立复算覆盖 $q=0$，需针对该特殊点再做消元检查。其余没有阻碍阶段 4 的 Lean S1–S11 继续进行的差异。V4 与依赖它的 S12 按计划另做。
