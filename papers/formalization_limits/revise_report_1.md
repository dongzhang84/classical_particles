# 形式化边界短文 修订报告 1

日期：2026-12-15（US Pacific）。版本：`eaced0b`。
对象：`lean_formalization_limits_en.tex`（644 行）、`lean_formalization_limits_cn.tex`（625 行），以及 `lean_limits.bib`。

## 做了什么

三路通读，只读不改：
- **第一路**：英文摘要和第 1–3 节。
- **第二路**：英文第 4–6 节、数据与代码、附录。
- **第三路**：中文版逐句对照英文，查内容不一致和行文。

审稿方的核对对象：
- `docs/charged_bh_motion/verification/` 中的依赖图、分类记录和五次重算报告；
- `lean/ChargedBH/` 源码；
- 案例论文 `papers/charged_bh_motion/paper_en.tex`；
- Mathlib 和 Physlib 的公开仓库。

标"**已核**"的条目，Claude 又对照原句或源文件亲自核过一遍。其余条目出自审稿方，修改时逐条复核。

**核对无误的部分：**
- 各项计数一致：97 个节点、183 条边、5/5/9/19/24/35 的分法、62 个非 Lean 节点的分类、九个错误（重算发现四个，Lean 发现一个）、94 条定理的六组划分（7+6+24+18+29+10），以及上游计数 42/38/43/50。
- 附录引用的 `L6`、`S12'` 与源码一致。
- 所有 `\cite` 键都在 bib 中，没有未定义的交叉引用。
- 正文没有分号，没有"据我们所知"一类的限定语。
- 没有残留"附录 A/B""尚未公开""机械/机器"。

已知、不在本报告范围内（作者另行决定）：
- 英文摘要中 "The dividing line does not run between mathematics and physics" 一句；
- 引言倒数第二段第一条结论中的同一说法。

---

## 一、事实错误（建议都改）

### 1. `polyrith` 已不可用（已核）

**位置**：英文第 288 行（3.3 节）、第 611 行（附录"怎样写一个证明"）。中文对应处。

**问题**：
- 文中写"Mathlib's tactic `polyrith` works in the same way"。
- Mathlib 源码 `Mathlib/Tactic/Polyrith.lean` 写明：它依赖的外部 Sage 服务器已关闭，此策略不再受支持。

**改法**：改成过去时"worked in the same way, until the external service it relied on was shut down"，或删去这个比较。

### 2. 同一篇文献在 bib 中出现两次（已核）

**位置**：`lean_limits.bib` 中的 `deMoura2021`（第 10 行）和 `deMouraUllrich2021`（第 471 行）。

**问题**：
- 两条都是 de Moura & Ullrich，CADE-28，2021。
- 引言用的是前一个，附录用的是后一个，参考文献表因此列了两遍。

**改法**：删去 `deMouraUllrich2021`，附录改引 `deMoura2021`。

### 3. 4.5 节前后矛盾（已核）

**位置**：英文第 455 行、第 459 行。

**问题**：
- 第 455 行说，对下游代数的证明"would not have found any of them"。
- 第 459 行又说，漏掉的曲率项如果按原方程写成 Lean 陈述，"the proof would have failed"。

**改法**：第 455 行改为 "would not have found most of them"。中文对应改为"发现不了其中大多数"。

### 4. 5.2 开头的例子与 3.1 的切分规则冲突（已核）

**位置**：英文第 479 行，中文对应处。

**问题**：
- 第 479 行原文："The induced-dipole node, for instance, has an algebraic part and an analytic part … and we count it under its principal obstacle."
- 第 184 行（3.1 节）明说，诱导偶极结论已经拆成两个节点：代数部分 `dipsol` 在 Lean 中，分析部分 `dip0` 是论证。所以没有哪个非 Lean 节点同时含两部分。

**改法**：换成确实混合的节点，例如 `dmag`（计算加完备性）或 `Sr0`（计算加 Hadamard 表示）。

### 5. 5.2 第二层的例子放错了类（已核）

**位置**：英文第 513 行，中文对应处。

**问题**：
- 文中把"the Hadamard parametrix"列为 8 个已知分析或几何节点的例子。
- 它对应的是文献节点 `L_ZPhad`，按 `verif_formalization_limits.md` 计入文献类。
- 那 8 个节点是 `scaling`、`conseq`、`ordmatch`、`ordH`、`far1`、`dip0`、`Pg`、`ddecay`。

**改法**：删去这个例子，或换成上面 8 个中的一个，例如"解的完备性"。

### 6. "9 个文献输入分布在三层中"不对（已核原句）

**位置**：英文第 515 行，图 9（`fig:layers`）图注。中文对应两处。

