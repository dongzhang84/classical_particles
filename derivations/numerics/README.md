# 数值项目的推导与程序

计划书见 [`docs/numerics/proposal-numerics.md`](../../docs/numerics/proposal-numerics.md)。

| 文件 | 内容 |
|---|---|
| [`latex/calc_numerical.tex`](latex/calc_numerical.tex) → [`latex/calc_numerical.pdf`](latex/calc_numerical.pdf) | 工作文档：每一步的设定、推导、中间结果、程序和检验，写论文时从这里取材 |
| [`static/`](static/) | 步骤 1a 的程序，说明见工作文档附录 A |
| [`pipeline/`](pipeline/) | 数值管线（步骤 1b 起，阶段二沿用）的程序 |

程序用项目根目录的 `.venv`（sympy、mpmath）。工作文档及其编译文件都在 `latex/` 下，用 xelatex 编译：`cd derivations/numerics/latex && latexmk calc_numerical`。

## 进度

工作文档按内容分章，与第一篇 `calc.tex` 相同：第 1 章引言，第 2 章共用的方法，第 3 章起每章一个情形。计划书的步骤与章节的对应见下表。

| 计划书步骤 | 内容 | 工作文档 | 状态 |
|---|---|---|---|
| 1a | 静态平衡的精确答案 | 第 3 章 3.1–3.6 | 完成（2026-12-21）。C_own 式 (3.19)；C_tot 与第一篇 B₁ 恒等；AB 逐点相同（40 位） |
| 1b 第一步 | 逐 ℓ 场方程与主函数形式 | 第 2 章 | 完成（2026-12-21）。场方程与 Burton–Osburn 逐项相同；其 h_rr 重建式符号印反，改正为式 (2.2)；点源源模式式 (2.3) |
| 1b 其余 | 逐 ℓ 求解、ℓ = 0、1、模式求和，重现式 (3.19) | 第 3 章 3.7 | ℓ ≥ 2 逐模式求解完成，与闭式场一致到 10⁻¹³–10⁻²⁴（图 1、2，表 1）。模式求和正则化在两种规范中都重现 (3.19)，相对差约 3×10⁻⁷（2026-12-22）：甲，闭式场规范；乙，逐模式变换到 Lorenz 规范。ℓ = 0、1 暂取闭式场分量，独立求解待做 |
| 2a、2b | 圆轨道 | 第 4 章 | 未开始 |
