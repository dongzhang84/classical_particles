# docs 目录说明

这里放项目的文档。论文在 `papers/` 下，一篇一个文件夹（主论文 `papers/charged_bh_motion/`，形式化边界短文 `papers/formalization_limits/`），计算程序在 `derivations/`，Lean 证明在 `lean/`。

## 先读哪几份

| 想知道什么 | 读哪份 |
|---|---|
| 论文的每条结论被什么检验过 | [`verif_blueprint.md`](verif_blueprint.md)（主表“节点与论文的对应”按论文式号排列） |
| 形式化做到了什么、做不到什么、为什么 | [`verif_formalization_limits.md`](verif_formalization_limits.md) |
| 验证工作的计划和各阶段进度 | [`verif_plan.md`](verif_plan.md) |
| 项目要解决的问题 | [`problem.md`](problem.md) |

## 研究问题与背景

- [`problem.md`](problem.md)：问题陈述与阅读计划。项目主线：从 Einstein–Maxwell 场方程推出带电黑洞的运动（P1–P3）。
- [`roadmap.md`](roadmap.md)：带电双星后牛顿计算的路线图。这条线已暂停，作为备选。
- [`literature-review.md`](literature-review.md)：第 0 步文献核查的过程记录，按检索轮次排列，后一轮可能推翻前一轮。

## 验证：总览

- [`verif_blueprint.md`](verif_blueprint.md)：结论依赖图。97 个节点，每个节点的陈述、依赖、状态（✅ Lean、🔵 独立重算、📝 文中论证、⚠️ 假设、📖 文献、🏁 出发点）和依据。由脚本生成，配套 [`verif_blueprint.pdf`](verif_blueprint.pdf)、[`verif_blueprint.png`](verif_blueprint.png)（依赖图）。
- [`verif_plan.md`](verif_plan.md)：形式化验证计划与进度表。
- [`verif_formalization_limits.md`](verif_formalization_limits.md)：内部报告。物理论文为什么不能整篇形式化，62 个非 Lean 节点按障碍性质分类。

## 验证：五次独立重算

每次一份规格（只写定义和约定，不含结果）和一份比对报告。

| 次 | 内容 | 计算方 | 规格 | 报告 |
|---|---|---|---|---|
| 1 | 系数矩阵与一阶计算（阶段 2） | 新启动的 AI 代理，认知盲算 | [`verif_blind_spec.md`](verif_blind_spec.md) | [`verif_blind_report.md`](verif_blind_report.md) |
| 2 | 偶极方程、真空二阶条件、潮汐解、质量通量（阶段 4 第一轮） | 同上 | [`verif_blind2_spec.md`](verif_blind2_spec.md) | [`verif_blind2_report.md`](verif_blind2_report.md) |
| 3 | 电真空中的交叉项（阶段 4 第二轮） | 同上 | [`verif_blind3_spec.md`](verif_blind3_spec.md) | [`verif_blind3_report.md`](verif_blind3_report.md) |
| 4 | 只经我们程序计算的节点：AB 检验、Gralla 订正、$\ell=0$ 质量 | 另一 AI 系统，程序隔离，非认知盲算 | [`verif_blind4_spec.md`](verif_blind4_spec.md) | [`verif_blind4_report.md`](verif_blind4_report.md) |
| 5 | 第 4 次未完成的 `B2`、`bgX`、`mpX` | 新启动的 AI 代理，认知盲算 | [`verif_blind5_spec.md`](verif_blind5_spec.md) | [`verif_blind5_report.md`](verif_blind5_report.md) |

第 4、5 次的计算方交付材料（源文件、日志、结果）打包为 [`verif_blind4_bundle.tar.gz`](verif_blind4_bundle.tar.gz)、[`verif_blind5_bundle.tar.gz`](verif_blind5_bundle.tar.gz)。

另有 [`verif_sr0_check.md`](verif_sr0_check.md)：远区奇异场 $r^0$ 项（`eq:Sr0`）的独立核对。

## 其他

- `archive/`：不再使用的旧笔记。

## 说明

- 2026-12-01 论文改过记号（电磁势扰动 $a\to\mathcal A$，远区数据 $e\to E^{\rm eff}$，荷质比写作 $|q|/M$）。较早的规格和报告是历史记录，保留原记号，文件开头有对照。
- 新文档放在本目录，单个文件，不另开子目录。新增文件时同步更新本说明。
