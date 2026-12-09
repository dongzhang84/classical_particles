# 盲重算规格：阶段 4 第一轮（V1–V3）

本文件交给盲算方。它只写定义和约定，不含任何计算结果。起草：2026-11-29，待 Codex 审查有无泄露。

每条约定后面的方括号注明它在论文英文版 `papers/charged_bh_motion/paper_en.tex` 中的出处，供 Codex 审查时对照。交给盲算方的版本删去方括号和本段。

---

## 0. 工作规则

1. 你只能读写自己的工作目录。不得读取任何其他目录，不得联网搜索论文、讲义或任何现成的系数。
2. 计算工具用 Maxima 的 `ctensor` 包（已安装，命令 `maxima`）。曲率与 Maxwell 方程必须从度规分量和势出发由 `ctensor` 计算，不得使用现成的线性化公式。Python 只可用来整理输出格式，不可用来做代数运算。
3. 所有结果用精确有理数或精确有理函数表示，不用浮点数。
4. 遇到规格中没有说清的约定，不要猜：在输出的 `notes` 字段里写明你的选择及理由。
5. 交付：一个 JSON 文件 `results.json`（格式见第 6 节），全部 Maxima 源文件，以及运行日志。
6. 按 V2、V3、V1 的顺序做（V1 最大）。每做完一项就写一次 `results.json`，以免中途失败丢失结果。

---

## 1. 约定

- 号差 $(-,+,+,+)$，$G=c=1$，高斯单位。$F_{ab}=\partial_aA_b-\partial_bA_a$。[§2.1]
- $4\pi T_{ab}=F_{ac}F_b{}^c-\tfrac14g_{ab}F_{cd}F^{cd}$；场方程 $E_{ab}\equiv G_{ab}-8\pi T_{ab}=0$，$\mathcal M^a\equiv\nabla_bF^{ab}=0$。由于电磁应力张量无迹，$E_{ab}=0$ 等价于 $R_{ab}-8\pi T_{ab}=0$，可以用后者。[§2.1，§3.2]
- Christoffel、Riemann、Ricci 的约定：$\Gamma^a{}_{bc}=\tfrac12g^{ad}(\partial_bg_{dc}+\partial_cg_{db}-\partial_dg_{bc})$，$R^a{}_{bcd}=\partial_c\Gamma^a{}_{bd}-\partial_d\Gamma^a{}_{bc}+\Gamma^a{}_{ce}\Gamma^e{}_{bd}-\Gamma^a{}_{de}\Gamma^e{}_{bc}$，$R_{bd}=R^a{}_{bad}$（单位球面的 Ricci 标量为正）。请确认 `ctensor` 与此一致。
- 检验粒子满足 $Mu^b\nabla_bu^a=qF^a{}_bu^b$，同号电荷相斥（只用来确认势的符号）。[§2.1]
- 背景：质量 $M$、电荷 $q$ 的 Reissner–Nordström（RN）解，Schwarzschild 型坐标中 $\mathrm ds^2=-f\,\mathrm dt^2+f^{-1}\mathrm dr^2+r^2\mathrm d\Omega^2$，$f=1-2M/r+q^2/r^2$，$A=-(q/r)\,\mathrm dt$。记 $D\equiv r^2f=r^2-2Mr+q^2$。[§5.1]
- 各向同性半径 $\bar r$：$r=\bar r+M+\dfrac{M^2-q^2}{4\bar r}$。直角坐标 $\bar x^i=\bar r\,n^i$，时间 $\bar t$。[§3.1]
- “$M$、$q$ 的 $k$ 阶”指：令 $(M,q)\mapsto\varepsilon(M,q)$、固定 $q/M$，取 $\varepsilon^k$ 的系数。结果中可以出现 $q/M$ 这类零次比值。

---

## 2. V2：完整 RN 背景上的静态响应（不按 $M$、$q$ 截断）

“完整”指不对 $M$、$q$ 做展开。2.2 中规范不变量的构造要求 $q\neq0$；$q=0$（Schwarzschild）单独处理：给出电宇称的通解与外场解，说明是否有 $1/r^2$ 衰减的偶极项，不要求构造不变量。

### 2.1 $\ell=1$ 磁宇称 [§5.1，附录 B.2]

扰动取 $h_{t\phi}=h_0(r)\sin^2\theta$，$\delta A_\phi=w(r)\sin^2\theta$，其余为零。