**问题**：
- 按记录，`L_KN`、`L_micro`、`L_ZPhad` 属第二层，`L_ZPloc` 属第一层。
- 其余是精确解或简单计算，没有一个属于第三层。

**改法**：改为"分布在前两层中"。

### 7. "只有一种切分给出正确的运动"与 4.4 节矛盾（已核）

**位置**：英文第 546 行（5.3"物理建库更难"第二段），中文对应处。

**问题**：
- 原文："Only one of them gives the correct motion. The naive split fails … and the ψ split passes it."
- 4.4 节和结论都说：ψ 切分在偏离极端时留有剩余量，精确解并没有选出唯一正确的二阶奇异场。

**改法**："The naive split fails the test …, and the split adapted to the extremal limit passes it, but no split has yet been shown to be the right one in general." 中文同改。

### 8. 图 11 图注与正文说"一阶结果"，图中却是最低阶（已核）

**位置**：英文第 548 行（"for the first-order result of our paper"）、第 553 行图注（"of this paper"），中文第 529、534 行。

**问题**：
- 图中定理 $M\ddot z^a=qF^a{}_b\dot z^b$ 是最低阶（检验体）的洛伦兹力，不含自力。
- 附录中的 L6 也明确称其为零阶。

**改法**：
- 正文和图注改为"the leading-order (test-body) result of the case paper"。
- 英文图注的 "this paper" 一并改掉（另见中文第 1 条）。

### 9. 3.2 节关于"盲"的那段逻辑不对（已核原句）

**位置**：英文第 261 行，中文对应处。

**问题**：
- 原文说，盲的意义在于两个实现会共享规格中的错误，又说"The first happened in this project"。
- 实际上：
  - 盲算防不了规格错误，它只防"见过答案的计算者被拉向答案"。
  - 本项目中的规格错误（第 4 次重算的固定半径）没有被共享。它表现为不一致，再被追查出来。
  - 而且第 4 次重算本身不是认知盲算。

**改法**：把两种风险分开写。共享规格错误靠追查不一致来发现，本项目中就是这样发现的。盲算只针对第二种风险。

### 10. "检查了每一次工具调用"只适用于部分重算

**位置**：英文第 257 行、第 271–275 行，中文对应处。

**问题**：
- 文中说计算方读不到论文、代码和网络，事后检查了每一次工具调用加以确认。
- 按记录，工具调用审计只在第 1–3 次重算的报告中有，`verif_blind5_report.md` 没有审计一节。
- 而且计算方是"没有读"，由事后审计确认，不是技术上"读不到"。

**改法**：写成"did not read …, as an audit of every tool call confirmed for runs 1–3"。或者给第 5 次补做审计。

### 11. 4.3 节定理计数重复

**位置**：英文第 403 行，中文对应处。

**问题**：
- 原文说"twelve theorems show …"，又说"A separate theorem derives the cubic coefficient of $g_{00}$"。
- 按 `lean/ChargedBH/Statement.lean`，那十二条是：`eom2x`、`eom2x_c0`、`eom2x_c1`、`nzz_nabla`、`eom2x_inverse`、`eom2x_sqrt`、四条 `jet2_*`，以及推出三次系数的 `fermi_riem_E` 和 `g00_cubic`。
- 所以三次系数的定理已经在十二条之内，被重复计数了。

**改法**："Ten theorems show … and two further theorems derive the cubic coefficient of $g_{00}$"。改前对照 `Statement.lean` 复核一次。

### 12. 附录中两处 Physlib 和编译的事实已过时

**位置**：英文第 631 行、第 639 行，中文对应处。

**问题**：
- PhyslibAlpha 在 2026-12-10 加入了平直时空上的线性化引力，含规范变换和 Lorenz 规范，所以"expansions in a small parameter are not yet there"不完全对。弯曲时空 Maxwell 和 Einstein–Maxwell 确实还没有。
- "compiles all 94 theorems in under a minute"：`lean/README.md` 记载 `ABHorizon.lean` 一个文件就要约 2 分钟。

**改法**：
- Physlib 一句补上"关于 Minkowski 时空的线性化引力"，并写明"在本文写作时"。
- 编译时间实测一次后照实写。

---

## 二、中文版的问题

### 1. "本文"指错了对象（内容错误）

**位置**：中文第 525、527、529、534 行（5.3"物理建库更难"两段、"建模层"段、图 11 图注）。

**问题**：
- "本文所用的几何化 Gauss 单位""本文的二阶结果""这一族解的存在是本文的一条假设""本文的四个系数矩阵""以本文的一阶结果为例"等，指的都是案例论文。
- 英文写的是 "our paper"。中文全文其他地方"本文"指的是这篇形式化文章，读者会误解。

