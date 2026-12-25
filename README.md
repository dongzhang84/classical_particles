# classical_particles

[![Lean](https://github.com/dongzhang84/classical_particles/actions/workflows/lean.yml/badge.svg)](https://github.com/dongzhang84/classical_particles/actions/workflows/lean.yml)

三篇关于经典电荷运动的旧稿（2006、2010、2011），二十年后对它们的回顾，以及由此展开的研究。

## 当前主线（2026-11 起）

**带电小黑洞在电磁自力、引力自力及其耦合同时存在时的运动**：用 Gralla–Wald 型单参数解族与匹配渐近展开，从 Einstein–Maxwell 场方程推出一阶运动方程（据我们所知首次），推进到二阶，并用 Alekseev–Belinski 精确解做与切分约定无关的检验。

**论文已完成（2026-11-29）**，中英两版。英文版已发布于 dongxiv：[dongxiv:2612.0001](https://dongxiv.org/abs/2612.0001)（2026-12-08）。

| 文件 | 说明 |
|---|---|
| [`papers/charged_bh_motion/paper_cn.pdf`](papers/charged_bh_motion/paper_cn.pdf) | 中文版（xelatex，源文件 `papers/charged_bh_motion/paper_cn.tex`）：摘要、目录、正文七节、附录 A–E、五张图、九个表 |
| [`papers/charged_bh_motion/paper_en.pdf`](papers/charged_bh_motion/paper_en.pdf) | 英文版（pdflatex，源文件 `papers/charged_bh_motion/paper_en.tex`）：摘要、目录、正文七节、附录 A–E，五张图、九个表（附录 D 为结论的核验，附录 E 为计算的实现） |
| [`papers/charged_bh_motion/refs.bib`](papers/charged_bh_motion/refs.bib) | 两版共用的文献库，66 篇被引用，62 条带 Crossref 核对过的 DOI |
| [`derivations/p1/latex/calc.pdf`](derivations/p1/latex/calc.pdf) | 验证计算工作文档：记录每一步的中间式子和检验 |
| [`derivations/p1/code/`](derivations/p1/code/) | 全部符号与数值计算程序（附录 D 的表列出每个结果对应的脚本） |
| [`docs/charged_bh_motion/problem.md`](docs/charged_bh_motion/problem.md) | 问题陈述与新颖性核查 |
| [`docs/README.md`](docs/README.md) | 全部文档的索引：按主题分两个文件夹，`charged_bh_motion/`（第一篇的问题、背景、验证材料）和 `numerics/`（第二篇耦合自力数值的计划书） |
| [`CHANGELOG.md`](CHANGELOG.md) | 每一步做了什么、得到什么、还欠什么 |

验证已完成（2026-12-02）：97 个结论节点中 35 个在 Lean 中证明（94 条定理，GitHub Actions 自动检查），24 个经独立复算或核对（其中 22 个在五轮重算中，另两个单独核对），其余为假设、文献和文中论证，没有只经我们自己程序计算的节点。计划与进度见 [`docs/charged_bh_motion/verification/verif_plan.md`](docs/charged_bh_motion/verification/verif_plan.md)，结论依赖图见 [`docs/charged_bh_motion/verification/verif_blueprint.md`](docs/charged_bh_motion/verification/verif_blueprint.md)，盲重算的规格与比对报告见 [`docs/charged_bh_motion/verification/blind/verif_blind_spec.md`](docs/charged_bh_motion/verification/blind/verif_blind_spec.md)、[`docs/charged_bh_motion/verification/blind/verif_blind_report.md`](docs/charged_bh_motion/verification/blind/verif_blind_report.md)。形式化做到了什么、做不到什么，见内部报告 [`docs/charged_bh_motion/verification/verif_formalization_limits.md`](docs/charged_bh_motion/verification/verif_formalization_limits.md)。

**形式化边界短文已完成（2026-12-19）**：*Can a Theoretical Physics Paper Be Formally Verified? The Case of a Small Charged Black Hole*（中文《理论物理论文能被形式化验证吗？以带电小黑洞为例》），以上面这篇论文为案例，讨论一篇理论物理论文能在多大程度上被形式化验证。英文 38 页，中文 37 页。英文版已发布于 dongxiv：[dongxiv:2612.0003](https://dongxiv.org/abs/2612.0003)。

| 文件 | 说明 |
|---|---|
| [`papers/formalization_limits/lean_formalization_limits_en.pdf`](papers/formalization_limits/lean_formalization_limits_en.pdf) | 英文版（公开版） |
| [`papers/formalization_limits/lean_formalization_limits_cn.pdf`](papers/formalization_limits/lean_formalization_limits_cn.pdf) | 中文版 |
| [`papers/formalization_limits/revise_report_1.md`](papers/formalization_limits/revise_report_1.md)、[`revise_report_2.md`](papers/formalization_limits/revise_report_2.md) | 两轮修订报告，全部处理完毕 |

审阅：中文版第 1–7 节和附录经 Codex 逐节复核、订正；英文版由 Codex 翻译，逐节与中文对照过公式、表格、标号和引用。

尚未做的：本仓库已公开，但附录 D、E 末句仍写代码“可向作者索取”，需改为公开地址后在 dongxiv 发 v2。

**数值计算（系列第三篇，2026-12-21 开始）**：在 RN 黑洞背景中数值求解带电小天体的完全耦合一阶自力，在规范不变量上量化只算电磁自力这一现有近似的误差。计划书 [`docs/numerics/proposal-numerics.md`](docs/numerics/proposal-numerics.md)，文献复查 [`docs/numerics/literature-check.md`](docs/numerics/literature-check.md)，工作文档 [`derivations/numerics/latex/calc_numerical.pdf`](derivations/numerics/latex/calc_numerical.pdf)。

进度（2026-12-24）：静态平衡的校准完成（两种规范的模式求和与解析结果一致到 $10^{-11}$）。圆轨道（第四章）完成：方程 B 复现 Lu 等 2026（能流和径向自力），方程 C 的能流复现 Burton–Osburn 2020，保守部分（不变量 z、径向自力、固定频率红移）为新结果，Schwarzschild 中与 Detweiler、Blanchet 等和 Thompson–Wardell–Whiting 一致。旋进（第五章）完成：方程 C 复现 Burton–Osburn 的相位差（1–5%）。ISCO 频率移动（第六章）完成：频域程序推广到偏心率一阶，Schwarzschild 中复现 0.2512。主要结论：只算电磁自力的近似在定性上就是错的，它忽略了大黑洞的反冲而算错电偶极辐射，同号电荷时红移修正符号相反，旋进的误差方向随荷质比反转（异号时慢 2.4–11 倍，同号近平衡时快 3–17 倍），ISCO 频率移动在大多数参数下被低估 2.4–14.5 倍、接近平衡时被高估。

## 早期内容

## 内容

### 原始文稿

| 文件 | 说明 |
|---|---|
| [`original_papers/2006paper.pdf`](original_papers/2006paper.pdf) | 《论电荷和质点的运动》，南京大学天文学系本科毕业论文，2006 年 6 月，79 页 |
| [`original_papers/2010paper.pdf`](original_papers/2010paper.pdf) | *How Much Energy Electrons Can Emit? Radiation Theory Based on the Lorentz-Dirac Equation and other Modified Equations*，Ohio State，18 页，**未完成** |
| [`original_papers/2011paper.pdf`](original_papers/2011paper.pdf) | *Radiation Reaction in Ultra-High Magnetic Fields and Highest Energy Cosmic Rays with Their Neutrinos*，4 页，**未完成** |

2010 那篇用两个算例判别 LD 及其修正方程：一维谐振束缚电子的**辐射谱轮廓**因方程而异；强磁场中超相对论电子的同步辐射在 `Bγ > 10¹⁶ G` 时功率显著偏离经典的 `P ∝ v²γ²`。

2011 那篇处理超高磁场中的辐射反作用与超高能宇宙线。值得注意的是它**已经改用降阶后的 Landau–Lifshitz 形式**（把 `ȧ` 换成 `Ḟ_ext/m`），而不再是 2006 年那条修改 LD 的路线；结论是 `bω₀ > 1` 时辐射功率与 `γ` 无关，趋于常数，与同步辐射的 `γ²` 和曲率辐射的 `γ⁴` 都不同。

### 回顾与重写

| 文件 | 说明 |
|---|---|
| [`REVIEW_2026.md`](REVIEW_2026.md) | 2026 年的回顾：原文梳理 + 领域二十年进展 + 可能的后续方向 |
| [`notes/notes.pdf`](notes/notes.pdf) | 正在重写的笔记，AASTeX preprint 格式。把 2006 年那篇的经典电子部分按一条线索重排，并与它当年所依据的文献对照 |

## 原文讲了什么

经典点电荷的运动由 Lorentz–Dirac (LD) 方程描述，有质量粒子由 MiSaTa(QuWa) 方程描述。两者都有问题：LD 的解存在自加速（runaway）与预加速，且未计入电磁场能动量张量引起的时空弯曲。

论文试图**修改方程**来消除这些病态，走了四步：

1. **分离奇异项法** —— 证明「能动量守恒」与「用 ½(A_ret − A_adv) 算 Lorentz 力」的等价定理，然后把奇异项放宽成双参数族 `A = λA_ret + κA_adv`。得到的 `κ > 0` 分支表现为「自减速」，论文称之为 **"Aristotle 运动"**。
2. **Eliezer 方程系列** —— 把 Dirac 待定四矢量 `B^μ` 推广成含任意阶导数的级数，得到一族更高阶的运动方程，数值扫描参数空间。
3. **广义相对论修正** —— 提出「有效度规」假设，用正则部分的势构造能动量张量，迭代求解 Einstein 方程。
4. **实验判别方案** —— 设计用定角辐射功率 `dP/dΩ` 的时间演化来拟合模型参数。

## 二十年后

`REVIEW_2026.md` 的三个主要结论：

- **领域走了相反的路**。主流答案不是修改 LD 方程，而是**降阶**（Landau–Lifshitz / Ford–O'Connell）：LD 只是有效方程，其物理解全部落在慢流形上。论文第 3 节提高导数阶数的做法，在原理上会加剧问题而非解决它。

- **实验从「不可能」变成「已完成」**。论文判定判别实验不可行，依据的特征时标算错了 10 个量级（漏了 1/4πε₀；真值 ~10⁻²³ s 而非 10⁻³³ s）。2018 年起的激光—电子束对撞实验正是在做这件事，2026 年已有 5σ 结果。

- **强磁场方向的直觉数值上是对的，但被 QED 抢先了 137 倍**。经典辐射反作用变成非微扰的临界场 `B_cl = m²c⁴/e³ = B_Schwinger/α = 6×10¹⁵ G`，恰好落在磁星量级；但 Schwinger 场比它低 1/α，Landau 量子化与强场 QED 早已接管。而论文里那个 **"Aristotle 运动"**，正是今天脉冲星磁层建模中的 **Aristotelian electrodynamics**。

## 后续方向

`REVIEW_2026.md` 第三部分列了 7 个方向，按可独立完成度排序。最推荐的两个：

- **(B, γ) 参数相图** —— 把 τ₀ω_B = 1、B = B_S、χ = 1、γ_RRL 等所有边界画在一张图上，标出脉冲星、磁星、FRB 源与实验室激光，一次性定位「当年那个问题在参数空间的哪一块」。
- **Aristotelian electrodynamics 的量子推广** —— χ ≫ 1 时那个「场 → 速度」的代数关系该是什么形式。这是唯一一条能把当年的 κ 族直接推到当代前沿的路。

## 说明

`REVIEW_2026.md` 中标注的两处原文问题：单位错（已复算确认）与附录 A.3 的 T[F_S] 积分（与 Detweiler–Whiting / Harte–Pound 定理冲突，**待独立核对**）。文中所有数值均可用附录中的脚本复现。