任务：
1. 推出线性化 Einstein–Maxwell 方程化成的关于 $h_0$、$w$ 的常微分方程组。
2. 在 Laurent 多项式（$r$ 的有限个正负幂次之和）中求出通解，报告自由参数个数和每个独立解。
3. 对每个解说明它在视界 $r=r_+$（$D(r_+)=0$ 的较大根）处是否正则，以及方程的其余解（非 Laurent 多项式）在视界处的行为。

### 2.2 $\ell=1$ 电宇称 [§5.1，附录 B.2]

扰动取
$$h_{tt}=f\,H_0(r)\cos\theta,\quad h_{rr}=\frac{H_2(r)\cos\theta}f,\quad h_{AB}=r^2K(r)\cos\theta\,\Omega_{AB},\quad h_{r\theta}=-h_1(r)\sin\theta,\quad \delta A_t=a_t(r)\cos\theta ,$$
其中 $\Omega_{AB}$ 是单位球面度规。（$\delta A_r$、$\delta A_\theta$ 若由方程确定为纯规范，可以去掉；请说明。）

任务：
1. 写出静态 $\ell=1$ 规范矢量 $\xi^r=X(r)\cos\theta$、$\xi^\theta=-Y(r)\sin\theta/r^2$ 对 $H_0,H_2,K,h_1,a_t$ 的变换。
2. 在 $q\neq0$ 时，用 $a_t$ 吸收 $X$、用 $K$ 吸收 $Y$，构造三个规范不变量 $I_1,I_2,I_3$：它们分别等于规范 $a_t=K=0$ 中的 $H_0,H_2,h_1$。写出它们用一般规范下的 $H_0,H_2,K,h_1,a_t$ 表示的式子。
3. 在 Laurent 多项式中求出电宇称方程的通解，报告自由参数个数；把通解代入 $I_1,I_2,I_3$，报告结果（作为 $r$ 和自由参数的函数），以及它们依赖哪些参数组合。
4. 在规范 $a_t=K=0$ 中，找出线性化 Einstein 方程里只含 $H_0$ 的那个组合，写出关于 $H_0$ 的二阶常微分方程（用 $D$ 表示）。求出它的两个线性无关解（允许写成积分），报告第二个解在大 $r$ 处的首项，以及在非极端视界（$M>0$，$|q|<M$）和极端情形（$q=M$）下在视界处的行为。

### 2.3 静态 $\ell=2$ 潮汐响应 [§5.4，附录 B.3]

这一项在近区的各向同性直角坐标中做（见第 4.1 节的坐标和计阶规则）。

- 数据：真空潮汐场，即度规的 $\bar r^2$ 项（$\varepsilon^0$ 阶）
  $$h_{00}=-\bar r^2\,\mathcal E_{nn},\qquad h_{0i}=\tfrac23\,\bar r^2\,\mathcal B_{(n)i},\qquad h_{ij}=-\bar r^2\,\mathcal E_{nn}\,\delta_{ij},$$
  其中 $\mathcal E_{ij}$、$\mathcal B_{ij}$ 是常对称无迹矩阵，$\mathcal E_{nn}=\mathcal E_{ij}n^in^j$，$\mathcal B_{(n)i}=\epsilon_{ijk}n^j\mathcal B^k{}_ln^l$。势没有 $\bar r^2$ 的数据。请先确认这组数据在平直背景上满足真空方程。
- 未知量：$\varepsilon\bar r$ 和 $\varepsilon^2\bar r^0$ 两个幂次上最一般的静态 $\ell=2$ 度规项和势项。
- 背景：RN 的各向同性形式，展开到 $\varepsilon^2$。
- 任务：把度规和势代入完整的场方程，取到 $\varepsilon^2$，求通解。报告：方程是否对数据施加约束；通解（含全部规范自由参数），用 $\mathcal E_{nn}$、$\mathcal B_{(n)i}$、$\mathcal E_{ij}n^j$、$n_i\mathcal E_{nn}$ 等结构表示，至少包括 $\bar g_{ij}$ 以及 $\bar g_{00}$、$\bar g_{0i}$、$\bar A_0$、$\bar A_i$ 的 $\varepsilon\bar r$ 与 $\varepsilon^2\bar r^0$ 系数（作为自由参数的函数）。