**改法**：改为"案例论文"。

### 2. 术语前后不一致

- **检验粒子**：结论（中文第 546 行）和第 529 行写"试探粒子""试探体"，2.3–4.4 节一律是"检验粒子""检验体"。统一为后者。
- **人名术语**："洛伦兹"和"Lorentz"混用，"黎曼"（第 525 行）和"Riemann"混用。统一用 Lorentz、Riemann。
- **论证**：第 360 行"9 个文中论证"改为"9 个论文中的论证"。
- **前提**：第 538 行"命名的前提"改为"有名字的前提"，与第 57、71 行一致。
- **起始节点**：有三种叫法，"起始定义或约定""起始定义""出发点"，统一为一种。英文 starting definition 和 starting point 也有混用。
- **"项目"指别人的工作**：按约定，"项目"只指本文的验证工作。
  - 第 57 行"其他一些项目"改为"其他一些工作"；
  - 第 504 行"数学中的形式化项目"改为"数学中的形式化工作"；
  - 第 600 行"这些项目都用蓝图来组织"改为"这些形式化都用蓝图来组织"；
  - 第 612 行"项目网站"改为"Physlib 的网站"。
- **形式化检查**：第 53 行"形式检验"改为"形式化检查"。

### 3. 5.1 开头漏译、层级用词不对

**位置**：中文第 448 行，英文第 467 行。

**问题**：
- 英文是 "forming a closed loop from axioms to conclusion"，中文只有"形成一个完整的闭环"。
- 中文写"本节讨论"，这里是小节，应为"本小节"。

### 4. "ψ 切分"首次出现没有定义（中英都有）

**位置**：中文第 527 行，英文第 546 行。

**问题**：4.4 节和 2.3 节一直称它为"适配极端极限的切分"，到这里突然叫 ψ 切分。

**改法**：改回"适配极端极限的切分"，或在 4.4 节首次出现时注明"（下称 ψ 切分）"。

### 5. 读不顺的句子（中文行号/英文行号）

| 位置 | 原文 | 建议 |
|---|---|---|
| 285/304 | 这里 \lean{AD M q} 是数据块，一个元素来自计算的定义。 | 这里 \lean{AD M q} 是数据块，它是一个定义，元素取自计算结果。 |
| 42/61 | 作为坐标 jet 截断代数中的恒等式得到检验 | 作为由坐标 jet 构成的截断代数中的一条恒等式得到检验 |
| 53/72 | 形式化证明在规模上正在改变。 | 形式化证明的规模正在迅速扩大。 |
| 409/428 | 这一界限是这个问题本身的物理的一部分。即使每一步代数都被形式化，它也依然存在。 | 这一界限来自问题本身的物理，即使每一步代数都被形式化，它也依然存在。 |
| 554/573 | 把物理断言翻译成数学陈述、并带有表达近似的形式语言的那一层，还有待建设。 | 还有一层有待建设，它把物理断言翻译成数学陈述，并要有一种能表达近似的形式语言。 |
| 436/455 | 它们是算错的东西、关于计算写错的东西，或者交给重算的规格中的错误。 | 它们出在算出的结果、对计算的描述，或者交给重算的规格中。 |
| 186/205 | 依赖图由主持项目的 AI 助手与作者一起起草。依赖图在验证过程中不断变化。当 Lean 只能证明…… | 依赖图由主持项目的 AI 助手与作者一起起草，并在验证过程中不断变化：当 Lean 只能证明一个结论的一部分时，节点被拆开，随着检查的完成，状态也逐步提升。 |
| 498/517 | 错误就在形式陈述的紧上游，在那里 Lean 把这个方程当作给定。 | 错误正好出在形式陈述上游的那一步，Lean 在那里把这个方程当作给定。 |
| 263/282 | 但没有现成的洛伦兹流形上 Einstein--Maxwell 方程的表述。 | Mathlib 包含部分 Riemann 几何，但还没有在 Lorentz 流形上表述 Einstein--Maxwell 方程。 |
| 525/544 | 黑洞极端的条件是 $\|q\|=M$ | 黑洞达到极端的条件是 $\|q\|=M$ |

---

## 三、建议（不是错误，作者定夺）

### 1. 3.3 节的四个黑体段首

**位置**：英文第 284–290 行，`\paragraph{Jets at a point.}` 等四处。

**问题**：违反"不用黑体段首"的约定，也不在两处获准的编号列表之内。

**改法**：并入各段首句。

### 2. 还有两处 "derivation" 指研究对象

