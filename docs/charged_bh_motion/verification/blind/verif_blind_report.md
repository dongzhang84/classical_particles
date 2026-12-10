# 盲重算比对报告（阶段 2）

计划见 `docs/charged_bh_motion/verification/verif_plan.md` 阶段 2，规格见 `docs/charged_bh_motion/verification/blind/verif_blind_spec.md`。本报告的第 1、2 节由 CC 填写，第 3–5 节由 Codex 填写。CC 不参与比对。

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

## 4. 比对结果（Codex）

比对使用提交 `f56abe0` 中的两份 JSON，未改动原始结果。对表达式统一变量名后，用精确有理符号运算化简两边之差；差为零才记作一致。矩阵列名的唯一映射是盲算方的 `Kdot` 对应我们一方的 `dotK`。B3 的电场分量 `E1,E2,E3` 对应 `E_x,E_y,E_z`，磁场分量 `Bx,By,Bz` 对应 `B_x,B_y,B_z`。这些是名称映射，没有符号、系数或幂次变换。

逐元比较可用 `derivations/p1/code/blind_compare.py` 复现：从仓库根目录运行 `.venv/bin/python derivations/p1/code/blind_compare.py`。脚本只读取两份已提交的 JSON；B0 和 B5 的正文对照及 B2 自由度的判断在下文列出。

### B0：RN 背景

盲算方给出的各向同性展开与正文 `eq:RN` 逐项一致：

| 分量 | 盲算结果及正文结果（至 $1/\bar r^2$） | 比对 |
|---|---|---|
| $g_{00}$ | $-1+2M/\bar r-(2M^2+q^2)/\bar r^2$ | 一致 |
| $g_{ij}/\delta_{ij}$ | $1+2M/\bar r+(3M^2-q^2)/(2\bar r^2)$ | 一致 |
| $A_0$ | $-q/\bar r+Mq/\bar r^2$ | 一致 |

盲算方还验证了各向同性空间度规的精确关系。它给出的线性阶背景 $g_{00}=-1+2M/\bar r$、$g_{ij}=(1+2M/\bar r)\delta_{ij}$、$A_0=-q/\bar r$ 与正文 `eq:bgOM` 一致。

### B1：系数矩阵

两份 JSON 各有 135 个矩阵元；按上述列名映射后，键集合完全相同。对每个元素作精确符号相减，135 个差均为零。逐行结果如下；每行 15 个列元均已比较，包括零元。

| 输出行 | 比较数 | 不一致数 |
|---|---:|---:|
| $R^A$ | 15 | 0 |
| $R^B$ | 15 | 0 |
| $R^C$ | 15 | 0 |
| $R^D$ | 15 | 0 |
| $R^E$ | 15 | 0 |
| $R^F$ | 15 | 0 |
| $R^X$ | 15 | 0 |
| $R^Y$ | 15 | 0 |
| $R^Z$ | 15 | 0 |
| **合计** | **135** | **0** |

### B2：近区一阶解

将我们一方的三个分量逐一与盲算方报告的矢量公式比较，下列六项的差均为零：$\boldsymbol a=(q/M)\boldsymbol E$，$H^A=5q\boldsymbol E$，$H^D+H^F=q\boldsymbol E$，$H'=-(M+q^2/(2M))\boldsymbol E$，磁型 $W=2q$、$U=M$。两边也同意 $H^E$ 和 $H^D-H^F$ 不由该阶方程确定；我们一方以 `hE_i`、`hF_i` 为自由变量，盲算方以 $H^E$、$H^F$ 为自由变量，取 $H^D=q\boldsymbol E-H^F$ 后对应。

### B3：二次源项

逐行比较 $x$ 分量，$Q^A,Q^D,Q^E,Q^F,Q^X$ 的表达式精确相等。盲算方的 $Q^B,Q^C,Q^Y,Q^Z$ 为零；重新运行我们一方的 `level4_Q.py EBG`，在对应的时间奇阶 $\bar t/\bar r^3$ 没有这些输出，确认同为零。因此九行全部一致。盲算方保留了 B2 的自由系数并发现它们从九行 $Q$ 中消失；这与我们一方的直接计算一致。我们程序另外输出的磁宇称 $Q^{\mathrm{mag}}_{0i}$ 不属于规格规定的九行，本次没有拿它作验收项。

我们一方使用 $w_1^{\rm ours}=-\tfrac23(B)+\tfrac23(D)+(E)$；盲算方使用 $w_1^{\rm blind}=(A)-\tfrac13(D)+(E)-(F)$。由正文定义 $w_2=-(A)-\tfrac23(B)+(D)+(F)$，可见 $w_1^{\rm blind}=w_1^{\rm ours}-w_2$。用九行 $Q$ 的结果直接计算得 $w_2Q=0$，所以两种选择均给出 $w_1Q=-2q\,c_{00}E_x$，以及 $w_1s=2q\,c_{00}E_x$。这里没有把不同的左零向量误当作矩阵或源项差异。

### B4、B5：自检及附加对照

盲算方 JSON 中七个生成元的九行残差均报告为零。我另取其中给出的完整 15 列输入，分别代入盲算矩阵和我们一方的矩阵，精确化简后七组的九行三分量也全部为零。第 2、3 个生成元在所读的块中给出全零输入，属于平凡检验；其余生成元提供非平凡检验。纯规范检验只作必要的自检，没有用于裁决两份计算的对错。

盲算方从完整 RN 背景得到
$$r^2D H_0''+2r(rD'-D)H_0'-2(rD'-D)H_0=0,\qquad D=r^2-2Mr+q^2.$$
由于 $rD'-D=r^2-q^2$，这与正文 `eq:dip-ode` 逐项相同。盲算方指出它所用的方程组合整体带 $q^2$ 因子，故在 $q=0$ 时该组合退化；本次对照确认的是一般 $q\ne0$ 的方程，正文另行讨论 $q=0$ 极限。

## 5. 结论（Codex）

按照阶段 2.8 的标准，本轮盲重算**验收通过**：B0 与正文一致，B1 的 135 个元素全部一致，B2 的固定系数和自由度一致，B3 的九行及 $w_1Q$ 一致；双方纯规范检验通过。访问独立性依据第 2 节由 CC 完成的访问审计。B5 作为附加对照也与正文一致。没有发现需要裁决的差异，没有修改论文或原计算代码。

依赖图可按计划把 `RN`、`mat_Dg`、`mat_De`、`mat_U`、`mat_Mx`、`near1`、`w1s` 从 🟡 升为 🔵，依据写明“Maxima ctensor 独立实现；见 `docs/charged_bh_motion/verification/blind/verif_blind_report.md`”。这表示计算得到独立重算的支持；它不把分析前提或整篇论文升级为 Lean 已证。