---

## 3. V3：质量变化率 [§5.3]

### 3.1 通量恒等式

在平直度规 $\eta$ 上（领头算子），取时间奇的 $\ell=0$ 扰动
$$h_{00}=t\,\alpha(r),\qquad h_{0i}=n_i\,\beta(r),\qquad h_{ij}=t\,\big(\gamma(r)\,\delta_{ij}+\kappa(r)\,n_in_j\big),$$
其中 $\alpha,\beta$ 为任意函数，$\gamma=g_1/r+g_2$，$\kappa=k_1/r+k_2$（$g_1,g_2,k_1,k_2$ 为常数）。

任务：
1. 计算线性化的 $G_{0i}$，求 $r^2\,n^iG_{0i}$ 的球面平均，按 $r$ 的幂次报告系数。
2. 计算空间度规 $\tfrac{g_1}r\delta_{ij}+\tfrac{k_1}rn_in_j$ 的 ADM 质量 $M_{\rm ADM}=\tfrac1{16\pi}\oint(\partial_jh_{ij}-\partial_ih_{jj})\,\mathrm dS_i$。
3. 对单极质量为 $m(t)$ 的线性化度规，说明上面两个量与 $\dot m$ 的关系。

### 3.2 一阶场乘积的 $\ell=0$ 源

- 一阶近区外场部分 $G_2=(h_2,a_2)$：先按下面的设定自行求出。在 RN 的线性阶背景（$M$、$q$ 的一次）上，外场数据为 $h_{00}=-2\boldsymbol a\cdot\bar{\boldsymbol x}$、$a_0=\boldsymbol E\cdot\bar{\boldsymbol x}$、$a_i=\tfrac12(\boldsymbol B\times\bar{\boldsymbol x})_i$，加速度 $\boldsymbol a$ 当未知量；在 $\bar r^0$ 阶取最一般的 $\ell=1$ 响应（两种宇称），由大 $\bar r$ 处 $1/\bar r^2$ 阶的方程定出能定的系数，其余保留为自由符号。不加视界条件。[§4.2]
- 这里只取 P 规范中的一阶外场部分 $G_2$：不包括常数度规场 $c_{\alpha\beta}$ 及其响应，也不包括单极修正 $\delta M/\bar r$、$\delta q/\bar r$。
- 先由 $1/\bar r^2$ 阶的方程独立求出加速度 $\boldsymbol a$（用 $\boldsymbol E$ 等表示），代入 $G_2$。
- 把度规 $\bar g^{(0)}+\mu h_2$、势 $\bar A^{(0)}+\mu a_2$ 代入完整（非线性）场方程，取 $\mu^2$ 的系数，再取 $M$、$q$ 的零次与一次项。
- 任务：对 $(0i)$ 分量求 $n^iE_{0i}$ 的 $\ell=0$ 部分（球面平均），在 $\bar r$ 的每个出现的幂次上报告结果（含自由符号）。同时报告代入 $\boldsymbol a$ 之前（$\boldsymbol a$ 保留为符号）的同一结果。同时报告 $E_{00}$ 的 $\ell=0$ 部分，作为参考。

---

## 4. V1：真空背景中近区三阶的可解条件 [§5.4，附录 B.3]

### 4.1 设定

- **背景**：远区背景是真空（$F=0$，$R_{ab}=0$）。近区零阶是 RN，用各向同性直角坐标 $(\bar t,\bar x^i)$，度规与势展开到 $\varepsilon^2$。
- **计阶规则**：一项若含 $\bar r$（或 $\bar t$，$\bar t$ 也算一个长度）的 $p$ 次幂、$M$、$q$ 的 $k$ 次幂，则它属于近区第 $m=p+k$ 阶。远区第一阶场正比于 $M$、$q$，所以其系数（一阶加速度 $\boldsymbol a_1$、均匀场 $\boldsymbol f$、$\boldsymbol b$）记为 $\varepsilon^1$ 阶。[附录 B.3]
- **近区一阶**：在真空中，近区一阶场取为零（P 规范：远区一阶场在 $\gamma$ 上没有 $\bar r^0$ 项，单极修正并入 $M$、$q$）。[§5.4]
- **近区二阶（$m=2$）的拟设**：
  - 数据（$\varepsilon^1\bar r$）：$h_{00}=-2\boldsymbol a_1\cdot\bar{\boldsymbol x}$，$A_0=\boldsymbol f\cdot\bar{\boldsymbol x}$，$A_i=\tfrac12(\boldsymbol b\times\bar{\boldsymbol x})_i$。
  - 未知：在 $\varepsilon^1\bar r$、$\varepsilon^2\bar r^0$、$\varepsilon^3\bar r^{-1}$ 三个幂次上最一般的 $\ell=1$ 项（两种宇称）。
