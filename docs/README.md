# 文档索引

项目的文档按主题分成两个文件夹，一个主题一个。论文、程序、Lean 证明在别的目录，本页最后一节列出它们的位置。

```
docs/
├── README.md                  本索引
├── charged_bh_motion/         主题一：带电小黑洞的运动（第一篇，已完成）
│   ├── problem.md
│   ├── roadmap.md
│   ├── literature-review.md
│   ├── verification/          验证总览
│   │   └── blind/             五次独立重算
│   └── archive/
└── numerics/                  主题二：RN 中耦合自力的数值计算（第三篇，计划中）
    ├── proposal-numerics.md
    └── literature-check.md
```

## 主题一：带电小黑洞的运动（`charged_bh_motion/`）

对应论文 *The Motion of a Small Charged Black Hole in Electrovacuum*，dongxiv:2612.0001，源文件在 `papers/charged_bh_motion/`。

### 先读哪几份

| 想知道什么 | 读哪份 |
|---|---|
| 项目要解决的问题 | [`problem.md`](charged_bh_motion/problem.md) |
| 论文的每条结论被什么检验过 | [`verif_blueprint.md`](charged_bh_motion/verification/verif_blueprint.md)（主表“节点与论文的对应”按论文式号排列） |
| 形式化做到了什么、做不到什么、为什么 | [`verif_formalization_limits.md`](charged_bh_motion/verification/verif_formalization_limits.md) |
| 验证工作的计划和各阶段进度 | [`verif_plan.md`](charged_bh_motion/verification/verif_plan.md) |

### 研究问题与背景

- [`problem.md`](charged_bh_motion/problem.md)：问题陈述与阅读计划。主线是从 Einstein–Maxwell 场方程推出带电黑洞的运动（P1–P3）。
- [`roadmap.md`](charged_bh_motion/roadmap.md)：带电双星后牛顿计算的路线图。这条线已暂停，作为备选。
- [`literature-review.md`](charged_bh_motion/literature-review.md)：第 0 步文献核查的过程记录，按检索轮次排列，后一轮可能推翻前一轮。

### 验证总览（`verification/`）

- [`verif_blueprint.md`](charged_bh_motion/verification/verif_blueprint.md)：结论依赖图。97 个节点，每个节点有陈述、依赖、状态（✅ Lean、🔵 独立重算、📝 文中论证、⚠️ 假设、📖 文献、🏁 出发点）和依据。由脚本生成，依赖图见 [`verif_blueprint.pdf`](charged_bh_motion/verification/verif_blueprint.pdf)、[`verif_blueprint.png`](charged_bh_motion/verification/verif_blueprint.png)。
- [`verif_plan.md`](charged_bh_motion/verification/verif_plan.md)：形式化验证计划与进度表。
- [`verif_formalization_limits.md`](charged_bh_motion/verification/verif_formalization_limits.md)：内部报告。说明物理论文为什么不能整篇形式化，62 个非 Lean 节点按障碍性质分类。后来写成短文，见 `papers/formalization_limits/`。
- [`verif_sr0_check.md`](charged_bh_motion/verification/verif_sr0_check.md)：远区奇异场 $r^0$ 项（`eq:Sr0`）的独立核对。

### 五次独立重算（`verification/blind/`）

每次一份规格（只写定义和约定，不含结果）和一份比对报告。

