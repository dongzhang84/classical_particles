# 数值项目的推导与程序

计划书见 [`docs/numerics/proposal-numerics.md`](../../docs/numerics/proposal-numerics.md)。

| 文件 | 内容 |
|---|---|
| [`latex/calc_numerical.tex`](latex/calc_numerical.tex) → [`latex/calc_numerical.pdf`](latex/calc_numerical.pdf) | 工作文档：每一步的设定、推导、中间结果、程序和检验，写论文时从这里取材 |
| [`static/`](static/) | 步骤 1（静态平衡）的程序，说明见工作文档附录 A |

程序用项目根目录的 `.venv`（sympy、mpmath）。工作文档及其编译文件都在 `latex/` 下，用 xelatex 编译：`cd derivations/numerics/latex && latexmk calc_numerical`。

## 进度

| 步骤 | 内容 | 对照的答案 | 状态 |
|---|---|---|---|
| 1a | 静态平衡的参考答案：一阶闭式场的检验，ℓ = 0 整体量，按约定补电荷模，不变量形式的平衡修正 | 第一篇 B₁；角色互换的 AB 精确解 | 完成（2026-12-21）。C_own = −M²b²q(M²−Q²)/(Q(Mb−Q²)³)；C_tot 与 B₁ 恒等；AB 逐点相同（40 位）。工作文档第 2 节，式 (2.19) |
| 1b | 数值管线在静态下复现 1a：逐 ℓ 求解、模式求和、ℓ = 0 处理；q²、qm、m² 记账 | 1a 的结果 | 未开始 |