- **近区三阶（$m=3$）的拟设**：
  - 二阶解的时间依赖：$m=2$ 解中的每个系数（数据和解出的响应、包括自由参数）都依赖 $t_0$，在 $m=3$ 中贡献 $\bar t\,\partial_{t_0}$ 项。把这些 $t_0$ 导数当作新的独立符号（记作 `d` 前缀，见 4.2）。
  - $\varepsilon^1\bar r^2$：最一般的 $\ell=1$ 项（这是远区一阶场的 $\bar r^2$ 项，在三阶中作为数据处理）。
  - $\varepsilon^2\bar r$：二阶数据 $h_{00}=-2\boldsymbol a_2\cdot\bar{\boldsymbol x}$、$A_0=\boldsymbol E_2\cdot\bar{\boldsymbol x}$、$A_i=\tfrac12(\boldsymbol B_2\times\bar{\boldsymbol x})_i$，以及这个幂次上其余最一般的 $\ell=1$ 项（作为未知）。
  - $\varepsilon^3\bar r^0$：最一般的 $\ell=1$ 项（作为未知）。
- **数据与未知量互斥**：在同一个 $\varepsilon^k\bar r^p$ 上，指定的数据分量替换通用拟设中的相应系数，不再作为自由未知量。按 4.2 的命名：$\varepsilon^1\bar r$ 上 `A_1_1` $=-2\boldsymbol a_1$，`P0_1_1` $=\boldsymbol f$，`MP_1_1` $=\tfrac12\boldsymbol b$；$\varepsilon^2\bar r$ 上 `A_2_1` $=-2\boldsymbol a_2$，`P0_2_1` $=\boldsymbol E_2$，`MP_2_1` $=\tfrac12\boldsymbol B_2$；同一幂次的其余 9 个系数才是未知量。
- **时间导数**：只对独立的数据（$\boldsymbol a_1,\boldsymbol f,\boldsymbol b$）和 $m=2$ 解中保持自由的参数引入新的导数符号。已由 $m=2$ 方程解出的系数，按它的解（用数据和自由参数表示）求导。$m=2$ 得到的数据条件对 $t_0$ 求导后同样成立，在 $m=3$ 中一并施加。
- **方程**：把度规和势代入完整的 Einstein–Maxwell 方程，在 $m=2$ 和 $m=3$ 两阶上计算全部分量。不要固定规范：所有未由方程定出的系数保留为符号。

### 4.2 命名约定（比对需要，请严格遵守）

在给定的 $\varepsilon^k\bar r^p$ 上，最一般的 $\ell=1$ 项由 12 个常矢量决定，命名为 `X_k_p`（`X` 为下列名称之一，矢量分量用 `_x,_y,_z` 后缀；$p$ 为负时写成 `m1`）：

| 名称 | 所在分量与结构 |
|---|---|
| `A` | $h_{00}=\bar r^p\,A\cdot n$ |
| `B`、`C` | $h_{0i}=\bar r^p\,(B\cdot n\,n_i+C_i)$（电宇称） |
| `D`、`E`、`F` | $h_{ij}=\bar r^p\,(D\cdot n\,n_in_j+E_{(i}n_{j)}+F\cdot n\,\delta_{ij})$，$E_{(i}n_{j)}=\tfrac12(E_in_j+E_jn_i)$ |
| `P0` | $A_0=\bar r^p\,P0\cdot n$ |
| `PB`、`PC` | $A_i=\bar r^p\,(PB\cdot n\,n_i+PC_i)$（电宇称） |
| `MB` | $h_{0i}=\bar r^p\,(MB\times n)_i$（磁宇称） |
| `MH` | $h_{ij}=\bar r^p\,n_{(i}(MH\times n)_{j)}$（磁宇称） |
| `MP` | $A_i=\bar r^p\,(MP\times n)_i$（磁宇称） |