| 次 | 内容 | 计算方 | 规格 | 报告 |
|---|---|---|---|---|
| 1 | 系数矩阵与一阶计算（阶段 2） | 新启动的 AI 代理，认知盲算 | [`verif_blind_spec.md`](charged_bh_motion/verification/blind/verif_blind_spec.md) | [`verif_blind_report.md`](charged_bh_motion/verification/blind/verif_blind_report.md) |
| 2 | 偶极方程、真空二阶条件、潮汐解、质量通量（阶段 4 第一轮） | 同上 | [`verif_blind2_spec.md`](charged_bh_motion/verification/blind/verif_blind2_spec.md) | [`verif_blind2_report.md`](charged_bh_motion/verification/blind/verif_blind2_report.md) |
| 3 | 电真空中的交叉项（阶段 4 第二轮） | 同上 | [`verif_blind3_spec.md`](charged_bh_motion/verification/blind/verif_blind3_spec.md) | [`verif_blind3_report.md`](charged_bh_motion/verification/blind/verif_blind3_report.md) |
| 4 | 只经我们程序计算的节点：AB 检验、Gralla 订正、$\ell=0$ 质量 | 另一 AI 系统，程序隔离，非认知盲算 | [`verif_blind4_spec.md`](charged_bh_motion/verification/blind/verif_blind4_spec.md) | [`verif_blind4_report.md`](charged_bh_motion/verification/blind/verif_blind4_report.md) |
| 5 | 第 4 次未完成的 `B2`、`bgX`、`mpX` | 新启动的 AI 代理，认知盲算 | [`verif_blind5_spec.md`](charged_bh_motion/verification/blind/verif_blind5_spec.md) | [`verif_blind5_report.md`](charged_bh_motion/verification/blind/verif_blind5_report.md) |

第 4、5 次计算方交付的材料（源文件、日志、结果）打包为 [`verif_blind4_bundle.tar.gz`](charged_bh_motion/verification/blind/verif_blind4_bundle.tar.gz) 和 [`verif_blind5_bundle.tar.gz`](charged_bh_motion/verification/blind/verif_blind5_bundle.tar.gz)。

### 归档（`archive/`）

- [`todo-2026-09-notes-line.md`](charged_bh_motion/archive/todo-2026-09-notes-line.md)：2026-09 笔记线（`notes/notes.pdf`）的待办清单，2026-11-24 归档。

## 主题二：耦合自力的数值计算（`numerics/`）

系列第三篇，在 Reissner–Nordström 黑洞背景中数值求解带电小天体的完全耦合自力，在规范不变量上量化只算电磁自力这一现有近似的误差。“耦合部分”没有唯一的规范不变分法，可观测的只有总量。

- [`proposal-numerics.md`](numerics/proposal-numerics.md)：计划书（2026-12-21 修订）。包括问题、已有工作、为什么一直没人做、方法（静态平衡校准流程、圆轨道两个阶段）、三层检验体系、风险和交付顺序。
- [`literature-check.md`](numerics/literature-check.md)：步骤 0 的文献复查记录（2026-12-21）。空白仍然存在。Lu 等 2026（2612.28055）已算出电磁近似的圆轨道数值，并把耦合列为下一步。

## docs 以外的文档

| 内容 | 位置 |
|---|---|
| 项目总览与进度 | 根目录 `README.md` |
| 每一步的修改记录 | 根目录 `CHANGELOG.md` |
| 给 AI 代理的操作说明（推送、构建） | 根目录 `AGENTS.md` |
| 2006 年本科论文的二十年回顾 | 根目录 `REVIEW_2026.md` |
| 主论文（中英两版、图、作图程序） | `papers/charged_bh_motion/` |
| 形式化边界短文 | `papers/formalization_limits/` |
| 推导与计算程序 | `derivations/p1/`（说明见其 `README.md`） |
| 数值项目的推导与程序 | `derivations/numerics/`（说明见其 `README.md`） |
| Lean 证明 | `lean/`（说明见其 `README.md`） |
| 视频 | `videos/`（说明见其 `README.md`） |

## 约定

- 一个主题一个文件夹。新主题在 `docs/` 下新开一个文件夹，并在本页加一节。
- 新增、移动文件时同步更新本索引。
- 2026-12-01 论文改过记号（电磁势扰动 $a\to\mathcal A$，远区数据 $e\to E^{\rm eff}$，荷质比写作 $|q|/M$）。较早的规格和报告是历史记录，保留原记号，文件开头有对照。
