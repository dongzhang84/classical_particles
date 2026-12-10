# 盲重算比对报告：阶段 4 第二轮（V4，电真空中的交叉项）

计划见 `docs/charged_bh_motion/verification/verif_plan.md` 阶段 4，规格见 `docs/charged_bh_motion/verification/blind/verif_blind3_spec.md`。第 1–3 节由 CC 填写，第 4、5 节由 Codex 填写。CC 不参与比对。

## 1. 运行记录（CC）

- 盲算方：CC 用 Agent 工具启动的全新 general-purpose 子代理。2026-11-30 运行，约 17 分钟，48 次工具调用。
- 工作目录：仓库外 `…/jobs/7d3554db/tmp/blind3/`，开始时有交付版规格 `spec.md` 和上一轮盲算目录的副本 `round1/`（按 Codex 意见允许复用，其中不含我们一方的任何结果）。
- 工具：Maxima 5.50.0 加 ctensor，没有用 `ctayswitch`。复用了上一轮的 `lib.mac`、`cart.mac`、`conv.mac`，改编了 `v1common.mac` 的辅助函数，重跑了 $m=2$ 程序。
- 盲算方报告：六项任务完成，自检全部通过（极化恒等式在 14 个分量、$\varepsilon^0$–$\varepsilon^3$ 上一致，且非空；可选的纯规范检验通过，反例按预期失败）。`notes` 中记录了自行判断，见 `blind3_results.json`。
- **盲算方发现上一轮程序的一处局限**：上一轮 `lib.mac` 的逆度规级数（`neumann()`）只在所有扰动都从 $\varepsilon^1$ 开始时正确。本轮 $U_b$ 从 $\varepsilon^0$ 开始，盲算方把级数延长了两项。上一轮的 V1、V2 中扰动都从 $\varepsilon^1$ 开始，不受影响；**上一轮 V3.2 的一阶外场部分从 $\varepsilon^0$ 开始，请 Codex 核对那一项是否用了这个逆度规**（其结果已与我们一方一致，见 `docs/charged_bh_motion/verification/blind/verif_blind2_report.md`）。

## 2. 访问审计（CC）

逐条检查了 48 次工具调用：

- 全部是 Bash，路径只在 `…/tmp/blind3/`（含 `round1/`）和 `/opt/homebrew`（Maxima）内。
- 两条命令以 `kill` 开头（结束它自己的 Maxima 进程），随后 `cd …/blind3`。一条命令读取了 `/private/tmp/…/tasks/ba2j36j4d.output`，这是它自己在后台运行 Maxima 时由工具生成的输出文件，不是其他目录的内容。
- 没有访问 `~/Projects/`、`…/tmp/blind/` 或 `…/tmp/blind2/`，没有网络访问。

结论：访问审计干净。

## 3. 比对材料

| 文件（均在 `derivations/p1/code/`） | 内容 |
|---|---|
| `blind3_results.json` | 盲算方结果：完整的 $U_b$、$U_1$（置零的系数逐个列出）、三阶条件、含 $\boldsymbol a_2$ 的条件、含双线性源的条件、自检 |
| `blind3_V4_m3_eqs.txt`、`blind3_V4_variables.txt`、`blind3_V4_m3_rref.txt` | 三阶双线性方程、变量与数据列划分、行最简形 |
| `blind3_maxima_run.tar.gz` | 盲算方全部源文件、日志与中间数据（不含 `round1/` 副本） |
| `blind3_ours.txt` | 我们一方的结果：`ck2nz.py` 写出的置零后的低阶场 `solb`、`sol1`，三阶双线性方程、消元条件与自由量 |
| `blind3_ours_export.py` | 由 `ck2nz.py` 的输出生成 `blind3_ours.txt` |

命名对应见 `docs/charged_bh_motion/verification/blind/verif_blind2_report.md` 第 3 节。

**比对时请注意**：
- 两边“自由参数取零”所用的基不同，低阶场 $U_b$、$U_1$ 可能差一个规范变换。按规格，先对齐低阶场的规范，再判断 $\boldsymbol a_2$ 条件中的交叉项。盲算方也指出，它的结论是对它所交付的 $U_b$、$U_1$ 而言的。
- 盲算方把“$\ell=1$ 投影”理解为总角动量 $J=1$（反对称部分），对称部分（$J=0,2$）不在 $\ell=1$ 拟设内，单独保存在 `V4_bilinear_source_full.txt`（在存档中）。
- 盲算方假设 $M$、$q$、$q^2+M^2$、$q^2-3M^2$ 都不为零。

## 4. 比对结果（Codex 填写）

### 4.1 低阶场与规范

双方的 $m=1$、$m=2$ 数据条件分别是 $M\boldsymbol a_0=q\boldsymbol E$ 和 $M\boldsymbol a_1=q\boldsymbol f$。盲算交出的 $U_b,U_1$ 均通过其 Maxima 原始方程；我方置零后的场也通过本方方程。两方固定的外场数据及运动条件一致，但“自由参数取零”采用不同的消元基，**低阶场并非同一个系数代表**。例如盲算 $U_1$ 的 $\varepsilon^2\bar r^0$ 度规 $A$ 系数在其自由参数置零后是
$$A_{2,0}=\frac{5q^4-6M^2q^2+M^4}{2q^3}\,\boldsymbol f,$$
而我方相应系数是 $5q\boldsymbol f$。因此辅助条件中同名的远区 $r^2$ 数据不能未经规范转换就逐值比较。盲算报告了全部 54 个 $U_b$、48 个 $U_1$ 置零分量和完整场，足以定位这一差异；本轮没有构造两种代表间的完整低阶规范矢量及其诱导的三阶数据变换。