数据 $\boldsymbol a_1,\boldsymbol f,\boldsymbol b,\boldsymbol a_2,\boldsymbol E_2,\boldsymbol B_2$ 用这些名字，不再另外命名。$t_0$ 导数在名字前加 `d`（例如 `dC_2_0`、`dPC_2_0`、`da1`）。

### 4.3 任务

1. $m=2$：消去全部未知量后，报告数据必须满足的全部条件。
2. $m=3$：把 $m=2$ 的解代入，消去 $\varepsilon^3\bar r^0$ 和 $\varepsilon^2\bar r$ 中的未知量（数据 $\boldsymbol a_2,\boldsymbol E_2,\boldsymbol B_2$ 除外），把 $\varepsilon^1\bar r^2$ 的系数、$t_0$ 导数符号和 $\boldsymbol a_2,\boldsymbol E_2,\boldsymbol B_2$ 当作数据。报告数据必须满足的全部条件。特别指出：哪一条（或哪几条）条件含 $\boldsymbol a_2$，它的完整形式。
3. **保存方程组以供比对**：不同的消元顺序会给出不同但等价的条件。请另外交付 $m=2$ 与 $m=3$ 的原始线性方程（文件 `V1_m2_eqs.txt`、`V1_m3_eqs.txt`，每行一个方程，Maxima 线性格式）、变量顺序、数据列与未知列的划分，以及消元后的系数矩阵（行最简形，数据列放在最后），供按行空间比较。
4. 对含 $\boldsymbol a_2$ 的条件，检验它在下面的规范变换下是否不变：$\varepsilon^1$ 阶、$\bar r^3$ 的平直规范矢量 $\xi_i=\bar r^3\,(c_1v_i+c_2\,n_i\,n\cdot v)$（$v$ 为常矢量），作用在 RN 背景和平直背景上。报告该变换使哪些数据平移多少。

---

## 5. 交付前的自检

- 曲率约定已确认。
- V2：把 2.2 第 3 项的通解代回原方程，残差为零；$I_1,I_2,I_3$ 在 2.2 第 1 项的规范变换下确实不变。
- V3：3.1 第 1、2 项分别用一个具体的单极质量 $m(t)$ 检查。
- V1：$m=2$ 的条件用一个纯规范扰动检查（任取一个 $\varepsilon^1$ 阶的平直规范矢量，它产生的扰动应自动满足方程）。

---

## 6. 输出格式

`results.json`：
```json
{
  "tool": "Maxima x.y, ctensor",
  "conventions_check": "...",
  "V2": {
    "magnetic": {"odes": ["..."], "free_parameters": 0, "solutions": ["..."], "horizon": "..."},
    "electric": {"gauge_transform": {"H0": "...", "H2": "...", "K": "...", "h1": "...", "at": "..."},
                 "invariants_definition": {"I1": "...", "I2": "...", "I3": "..."},
                 "general_solution_free_parameters": 0,
                 "invariants_on_general_solution": {"I1": "...", "I2": "...", "I3": "..."},
                 "H0_ode": "...", "H0_solutions": ["...", "..."], "second_solution_large_r": "...",
                 "second_solution_horizon": {"nonextremal": "...", "extremal": "..."}},
    "l2": {"constraints": ["..."], "free_parameters": ["..."],
           "g00": "...", "g0i": "...", "A0": "...", "Ai": "..."}
  },
  "V3": {"flux": {"r2_n_G0i_average": {"r^1": "...", "r^0": "...", "...": "..."}, "ADM_mass": "...", "relation": "..."},
         "source": {"n_E0i_l0": {"order eps^0, r^p": "...", "...": "..."}, "E00_l0": {"...": "..."}}},
  "V1": {"m2_conditions": ["..."], "m3_conditions": ["..."], "a2_condition": "...",
         "files": {"m2_equations": "V1_m2_eqs.txt", "m3_equations": "V1_m3_eqs.txt", "variable_order": "...", "data_columns": ["..."], "unknown_columns": ["..."], "rref": "V1_m3_rref.txt"},
         "gauge_check": {"shifts": {"...": "..."}, "a2_condition_invariant": "true/false"}},
  "selfchecks": {"...": "..."},
  "notes": "规格中没有说清、你自行决定的地方"
}
```
所有表达式用 Maxima 线性输出（`display2d:false`）。
