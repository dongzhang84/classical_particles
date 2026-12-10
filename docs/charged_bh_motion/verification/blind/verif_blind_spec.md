# 盲重算规格（阶段 2）

本文件交给盲算方。它只写定义和约定，不含任何计算结果。起草：2026-11-29，待 Codex 审查有无泄露。

每条约定后面的方括号注明它在论文英文版 `papers/charged_bh_motion/paper_en.tex` 中的出处，供 Codex 审查时对照。交给盲算方的版本删去方括号和本段。

---

## 0. 工作规则

1. 你只能读写自己的工作目录。不得读取任何其他目录，不得联网搜索论文、讲义或任何现成的系数。
2. 计算工具用 Maxima 的 `ctensor` 包（已安装，命令 `maxima`）。曲率与 Maxwell 方程必须从度规分量和势出发由 `ctensor` 计算，不得使用现成的线性化公式。Python 只可用来整理输出格式，不可用来做代数运算。
3. 所有结果用精确有理数表示，不用浮点数。
4. 遇到规格中没有说清的约定，不要猜：在输出的 `notes` 字段里写明你的选择及理由。
5. 交付：一个 JSON 文件 `results.json`（格式见第 8 节），全部 Maxima 源文件，以及运行日志。

---

## 1. 约定

- 号差 $(-,+,+,+)$，$G=c=1$，高斯单位。[§2.1]
- 场只有度规 $g_{ab}$ 和势 $A_a$，$F=\mathrm dA$，即 $F_{ab}=\partial_aA_b-\partial_bA_a$。[§2.1]
- 电磁能量–动量张量：$4\pi T_{ab}=F_{ac}F_b{}^c-\tfrac14g_{ab}F_{cd}F^{cd}$。[§2.1 `eq:T`]
- 场方程的左边：$E_{ab}=G_{ab}-8\pi T_{ab}$，$\mathcal M^a=\nabla_bF^{ab}$。[§2.1 `eq:EMdef`]
- Christoffel 符号 $\Gamma^a{}_{bc}=\tfrac12g^{ad}(\partial_bg_{dc}+\partial_cg_{db}-\partial_dg_{bc})$；Riemann 张量 $R^a{}_{bcd}=\partial_c\Gamma^a{}_{bd}-\partial_d\Gamma^a{}_{bc}+\Gamma^a{}_{ce}\Gamma^e{}_{bd}-\Gamma^a{}_{de}\Gamma^e{}_{bc}$；Ricci 张量 $R_{bd}=R^a{}_{bad}$。在这些约定下，单位球面的 Ricci 标量为正。请先确认 `ctensor` 的约定与此一致，不一致就换算，并在 `notes` 中说明。
- 由于电磁应力张量无迹，$E_{ab}=0$ 等价于 $R_{ab}-8\pi T_{ab}=0$。输出一律用 $R_{ab}-8\pi T_{ab}$ 的分量。[§3.2]
- 检验粒子的运动方程为 $Mu^b\nabla_bu^a=qF^a{}_bu^b$；同号电荷相斥。这条只用来确认势的符号约定。[§2.1]

---

## 2. 背景

- 背景是质量 $M$、电荷 $q$ 的 Reissner–Nordström（RN）解。在 Schwarzschild 型坐标 $(t,r,\theta,\phi)$ 中，
  $$\mathrm ds^2=-f\,\mathrm dt^2+f^{-1}\mathrm dr^2+r^2\mathrm d\Omega^2,\qquad f=1-\frac{2M}r+\frac{q^2}{r^2},\qquad A=-\frac qr\,\mathrm dt .$$
  [§5.1]
- 各向同性半径 $\bar r$ 的定义：使空间度规共形平坦的径向坐标，满足 $r=\bar r+M+\dfrac{M^2-q^2}{4\bar r}$。直角坐标 $\bar x^i=\bar r\,n^i$，$n^i=\bar x^i/\bar r$，时间坐标记为 $\bar t$。[§3.1]
- **对象 B0**：把 RN 度规和势写成各向同性直角坐标的形式，按 $1/\bar r$ 展开到 $1/\bar r^2$ 项（含 $M^2$、$q^2$、$qM$ 的系数），并写出只保留到 $M$、$q$ 一次项的“线性阶背景”。下面的对象 B1–B3 都在这个线性阶背景上计算。

