# 盲重算规格：阶段 4 第二轮（V4，电真空中的交叉项）

本文件交给盲算方。它只写定义和约定，不含任何计算结果。起草：2026-11-30，待 Codex 审查有无泄露。

每条约定后面的方括号注明它在论文英文版 `papers/charged_bh_motion/paper_en.tex` 中的出处，供 Codex 审查时对照。交给盲算方的版本删去方括号和本段。

---

## 0. 工作规则

1. 你只能读写自己的工作目录。不得读取任何其他目录，不得联网搜索论文、讲义或任何现成的系数。
2. 工作目录里的子目录 `round1/` 是上一轮另一位独立计算者（与你同样不接触任何外部结果）留下的全部文件，包括它的 Maxima 程序、背景定义和结果。你可以复用其中的程序和方法（例如截断级数的做法、直角坐标工具、$\ell=1$ 拟设的写法），也可以复用它算出的近区二阶解。请在 `notes` 中写明复用了哪些文件。
3. 计算工具用 Maxima 的 `ctensor` 包（命令 `maxima`）。曲率与 Maxwell 方程必须从度规分量和势出发计算，不得使用现成的线性化公式。注意：上一轮发现 ctensor 自带的截断模式 `ctayswitch` 在 `ctaypov=N` 时只对 $N-1$ 阶正确，请不要使用，改为自己截断。Python 只可用来整理输出格式，不可用来做代数运算。
4. 所有结果用精确有理数或精确有理函数表示。
5. 遇到规格中没有说清的约定，不要猜：在 `notes` 中写明你的选择及理由。
6. 交付：`results.json`（格式见第 5 节）、原始方程与行最简形文件、全部 Maxima 源文件和运行日志。分步保存，以免中途失败丢失结果。

---

## 1. 约定

与上一轮相同（见 `round1/spec.md` 第 1 节）：号差 $(-,+,+,+)$，$G=c=1$，高斯单位；$4\pi T_{ab}=F_{ac}F_b{}^c-\tfrac14g_{ab}F^2$；场方程 $R_{ab}-8\pi T_{ab}=0$、$\nabla_bF^{ab}=0$；曲率约定同上一轮；RN 背景的形式与各向同性半径的定义同上一轮。计阶规则：一项若含长度（$\bar r$ 或 $\bar t$）的 $p$ 次幂、$M$、$q$ 的 $k$ 次幂，则属于近区第 $m=p+k$ 阶。[§2.1、§3.1、附录 B.3]

结构命名同上一轮第 4.2 节：在 $\varepsilon^k\bar r^p$ 上，12 个常矢量 `A, B, C, D, E, F, P0, PB, PC, MB, MH, MP`，记为 `X_k_p`。

---

## 2. 设定 [§5.5，附录 B.4]

远区背景是一般电真空。在世界线附近，本任务只保留背景的**均匀**部分：均匀电场 $\boldsymbol E$、均匀磁场 $\boldsymbol B$ 和加速度 $\boldsymbol a_0$（背景场的梯度和曲率不保留）。远区第一阶场的数据为均匀场 $\boldsymbol f$、$\boldsymbol b$ 和一阶加速度 $\boldsymbol a_1$。

用两个记号参数区分数据的来源：$\mu_1$ 标记背景数据 $(\boldsymbol E,\boldsymbol B,\boldsymbol a_0)$ 的次数，$\mu_2$ 标记一阶数据 $(\boldsymbol f,\boldsymbol b,\boldsymbol a_1)$ 及其诱导量的次数。本任务只要 $\mu_1\mu_2$ 项（**双线性部分**）。

**近区一阶（$m=1$）场 $U_b$**（$\mu_1$ 的一次）：RN 在背景均匀场和加速度中的 $\ell=1$ 响应。
- 数据（$\varepsilon^0\bar r$）：`A_0_1` $=-2\boldsymbol a_0$，`P0_0_1` $=\boldsymbol E$，`MP_0_1` $=\tfrac12\boldsymbol B$。$\varepsilon^0\bar r$ 上其余九个结构作为规范选择**直接取零**（背景用 Fermi 坐标和给定的势规范），不纳入拟设。
- 未知：$\varepsilon^1\bar r^0$、$\varepsilon^2\bar r^{-1}$、$\varepsilon^3\bar r^{-2}$ 上最一般的 $\ell=1$ 项（两种宇称）。
- 在 RN 背景（展开到所需的 $\varepsilon$ 阶）上解线性化方程，得到可解条件和响应。方程没有定出的自由参数取零（P 规范的代表）。

**近区二阶（$m=2$）场 $U_1$**（$\mu_2$ 的一次，与背景无关）：即上一轮 V1 的近区二阶解。
- 数据（$\varepsilon^1\bar r$）：`A_1_1` $=-2\boldsymbol a_1$，`P0_1_1` $=\boldsymbol f$，`MP_1_1` $=\tfrac12\boldsymbol b$。
- 未知：$\varepsilon^1\bar r$（其余系数）、$\varepsilon^2\bar r^0$、$\varepsilon^3\bar r^{-1}$ 上最一般的 $\ell=1$ 项。
- 可解条件照上一轮施加；方程没有定出的自由参数取零。可以直接复用 `round1/` 中的解，但请核对它在本任务的截断下仍然成立。

