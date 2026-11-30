# 盲重算比对报告：阶段 4 第二轮（V4，电真空中的交叉项）

计划见 `docs/verif_plan.md` 阶段 4，规格见 `docs/verif_blind3_spec.md`。第 1–3 节由 CC 填写，第 4、5 节由 Codex 填写。CC 不参与比对。

## 1. 运行记录（CC）

- 盲算方：CC 用 Agent 工具启动的全新 general-purpose 子代理。2026-11-30 运行，约 17 分钟，48 次工具调用。
- 工作目录：仓库外 `…/jobs/7d3554db/tmp/blind3/`，开始时有交付版规格 `spec.md` 和上一轮盲算目录的副本 `round1/`（按 Codex 意见允许复用，其中不含我们一方的任何结果）。
- 工具：Maxima 5.50.0 加 ctensor，没有用 `ctayswitch`。复用了上一轮的 `lib.mac`、`cart.mac`、`conv.mac`，改编了 `v1common.mac` 的辅助函数，重跑了 $m=2$ 程序。
- 盲算方报告：六项任务完成，自检全部通过（极化恒等式在 14 个分量、$\varepsilon^0$–$\varepsilon^3$ 上一致，且非空；可选的纯规范检验通过，反例按预期失败）。`notes` 中记录了自行判断，见 `blind3_results.json`。
- **盲算方发现上一轮程序的一处局限**：上一轮 `lib.mac` 的逆度规级数（`neumann()`）只在所有扰动都从 $\varepsilon^1$ 开始时正确。本轮 $U_b$ 从 $\varepsilon^0$ 开始，盲算方把级数延长了两项。上一轮的 V1、V2 中扰动都从 $\varepsilon^1$ 开始，不受影响；**上一轮 V3.2 的一阶外场部分从 $\varepsilon^0$ 开始，请 Codex 核对那一项是否用了这个逆度规**（其结果已与我们一方一致，见 `docs/verif_blind2_report.md`）。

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

命名对应见 `docs/verif_blind2_report.md` 第 3 节。

**比对时请注意**：
- 两边“自由参数取零”所用的基不同，低阶场 $U_b$、$U_1$ 可能差一个规范变换。按规格，先对齐低阶场的规范，再判断 $\boldsymbol a_2$ 条件中的交叉项。盲算方也指出，它的结论是对它所交付的 $U_b$、$U_1$ 而言的。
- 盲算方把“$\ell=1$ 投影”理解为总角动量 $J=1$（反对称部分），对称部分（$J=0,2$）不在 $\ell=1$ 拟设内，单独保存在 `V4_bilinear_source_full.txt`（在存档中）。
- 盲算方假设 $M$、$q$、$q^2+M^2$、$q^2-3M^2$ 都不为零。

## 4. 比对结果（Codex 填写）

## 5. 结论（Codex 填写）