---

## 3. $\ell=1$ 电型时间偶块的分解

**张量结构** [§3.2 `eq:harm`]：对任意对称张量 $X_{\alpha\beta}$（度规扰动或场方程的分量），它的 $\ell=1$ 电宇称部分写成
$$X_{00}=X^A_in^i,\qquad X_{i0}=X^B_jn^jn_i+X^C_i,\qquad X_{ij}=X^D_kn^kn_in_j+X^E_{(i}n_{j)}+X^F_kn^k\delta_{ij},$$
其中 $X^E_{(i}n_{j)}=\tfrac12(X^E_in_j+X^E_jn_i)$。对矢量 $V_\alpha$（例如势），写成 $V_0=V^0_in^i$，$V_i=V^B_jn^jn_i+V^C_i$。各系数 $X^A_i,\dots$ 是常空间矢量乘以 $\bar r$、$\bar t$ 的幂。空间指标用 $\delta_{ij}$ 升降，重复指标求和。

**输入** [§3.2 `eq:block-input`]：近区扰动 $(h_{ab},a_a)$ 取下面的形式，共 15 个常空间矢量（6 个“数据”，9 个“未知”）：
$$
\begin{aligned}
h_{00}&=\bar r\,D^A\!\cdot n+H^A\!\cdot n,\qquad
h_{i0}=\bar t\,D^C_i+\frac{\bar t}{\bar r}\big(\dot K^B\!\cdot n\,n_i+\dot K^C_i\big),\\
h_{ij}&=\bar r\big(n_{(i}D^E_{j)}+\delta_{ij}\,D^F\!\cdot n\big)+H^D\!\cdot n\,n_in_j+H^E_{(i}n_{j)}+H^F\!\cdot n\,\delta_{ij},\\
a_0&=\bar r\,E^0\!\cdot n+H'\!\cdot n,\qquad
a_i=\bar t\,E^C_i+\frac{\bar t}{\bar r}\big(\dot K'^B\!\cdot n\,n_i+\dot K'^C_i\big).
\end{aligned}
$$
- 数据：$D^A,D^C,D^E,D^F,E^0,E^C$。未知：$H^A,H^D,H^E,H^F,\dot K^B,\dot K^C,H',\dot K'^B,\dot K'^C$。
- 带点的 $\dot K^B,\dot K^C,\dot K'^B,\dot K'^C$ 在本阶作为独立的常矢量处理（点只是名字的一部分）。[§3.2]
- 这里的 $h$、$a$ 是度规和势的扰动：$g=\bar g^{(0)}+\epsilon h$，$A=\bar A^{(0)}+\epsilon a$，$\bar g^{(0)}$、$\bar A^{(0)}$ 是线性阶背景。

**输出** [§3.2 `eq:block-output`]：把扰动代入场方程，取 $\epsilon$ 的一次项（线性化），再取 $M$、$q$ 的零次和一次项（即令 $(M,q)\mapsto\varepsilon(M,q)$、固定 $q/M$ 后，取 $\varepsilon$ 的零次和一次项）。按下式读出 9 个输出系数矢量：
$$
\begin{gathered}
(R-8\pi T)_{00}=\frac{R^A\!\cdot n}{\bar r^2},\qquad
(R-8\pi T)_{i0}=\frac{\bar t}{\bar r^3}\big(R^B\!\cdot n\,n_i+R^C_i\big),\\
(R-8\pi T)_{ij}=\frac1{\bar r^2}\big(R^D\!\cdot n\,n_in_j+R^E_{(i}n_{j)}+R^F\!\cdot n\,\delta_{ij}\big),\\
\mathcal M^0=\frac{R^X\!\cdot n}{\bar r^2},\qquad
\mathcal M^i=\frac{\bar t}{\bar r^3}\big(R^Y\!\cdot n\,n^i+R^Z_i\big).
\end{gathered}
$$
- 时间偶的分量（$00$、$ij$、$\mathcal M^0$）在 $1/\bar r^2$ 阶读取，时间奇的分量（$i0$、$\mathcal M^i$）在 $\bar t/\bar r^3$ 阶读取。其他阶的项不读。
- 线性化时，$T_{ab}$ 中背景 Coulomb 场与扰动场的交叉项要保留。