**关于“自由参数取零”**：哪些系数算“自由参数”取决于消元顺序，不同的选择会给出不同（彼此差一个规范变换）的 $U_b$、$U_1$。所以请**逐个列出你置零的系数**，并交付**完整的** $U_b$、$U_1$（每个结构在每个 $\varepsilon^k\bar r^p$ 上的系数，置零后的形式），说明它们对应的规范。比对时会先对齐低阶场的规范，再判断 $\boldsymbol a_2$ 条件中的交叉项。

**近区三阶（$m=3$）场的双线性部分 $U_3$**（$\mu_1\mu_2$ 的一次）：
- $\varepsilon^1\bar r^2$、$\varepsilon^2\bar r^1$、$\varepsilon^3\bar r^0$ 上最一般的 $\ell=1$ 项（两种宇称）。
- 其中 $\varepsilon^2\bar r^1$ 上的二阶数据按上一轮的命名：`A_2_1` $=-2\boldsymbol a_2$，`P0_2_1` $=\boldsymbol E_2$，`MP_2_1` $=\tfrac12\boldsymbol B_2$；这一幂次的其余系数为未知。$\varepsilon^1\bar r^2$ 的系数（远区一阶场的 $\bar r^2$ 项）作为数据处理。
- 只考虑静态：本任务不引入 $\bar t$ 依赖。

**方程**：度规 $=$ 各向同性 RN 背景 $+\ \mu_1U_b+\mu_2U_1+\mu_1\mu_2U_3$，势同理。代入**完整的**（非线性）Einstein–Maxwell 方程，取 $\mu_1\mu_2$ 的系数，在近区第三阶上计算全部分量，投影到 $\ell=1$ 的两种宇称。背景 RN 展开到 $\varepsilon^3$。

---

## 3. 任务

1. 报告 $m=1$ 的可解条件和 $U_b$ 的响应（自由参数取零后）。
2. 核对 $U_1$（$m=2$ 解）在本任务的截断下成立。
3. 在 $m=3$ 的双线性方程中，消去 $\varepsilon^3\bar r^0$ 和 $\varepsilon^2\bar r^1$ 中的未知量（数据 $\boldsymbol a_2,\boldsymbol E_2,\boldsymbol B_2$ 除外），把 $\varepsilon^1\bar r^2$ 的系数和 $\boldsymbol a_2,\boldsymbol E_2,\boldsymbol B_2$ 当作数据，报告数据必须满足的全部条件。
4. 指出含 $\boldsymbol a_2$ 的条件（一条或几条）的完整形式，并明确回答：其中是否出现双线性源项，即 $(\boldsymbol E,\boldsymbol B,\boldsymbol a_0)$ 与 $(\boldsymbol f,\boldsymbol b,\boldsymbol a_1)$ 的乘积。
5. 列出其余含双线性源项的条件，并说明它们约束的是哪些量。
6. **保存方程组以供比对**：交付 $m=3$ 双线性方程的原始线性方程（`V4_m3_eqs.txt`）、变量顺序、数据列与未知列的划分（`V4_variables.txt`），以及消元后的行最简形（`V4_m3_rref.txt`，数据列放在最后）。

---

## 4. 自检

- 曲率约定与上一轮一致（可复用上一轮的检查）。
- $U_b$、$U_1$ 代回各自的线性化方程，残差为零。
- **双线性源的极化恒等式（必做）**：记 $Q[\cdot]$ 为场方程中关于扰动的二次部分。分别计算 (a) 直接取 $\mu_1\mu_2$ 系数得到的双线性源，(b) $Q[U_b+U_1]-Q[U_b]-Q[U_1]$（在第三阶、所需截断下），要求两者逐分量一致。
- **纯规范检验（可选，额外）**：取一个带 $\mu_1\mu_2$ 的 $\varepsilon^1$ 阶、$\bar r^3$ 平直规范矢量（例如上一轮 V1 第 4.3 节第 4 项的形式），确认它产生的扰动满足 $m=3$ 的双线性方程。注意它只检验 $U_3$ 的齐次算子，不检验双线性源。

---

## 5. 输出格式

`results.json`：
```json
{
  "tool": "Maxima x.y, ctensor",
  "reused_from_round1": ["..."],
  "Ub": {"m1_conditions": ["..."], "zeroed_coefficients": ["..."], "full_field": {"X_k_p": "..."}, "gauge": "..."},
  "U1": {"zeroed_coefficients": ["..."], "full_field": {"X_k_p": "..."}, "gauge": "..."},
  "U1_check": "...",
  "V4": {"m3_conditions": ["..."], "a2_conditions": ["..."],
         "bilinear_source_in_a2_condition": "yes/no",
         "conditions_with_bilinear_source": ["..."],
         "files": {"m3_equations": "V4_m3_eqs.txt", "variables": "V4_variables.txt", "rref": "V4_m3_rref.txt"}},
  "selfchecks": {"...": "..."},
  "notes": "..."
}
```
所有表达式用 Maxima 线性输出（`display2d:false`）。
