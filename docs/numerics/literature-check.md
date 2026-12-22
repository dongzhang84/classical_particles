# 步骤 0：文献复查记录（2026-12-21）

计划书第六节步骤 0 的交付物。结论：**空白仍然存在**，RN 中没有任何工作给出完全耦合一阶自力的具体数值。但已有一个组在 2026-12-17 明确把耦合计算列为下一步，竞争风险从“可能”变成“具体”。

## 检索方法

INSPIRE 引用检索，列出引用以下七篇的全部文献：ZP 2014（1406.5111，23 篇）、LFW 2014（1406.5112，13 篇）、Zimmerman 等 2013（1211.3889，96 篇）、Burton–Osburn 2020（2010.12984，9 篇）、Zhu–Osburn 2018（1802.00836，14 篇）、BGR 2007（gr-qc/0609041，35 篇）、Castillo–Vega–Wardell 2018（1804.09224，8 篇）。另做作者检索（Osburn 2020 年后全部 7 篇）和标题关键词检索（self-force 与 Reissner、charged、electrovac、nonvacuum 的组合）。相关的几篇读了摘要，Lu 等 2026 读了正文。

## 发现

**Lu、Gao、Gong、Zhang、Zhang、Zhou，arXiv:2612.28055（2026-12-17）**，*Electromagnetic self-force on a charged particle in a circular orbit around a Reissner–Nordström black hole*。在固定的 RN 背景上，用频域 Lorenz 规范和模式求和计算圆轨道带电粒子的电磁自力，保留背景 Lorentz 力，不含度规扰动。这正是计划书中的“电磁近似”模型。他们推导了加速轨道径向正则化参数中的加速度项 B^r_acc（第 III B 节式 (41)），并在第 IV A 节用大 ℓ 衰减数值验证。时间分量与视界、无穷远能流平衡到高精度，与 Schwarzschild 已发表结果一致（第 IV B 节）。结论（第 V 节）写明下一步：“Modeling full electrovacuum binaries will further require incorporating linearized metric perturbations coupled to the electromagnetic field”。对本项目有三层含义：

- 电磁近似在圆轨道上已有数值，可以直接作为我们电磁部分的 Q ≠ 0 对照，不必自己从头建一个模型来比较。
- 加速世界线的正则化参数要用 LFW 2014 的加速粒子结果（1404.7039），并对照他们的 B^r_acc（第 III B 节式 (41)）。计划书阶段二第 4 步目前只写了 LFW 的耦合参数，需要补上。
- 该组的下一步（第 V 节）就是本项目的阶段二，速度要紧。

**Osburn 组 2020 年后**：7 篇，全部是 Kerr 或 Schwarzschild 的 Lorenz 规范方法（椭圆型方程、数值相对论方法、神经网络预条件），没有回到 RN 或耦合问题。其中 Osburn–Wardell–Battaglia 2026（2608.07934，Schwarzschild Lorenz 规范扰动的椭圆方程解法）可以作为备选路线“直接在 Lorenz 规范中求解”的方法参考。

**Krtouš–Zelnikov，arXiv:1910.04290（PRD 102, 024065, 2020）**：Schwarzschild 旁由支杆托住的带电小天体，由支杆张力反推自力。电磁自力在视界附近与经典结果略有不同（支杆影响电磁场），并明确指出静态的“引力自力”高阶修正**不唯一**，依赖极限过程。这与我们“耦合部分没有唯一的规范不变分法”属于同一类结论，但他们的背景不带电、讨论的是引力自力本身。论文中要引用并说明区别。

**LaHaye–Poisson 2020（2001.00430）、2021（2106.06968）**：Schwarzschild 背景，支杆或弦支撑的静态粒子，没有 c、d。

**Sarkar–Ali–Nasri，arXiv:2008.06095（EPJC 81, 725, 2021）**：形式讨论，声称除 ZP 的交叉项外还有“度规扰动对电磁自力的修正项”，没有数值。第一篇已从场方程推出一阶方程即 ZP，这些额外项若存在应在更高阶。论文中可用一句话说明。

**其余**：Corelli 2024（学位论文，数值相对论模拟的思想实验）、Wilson-Gerow 2026 与 Modrekiladze–Rothstein–Wilson-Gerow 2026（有物质环境中自力的有效场论，不涉及 RN 耦合）、Baek–Nam 2026（MP 中静电 Green 函数）、Di Russo 等 2026（极端 RN 标量扰动）、Bini–Carvalho–Geralico 2016（RN 圆轨道标量自力），都不给出耦合自力。大量引用 Zimmerman 等 2013 的是超荷、超旋的检验粒子思想实验，不涉及自力计算。

## 计划书中待核对的引用

- Léauté–Linet 1976：已核实，*Electrostatics in a Reissner–Nordström space-time*，Phys. Lett. A 58, 5。
- Alekseev–Belinski 2007：已核实，PRD 76, 021501（0706.1981）。
- Castillo–Vega–Wardell 2018 的作者署名：已核实。
- Zel'nikov–Frolov 1982（RN 中静止电荷的电磁自力）：保留，Sov. Phys. JETP 55, 191。INSPIRE 中没有收录这一条，出处按用户提供的写。
- Zimmerman 2015：已核实，1505.03915。

## 对计划书的影响（2026-12-21 已全部改入）

1. 第二节已有工作表加 Lu 等 2026，空白的表述改为“电磁近似已有圆轨道数值，完全耦合仍无”。
2. 阶段二第 4 步补加速世界线正则化参数（LFW 1404.7039，Lu 等的 B^r_acc）。
3. 核心对照“完全耦合对电磁近似”中的电磁近似数值可与 Lu 等对照。
4. 风险表“其他人已在做”一行改为具体：Lu–Gong 组已把耦合列为下一步。
5. 第一节“不存在唯一分法”的结论引 Krtouš–Zelnikov 2020 作为相邻结论。
6. 电磁近似在静态情形的基准引 Zel'nikov–Frolov 1982（Sov. Phys. JETP 55, 191）和 Léauté–Linet 1976（Phys. Lett. A 58, 5），补上出处。