### 4.2 三阶双线性条件

盲算给出 84 条去重后的原始方程、秩 36 和 24 条数据条件。**我方导出文件中“conditions on the data”为空是我方 `ck2nz.py` 的列划分错误，不是场方程给出零条条件**：它把 $\varepsilon^1\bar r^2$ 的远区数据也作为可消去的未知量。仓库原有的 `ck2nz_analyse.py` 已试图另行分类这些列，但没有被 `blind3_ours_export.py` 运行。Codex 已修正 `ck2nz.py` 的列划分，并使 `ck2nz_analyse.py` 可快速复现原有 `ck2nz_ii.pkl` 中 90 条投影方程的消元，得到同样的 24 条条件。原始方程数量不同，包含去重与投影方式差异，以下比较在消元后的数据条件上进行。

- **运动条件完全一致。** 两方的三个空间分量均为
  $$6M\boldsymbol a_2-6q\boldsymbol E_2-(M^2-q^2)(h_E+2h_F)=0.$$
  此条件没有 $\boldsymbol E\times\boldsymbol b$、$\boldsymbol B\times\boldsymbol f$ 或其他背景数据与一阶数据的乘积。它是正文 `eq:ck15` 的静态部分；这一结论在两种低阶场系数代表下分别成立，直接支持 `cross0` 节点中“运动条件无额外交叉源”的部分。
- **另外 18 条条件直接一致。** $A_{1,2}=0$、$D_{1,2}=F_{1,2}$、$P0_{1,2}=0$、$MB_{1,2}=MP_{1,2}=0$ 各三条；Einstein 的另一组三条条件也同为
  $$B_{1,2}-2C_{1,2}+2(\boldsymbol E\times\boldsymbol b-\boldsymbol B\times\boldsymbol f)=0.$$
  这些交叉源约束的是远区一阶场的 $r^2$ 系数，不进入 $a_2$。
- **剩余三条 Maxwell 辅助条件尚未完成规范对齐。** 我方低阶场代表给出
  $$PB_{1,2}-2PC_{1,2}-\frac q{2M}(\boldsymbol B\times\boldsymbol f-\boldsymbol E\times\boldsymbol b)=0,$$
  盲算代表则给出 $PB_{1,2}-2PC_{1,2}+c_B\boldsymbol B\times\boldsymbol f+c_E\boldsymbol E\times\boldsymbol b=0$，其中
  $$c_B=\frac{15q^6+41M^2q^4+49M^4q^2-9M^6}{8Mq^3(q^2+M^2)},\qquad c_E=\frac{q(q^2+M^2)}{2M(q^2-3M^2)}.$$
  两方的 $U_b,U_1$ 已明确不同，盲算也指出这些系数依赖其低阶自由参数的选取。**在写出低阶规范变换及其对 $PB_{1,2},PC_{1,2}$ 的作用前，不能把三条辅助条件判为一致，也不能判为场方程冲突。**

盲算的极化恒等式在 14 个场方程分量及所取 $\varepsilon$ 阶上通过，并有非零源与负对照；$\mu_1\mu_2$ 纯规范检验只验证三阶齐次算子。它把双线性源的 $J=0,2$ 部分单独保存，只将 $J=1$ 部分送入本次 $\ell=1$ 拟设；我方投影方程中的交叉积结构与其 $J=1$ 结果相符。

### 4.3 第一轮 V3.2 的逆度规级数

Codex 检查了第一轮归档的 `lib.mac` 和 `v3src.mac`。V3.2 **确实调用** `lib.mac` 中的 `neumann()`，但在 `v3src.mac` 中设 `settrunc(s,5)`，外场扰动 $G_2$ 的最低次数是 $s^2$（数据），响应从 $s^3$ 开始，目标二次源只取 $s^4,s^5$。逆度规 Neumann 级数的第 $n$ 个扰动乘积至少含 $s^{2n}$，故该目标至多需要 $n=2$；旧程序保留到 $n=5$。本轮暴露的“$U_b$ 从 $s^0$ 开始时级数不够长”的问题**不影响第一轮 V3.2**。

## 5. 结论（Codex 填写）

**V4 的核心结论通过独立比对：在双方各自报告的低阶场代表下，三阶运动条件均无背景场与一阶数据的额外双线性源，且条件的完整系数相同。** 两方的其余 18 条条件也相同；三条 Maxwell 辅助条件因低阶规范代表不同而尚未做完规范转换，故本报告不宣称全部 24 条条件已经逐值验收。`cross0` 节点升级时应明确证据覆盖的是运动条件；若计划要求完整方程组通过比对，需补做这三条的规范映射。

我方 `ck2nz.py` 原有的空条件输出来自错误的数据／未知列划分，已修正；原有的 `ck2nz_analyse.py` 也已改为可从缓存方程快速复现 24 条条件。第一轮 V3.2 不受盲算方发现的逆度规级数问题影响。盲算消元假设 $M,q,q^2+M^2,q^2-3M^2\ne0$；其中 $q=0$ 仍需特殊点计算，$q^2=3M^2$ 不在 $|q|\le M$ 的物理区域内。