---

## 4. 对象 B1：系数矩阵

对 15 个输入矢量逐个计算：令其中一个输入矢量等于常矢量 $V$，其余 14 个为零，代入第 3 节，读出 9 个输出。由背景的各向同性，每个输出都等于（$M$、$q$ 的表达式）$\times V$。这个表达式就是矩阵元。

- 行的顺序：$R^A,R^B,R^C,R^D,R^E,R^F,R^X,R^Y,R^Z$。
- 列的顺序：$D^A,D^C,D^E,D^F,E^0,E^C,H^A,H^D,H^E,H^F,\dot K^B,\dot K^C,H',\dot K'^B,\dot K'^C$。
- 建议取 $V$ 沿 $z$ 轴，在若干方向上读取以确认结构，但最终报告的矩阵元必须与 $V$ 的方向无关。

---

## 5. 对象 B2：近区一阶解的 $\bar r^0$ 系数

设定 [§3.2、§4.2]：近区一阶（$m=1$）的外场数据为
$$h_{00}=-2\,\boldsymbol a\cdot\bar{\boldsymbol x},\qquad a_0=\boldsymbol E\cdot\bar{\boldsymbol x},\qquad a_i=\tfrac12(\boldsymbol B\times\bar{\boldsymbol x})_i ,$$
其中 $\boldsymbol E$、$\boldsymbol B$ 是给定的常矢量，加速度 $\boldsymbol a$ 当作未知量。这一阶没有其他数据，即第 3 节中 $D^A=-2\boldsymbol a$，$E^0=\boldsymbol E$，其余数据为零；磁场部分属于磁宇称，与电型块分开处理。

任务：
1. **电型块**：只取静态的未知项 $H^A,H^D,H^E,H^F,H'$（$\dot K$ 类为零），用你的 B1 矩阵写出 $m=1$ 的方程（源为零），求出 $\boldsymbol a$ 以及能由方程确定的 $\bar r^0$ 系数组合。报告哪些组合由方程确定，哪些保持自由。
2. **磁型块**：在 $\bar r^0$ 阶取 $h_{0i}=W\,(\boldsymbol B\times n)_i$、$a_i=U\,(\boldsymbol B\times n)_i$ 的形式，在 $M$、$q$ 的一次阶、$1/\bar r^2$ 处由场方程求出 $W$、$U$。
3. 这是大 $\bar r$ 处的截断计算，**不要**加视界条件。

---

## 6. 对象 B3：源项

设定 [§4.4、附录 B.1]：
- 常数度规场 $c_{\alpha\beta}$（对称，10 个独立常数）及其在 RN 背景中的 $1/\bar r$ 响应，取为背景的一个规范变换：用生成元
  $$\xi^0=-c_{0i}\bar x^i-\tfrac12c_{00}\,\bar t,\qquad \xi^i=\tfrac12c_{ij}\bar x^j ,$$
  记 $h_c=\mathcal L_\xi\bar g^{(0)}$，势的部分 $a_c=\mathcal L_\xi\bar A^{(0)}$，其中背景取线性阶。请先确认 $\mathcal L_\xi\eta=c$。
- 外场部分 $G_2=(h_2,a_2)$：第 5 节的外场数据加上你在 B2 中求出的 $\bar r^0$ 响应（电型与磁型都要），其中 $\boldsymbol a$ 取你求出的值，方程没有确定的自由系数**保留为符号**。
- 把度规 $g=\bar g^{(0)}+\mu_1h_c+\mu_2h_2$ 和势 $A=\bar A^{(0)}+\mu_1a_c+\mu_2a_2$ 代入**完整的**（非线性的）场方程，取 $\mu_1\mu_2$ 的系数，再取 $M$、$q$ 的一次阶（含义见下），各行按第 3 节规定的阶读取（时间偶的行取 $1/\bar r^2$，时间奇的行 $Q^B,Q^C,Q^Y,Q^Z$ 取 $\bar t/\bar r^3$），投影到第 3 节的 9 个输出。记得到的量为 $Q$（即 $Q^A,\dots,Q^Z$）。“$M$、$q$ 的一次阶”指：令 $(M,q)\mapsto\varepsilon(M,q)$，固定 $q/M$，取 $\varepsilon$ 的一次项。注意 $G_2$ 中的系数可能含 $q/M$ 这类零次比值（例如 $\boldsymbol a$），所以结果可以含 $q^2/M$ 这样的项，不要把它们当作高阶项删去。符号约定：场方程写成 $\mathcal E^{(1)}+Q=0$，源项 $s=-Q$。
- $w_1$：取你的 B1 矩阵中 9 个未知列构成的 $9\times9$ 块，求它的左零向量（行向量 $w$，满足 $w\,U=0$）。$w_1$ 是其中作用在 6 个数据列上**不为零**的那一个方向，归一化规定为 $R^E$ 行的权重为 1。如果满足条件的 $w_1$ 不唯一，报告你的选择以及零空间的一组基。