- **第 72 行**："as they did in the one studied here"，所指是 "physics derivations"。改为 "as they did in the paper studied here"。
- **第 100 行**："his derivation … lies entirely in Lean, while ours mostly does not"。"ours"有歧义，改为 "while most of the case paper's argument does not"。

### 3. 缺少的引用

- **"在重正化假设下得到"**（英文第 98、129 行）没有引用。案例论文引的是 Linz, Friedman & Wiseman 2014。
- **第 4 节点名但没有引用的工作**：Gralla 2012、MiSaTaQuWa、DeWitt–Brehme–Hobbs、Bonnor 条件（英文第 381、412、424 行）。
- **表 1（英文第 89 行）**：Physlib 的现状引的是 `ToobySmith2025`，那是 2024 年的 HepLean 论文。现状应引 `Physlib`。

### 4. bib 细节

- **`Hariharan2026`**：标题是 "Progress in Formalizing Sphere Packing in Dimension 8"，正文说已完成形式化。要查所引版本，arXiv v3 可能已改名。
- **`Physlib`**：note 写的是 "Formerly PhysLean and Lean-QuantumInfo"，应为 "formerly HepLean and PhysLean, merged with Lean-QuantumInfo"。
- **缺卷号和页码**：`Hubert2025`、`Schmoetten2022`。
- **页码格式不统一**：有的只给首页，有的给起止页。
- **注释过时**：bib 文件头注释仍是旧标题。

### 5. Lean 发现的错误是否算两个

CHANGELOG 记载 Lean 还发现过一处：手抄 `rn_iso` 的 $A_0$ 余项时漏掉了一个负号。按单极余项那条的标准，它也可以算作 Lean 发现的错误。这需要定一个计数规则，并在 4.5 节写明。

### 6. 偶极方程作为"定义是否忠实"的例子

**位置**：英文第 517 行（5.2）、第 571 行（结论）。

**问题**：
- 第二次盲算发现，方程和解本身是对的，错的是"方程来自哪个分量"的说明。表 6 把它列为"描述"错误。
- 用它说明"即使全部形式化，定义是否忠实仍要靠重算"，说服力不如第 4 次重算发现的规格错误（固定的半径、没写明的规范自由度）。后者是规格本身错了，形式化会原样继承。
- 而且如果第一层完全形式化，偶极方程本身也会在 Lean 中推出。

**建议**：结论里以规格错误为主例，偶极方程作为"描述错误"的例子。5.2 的写法相应调整。

### 7. "三项不依赖于方法的检验"

**位置**：英文第 381、569 行。

**问题**：其中的纯规范检验检查的是近区系数矩阵，属于方法内部的自洽检查。

**改法**：改称"自洽检验"，或者换成规范协变性 `gcov1`，并相应调整计数。

### 8. 重复

- "库管第一、二层，管不了第三层"在英文第 519、542、559 行和结论中说了四遍，可删一两处。
- 第 559 行"Four steps follow from this division"接得生硬。

### 9. 其他

- **英文第 236 行**：说"把问题写成定义"是最容易出错的一步。可补上"以及推导途中所做的选择"，与 5.1 对齐。
- **英文第 290 行**：前后两句说了同一件事，删去一句。
- **结论（英文第 567 行）**："take the computed results as explicit hypotheses"，而正文说矩阵是定义。改为 "as explicit inputs"。
- **英文第 540 行**："People are needed at the first and the last step"，但第 3、4 步也有人工审阅。
- **英文第 114 行**：把"在 Physlib 上重述"称为 "a natural next step"，但 5.3 列的四件事里没有它。
- **英文第 523 行与第 577 行**：正文说"我们不把自己的图称为 blueprint"，数据一节却指向 `verif_blueprint.md`。可加一句说明。另外可注明这些记录是中文写的。
- **英文第 619 行**：perfectoid、LTE、PFR、FLT 是建立在 Mathlib 之上的独立项目，不是在 Mathlib "里面"。而且 2019 年的 perfectoid 早于 leanblueprint，"这些项目都用蓝图组织"不完全对。
- **英文第 615 行**：Lean 4 在 2021 年发表，首个稳定版 v4.0.0 是 2023 年。
- **Mathlib 统计**：现在已变为 143,155 / 299,174 / 772。投稿前可以刷新一次。

---

## 修改顺序（建议）

1. 先改第一部分 12 条。第 7、9、11、12 条涉及措辞或需要实测，先把改法给作者看。
2. 再集中改第二部分中文。
3. 第三部分逐条由作者决定。

每改完一批：中英两版同步，编译检查无 Overfull、无未定义引用，更新 CHANGELOG，提交推送。
