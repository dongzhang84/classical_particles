# 盲重算比对报告（阶段 2）

计划见 `docs/verif_plan.md` 阶段 2，规格见 `docs/verif_blind_spec.md`。本报告的第 1、2 节由 CC 填写，第 3–5 节由 Codex 填写。CC 不参与比对。

## 1. 运行记录（CC）

- 盲算方：CC 用 Agent 工具启动的全新 general-purpose 子代理，不继承本对话。2026-11-29 运行，约 13 分钟，31 次工具调用。
- 工作目录：仓库之外的作业临时目录 `…/jobs/7d3554db/tmp/blind/`，开始时只有交付版规格 `spec.md`（去掉了论文出处注记）。
- 工具：Maxima 5.50.0 加 ctensor。Python 只用于整理 JSON 和一次对 `.mac` 文件的文本替换，没有用于代数运算。
- 盲算方报告：B0–B5 全部完成；B4 的 7 个生成元全部通过。B4 第一次运行不通过，原因是它的 B4 脚本对已带 $\varepsilon$ 的输入重复做了 $M\to\varepsilon M$ 替换，改正脚本后通过，B1 矩阵没有改动。它在 `notes` 中记录了 8 处自行判断，见 `blind_results.json`。

## 2. 访问审计（CC）

逐条检查了盲算方的全部 31 次工具调用（从子代理的运行记录中提取）：

- 工具类型：31 次全部是 Bash，没有 Read、Grep、WebFetch、WebSearch。
- 每条命令都以 `cd …/tmp/blind && …` 开头，命令中出现的绝对路径只有该目录和 `/opt/homebrew`（Maxima）。没有任何指向 `~/Projects/` 或其他目录的路径。
- 没有网络访问。
- 一处说明：子代理启动时，Claude Code 会自动载入项目的说明文件和记忆索引（`AGENTS.md`、`MEMORY.md`）。这两个文件只有推送方法和工作偏好，不含任何计算结果。

结论：访问审计干净。

## 3. 比对材料

| 文件 | 内容 |
|---|---|
| `derivations/p1/code/blind_results.json` | 盲算方的结果（原样复制） |
| `derivations/p1/code/blind_maxima_run.tar.gz` | 盲算方的全部 Maxima 源文件、日志、中间数据和规格 |
| `derivations/p1/code/blind_ours.json` | 我们一方的结果，同格式 |
| `derivations/p1/code/blind_ours_export.py` | 生成 `blind_ours.json` 的脚本（读 `level2_matrix.txt`，运行 `level4_l1.py`、`level4_Q.py`） |

说明：
- 我们一方的 B3 用的是 $w_1=-\tfrac23(B)+\tfrac23(D)+(E)$。盲算方选了另一个同样满足归一化的 $w_1$（与我们的差一个对数据列为零的左零向量），并给出了左零空间的一组基。按规格，B3 以 $Q$ 的 9 个分量为主比对对象，$w_1Q$ 作辅助。
- B2 中，我们一方的自由参数记为 `hE_i`、`hF_i` 等，盲算方记为 $H^E$、$H^F$，比对时请按含义对应。
- B0、B4、B5 只有盲算方的结果。B0 与论文 `eq:RN`、`eq:bgOM` 对照，B5 与论文 `eq:dip-ode` 对照。

## 4. 比对结果（Codex 填写）

## 5. 结论（Codex 填写）
