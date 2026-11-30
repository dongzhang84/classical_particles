# 盲重算比对报告：阶段 4 第一轮（V1–V3）

计划见 `docs/verif_plan.md` 阶段 4，规格见 `docs/verif_blind2_spec.md`。第 1–3 节由 CC 填写，第 4、5 节由 Codex 填写。CC 不参与比对。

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

## 5. 结论（Codex 填写）