报告：$Q^A,\dots,Q^Z$ 的 $x$ 分量（作为 $c_{\alpha\beta}$、$\boldsymbol E$、$\boldsymbol B$、自由系数和 $M$、$q$ 的精确有理函数），你所用的 $w_1$，以及 $w_1Q$ 的 $x$ 分量。

---

## 7. 自检与附加任务

**B4（自检）**：纯规范扰动 $h=\mathcal L_\zeta\bar g^{(0)}$、$a=\mathcal L_\zeta\bar A^{(0)}+\mathrm d\chi$ 是线性化方程的精确解。至少用下面几个生成元：
- 时间方向的生成元：协变分量 $\zeta_0=\bar t\,(\boldsymbol c\cdot\bar{\boldsymbol x})$、$\zeta_i=0$（指标用 $\eta$ 升降；如果你改用背景度规升降，请在 `notes` 中说明，两种做法在所读的阶上应给出同样的结论）；
- 空间生成元 $\zeta^i$ 为 $\bar x$ 的线性和二次多项式（各取至少一个 $\ell=1$ 型的例子）；
- 电磁规范 $\chi=\bar t\,(\boldsymbol c\cdot\bar{\boldsymbol x})$。

对每个生成元，把它产生的扰动按第 3 节分解成 15 个输入矢量，代入你的 B1 矩阵，报告 9 个输出是否全为零。这一项只是自检：不通过说明有错，通过不说明全对。

**B5（附加）**：在**完整的** RN 背景（不截断 $M$、$q$）上，取静态 $\ell=1$ 偶宇称扰动
$$h_{tt}=fH_0\cos\theta,\quad h_{rr}=\frac{H_2\cos\theta}f,\quad h_{AB}=r^2K\cos\theta\,\Omega_{AB},\quad h_{r\theta}=-h_1\sin\theta,\quad \delta A_t=a_t\cos\theta ,$$
其中 $\Omega_{AB}$ 是单位球面度规。在 $a_t=K=0$ 的规范中，找出线性化 Einstein 方程里**只含 $H_0$** 的那个分量组合，写出它给出的关于 $H_0(r)$ 的二阶常微分方程（用 $D\equiv r^2f$ 表示）。[§5.1]

---

## 8. 输出格式

`results.json`：
```json
{
  "tool": "Maxima x.y, ctensor",
  "conventions_check": "说明 ctensor 的曲率约定与第 1 节是否一致",
  "B0": {"g_tt": "...", "g_ij_factor": "...", "A_t": "...", "linear_background": "..."},
  "B1": {"R^A,D^A": "...", "R^A,D^C": "...", "...": "..."},
  "B2": {"a": "...", "determined": {"...": "..."}, "free": ["..."], "W": "...", "U": "..."},
  "B3": {"Q^A_x": "...", "...": "...", "w1": {"R^A": "...", "...": "..."}, "w1Q_x": "..."},
  "B4": {"generator_1": {"description": "...", "residuals": {"R^A": "0", "...": "..."}}, "...": {}},
  "B5": {"ode": "..."},
  "notes": "规格中没有说清、你自行决定的地方"
}
```
- B1 共 135 个键，值是 $M$、$q$ 的精确表达式字符串（零也要写出）。
- 所有表达式用 Maxima 的线性输出格式（`display2d:false`）。
