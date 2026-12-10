# 盲重算规格：阶段 4 第三轮（八个只经我们程序计算的节点）

本文件交给盲算方。它只写定义、约定、参数点和交付格式，不含任何计算结果。起草：2026-12-02，待 Codex 审查有无泄露。

每条约定后面的方括号注明它在论文英文版 `papers/charged_bh_motion/paper_en.tex` 中的出处，供审查时对照。交给盲算方的版本删去方括号和本段。

对应依赖图节点：A1 `B2`，A2 `T1`，A3 `naive`，A4 `psi`，B1 `bgX`，B2 `mpX`，B3 `l0mass`，B4 `Gcorr`。

---

## 0. 工作规则

1. 在仓库外新建一个工作目录（例如 `/tmp/cp_blind4/`），只在其中读写。不得读取 `~/Projects/` 下的任何文件，不得联网查论文、讲义或现成系数。
2. 计算工具自选（Maxima、mpmath、Mathematica 等），但不得使用本项目的程序。A 部分要求高精度数值（至少 30 位有效数字），能精确的地方用精确有理数。B 部分要求精确有理数或精确有理函数，曲率与 Maxwell 方程必须从度规分量和势出发计算。
3. 规格中没有说清的约定，不要猜：在 `notes` 中写明你的选择及理由。
4. 交付：`results.json`（第 4 节）、全部源文件、运行日志、`notes`。分步保存。

---

## 1. 约定

号差 $(-,+,+,+)$，$G=c=1$，高斯单位。$4\pi T_{ab}=F_{ac}F_b{}^c-\tfrac14g_{ab}F^2$，场方程 $R_{ab}-8\pi T_{ab}=0$、$\nabla_bF^{ab}=0$。检验粒子满足 $M\,u^b\nabla_bu^a=q\,F^a{}_bu^b$。[§2.1]

---

## 2. A 部分：Alekseev–Belinski 精确解

### 2.1 解 [§6.1；AB 原文式 (1)–(10)]

度规（AB 用号差 $(+,-,-,-)$）$ds^2=H\,dt^2-f(d\rho^2+dz^2)-\rho^2H^{-1}d\varphi^2$，势 $A_t=\Phi$。记 $x_k=r_k-m_k$（$k=1,2$），
$$\rho=\sqrt{x_k^2-\sigma_k^2}\,\sin\theta_k,\qquad z=z_k+x_k\cos\theta_k,\qquad \ell=z_2-z_1,$$
$$H=\frac{[x_1^2-\sigma_1^2+\gamma^2\sin^2\theta_2][x_2^2-\sigma_2^2+\gamma^2\sin^2\theta_1]}{\mathcal D^2},\qquad
\Phi=\frac{(e_1-\gamma)x_2+(e_2+\gamma)x_1+\gamma(m_1\cos\theta_1+m_2\cos\theta_2)}{\mathcal D},$$
$$f=\frac{\mathcal D^2}{[x_1^2-\sigma_1^2\cos^2\theta_1][x_2^2-\sigma_2^2\cos^2\theta_2]},\qquad
\mathcal D=r_1r_2-(e_1-\gamma-\gamma\cos\theta_2)(e_2+\gamma-\gamma\cos\theta_1),$$
$$\sigma_1^2=m_1^2-e_1^2+2e_1\gamma,\quad \sigma_2^2=m_2^2-e_2^2-2e_2\gamma,\quad \gamma=\frac{m_2e_1-m_1e_2}{\ell+m_1+m_2},\quad m_1m_2=(e_1-\gamma)(e_2+\gamma).$$
构型：源 1 是小的非极端黑洞（$\sigma_1$ 为实，视界是 $z$ 轴上 $z_1-\sigma_1\le z\le z_1+\sigma_1$ 的棒），源 2 是大的 RN 裸奇点（$e_2>m_2$）。

### 2.2 小参数与不变量 [§6.1]

- 小参数 $\varepsilon$：$e_1=\varepsilon e$，$\ell$、$m_2$、$e_2$、$e$ 固定，$m_1$ 由平衡条件解为 $\varepsilon$ 的级数。
- 视界面积 $A_1$、表面引力 $\kappa_1$（静态 Weyl 度规 $\kappa^2=\lim_{\rho\to0}H/(\rho^2f)$，在棒上取值）。$r_+^2=A_1/4\pi$，$\kappa_1A_1=4\pi\sigma_1$。
- 局部质量 $\mu=(r_+^2+e_1^2)/(2r_+)$，$\kappa_{\rm loc}(\mu,e_1)=(r_+^2-e_1^2)/(2r_+^3)$，红移 $N=\kappa_1/\kappa_{\rm loc}$。
- $M_{\rm tot}=m_1+m_2$，$Q_{\rm tot}=e_1+e_2$。$R$ 是 RN$(M_{\rm tot},Q_{\rm tot})$ 中红移等于 $N$ 的半径，即由 $N^2=1-2M_{\rm tot}/R+Q_{\rm tot}^2/R^2$ 定出（取大于外视界的根），它随 $\varepsilon$ 变化，$\varepsilon=0$ 时 $R=\ell+m_2$。参数点中写的 $R$ 指 $\varepsilon=0$ 时的值 $\ell+m_2$。（2026-12-02 订正：第一版误写为 $R=\ell+m_2$ 固定。）Bonnor 条件：$e/\mu=(M_{\rm tot}R-Q_{\rm tot}^2)/(Q_{\rm tot}RN)$，这里 $e/\mu$ 指 $e_1/\mu$。
- $B\equiv(e_1/\mu)\big/\big[(M_{\rm tot}R-Q_{\rm tot}^2)/(Q_{\rm tot}RN)\big]=B_0+B_1\varepsilon+B_2\varepsilon^2+\dots$

### 2.3 任务

**A1（`B2`）**：求 $B_0$、$B_1$、$B_2$。
- 参数点：$(m_2,e,e_2,\ell)=(1,1,1.5,10)$、$(1,1,1.5,20)$、$(1,1,2,10)$、$(1,0.5,1.5,10)$。
- 极端邻域：$m_2=e=1$，$R=11,21,41,81$，独立确定 $e_2\to m_2$ 时 $B_2$ 的首个非零幂次和系数（用若干 $e_2-m_2$ 值外推，写明方法与误差估计，不预设幂次）。

**A2（`T1`）**：一阶检验 [§6.2]。
- 检验体静止于场 $(H,\Phi)$ 中满足 $\mu\,\partial\sqrt H=-e\,\partial\Phi$（导数沿两源连线）。
- 把 $H$、$\Phi$ 在固定的远处点按 $\varepsilon$ 展开，再在小黑洞附近按 $r$ 作 Laurent 展开，原点取视界棒的中点。这里 $r=\sqrt{\rho^2+(z-z_1)^2}$、$\cos\theta=(z-z_1)/r$，即 Weyl 辅助平面中的球坐标，$z$ 轴为对称轴。先展开 $\varepsilon$，再展开 $r$，并记录两个展开的适用范围。
- 正则场：在 $\gamma$ 上的值取 $r^0$ 系数的 $\ell=0$ 部分，梯度取 $r^1$ 系数的 $\ell=1$ 部分。分别只用背景场（$\varepsilon^0$ 阶）和加上一阶正则场计算 $T$ 的展开。
- 定义 $T\equiv\dfrac{e/\mu}{-\partial\sqrt{H^{\rm R}}/\partial\Phi^{\rm R}}-1$。
- 输出：参数点 $(m_2,e_2,\ell)=(1,1.5,10)$（$e=1$）上，两种截断各自的 $T$ 展开到 $\varepsilon^2$ 的全部系数，零系数也由计算报告。

**A3（`naive`）**：二阶，朴素切分 [§6.3]。
- 规则：物体位于视界棒中点；检验体方程中用面积质量 $\mu$；$H$、$\Phi$ 二阶展开中所有光滑部分（$r^0$ 的 $\ell=0$、$r^1$ 的 $\ell=1$）都归入正则场。
- 输出：含二阶正则场时 $T$ 到 $\varepsilon^2$ 的全部系数，将二阶系数记作 $\Delta$，在 $m_2=e=1$、$e_2=1.5$、$R=11$；另求 $\Delta$ 在 $e_2\to m_2$（$R=11$）时的首个非零渐近项。若极限存在，另报极限值。

**A4（`psi`）**：二阶，$\psi$ 切分 [§6.3]。
- 把 A3 的第三条规则换成：在变量 $\psi_1=1/\sqrt H$、$\psi_2=\Phi/\sqrt H$ 上取光滑部分归入正则场，再由它们还原 $H^{\rm R}$、$\Phi^{\rm R}$。其余规则不变。
- 输出：$T$ 到 $\varepsilon^2$ 的全部系数，将二阶系数记作 $\Delta'$，在 $m_2=e=1$、$e_2=1.5$、$R=11$；以及 $R=11$ 时 $\Delta'$ 随 $e_2-m_2\to0$ 的首个非零幂次和系数。

---

## 3. B 部分：近区计算

### 3.1 共同约定 [§3.1–3.2]

近区坐标 $\bar t=(t-t_0)/\lambda$、$\bar x^i=x^i/\lambda$，近区背景为 RN（质量 $M$、电荷 $q$，各向同性半径 $\bar r$）。$\ell=1$ 电宇称的度规与势按 $X_{00}=X^A\!\cdot n$，$X_{i0}=X^B\!\cdot n\,n_i+X^C_i$，$X_{ij}=X^D\!\cdot n\,n_in_j+X^E_{(i}n_{j)}+X^F\!\cdot n\,\delta_{ij}$，$V_0=V^0\!\cdot n$，$V_i=V^B\!\cdot n\,n_i+V^C_i$ 展开。

### 3.2 任务

**B1（`bgX`）**：一般电真空中只含背景的二阶项 [§5.5、附录 B.4]。
- 背景：静态、轴对称、纯电，电场沿 $z$ 轴。背景在 Fermi（径向）坐标中保留到 $r^2$ 阶的数据（场梯度与曲率）为符号。
- 近区按完整的非线性 Einstein–Maxwell 方程展开到第三阶，RN 背景展开到 $\varepsilon^3$，每阶取最一般的轴对称拟设。第三阶投影到 $\ell=1$。
- 一阶远区场的规范取 $h_E=h_F=0$（`eq:ck15` 的约定：$h_E$、$h_F$ 是一阶远区场 $h_{ij}$ 中 $\ell=1$ 的 $r^2$ 项）。
- 输出：$X\equiv6(Ma_2-qE^{\rm eff}_2)$ 中只含背景数据的部分，写成背景数据的线性组合，每项系数是 $M$、$q$ 的有理函数。另输出：含 $a_2$ 的条件在全部 12 个三阶轴对称规范生成元下是否不变（逐个生成元给出变化量）。

**B2（`mpX`）**：Majumdar–Papapetrou 检验 [附录 B.4]。
- 背景：单位质量与电荷的极端 RN。读出在各向同性坐标中距其中心 $L$ 的静止观测者的 Fermi 坐标局部数据。小物体也极端，$q=M$。
- 沿用 B1 的 Fermi 径向坐标和所选的低阶场规范，把该规范代表下的光滑局部项归入正则场。逐一说明低阶自由参数的选取和 $X$ 的定义。若这些条件仍不足以唯一确定 $X$，报告规范依赖，不自行固定数值。
- 输出：$L=3,5,9$ 时 $X/M^3$ 的精确有理数。

**B3（`l0mass`）**：近区二阶 $\ell=0$ 响应 [附录 B.5、B.2]。
- 一阶场：RN 在均匀外电场（幅度取 1）与相应加速度中的静态 $\ell=1$ 响应。规范：在未来视界正则（在正则坐标中检验场和可观测量，不预设系数的因子分解），大距离取标准近区形式 $H_0\to-2ar$、$a_t\to Er$，$H_2$、$K$、$h_1$ 不增长。
- 二阶 $\ell=0$：$g_{tt}\supset f\,P(r)$，$g_{rr}\supset R(r)/f$，$\delta A_t\supset b(r)$，角向度规取面积规范，固定视界面积与电荷。投影：$tt$、$rr$ 方程与 Maxwell 时间分量取角平均，角向方程取迹 $(E_{\theta\theta}+E_{\phi\phi}/\sin^2\theta)/2$ 的角平均。
- 输出：$M=1$ 时，$q/M=1/4,1/2,3/4,1$ 四种情形下，大距离处准局域质量（常 $r$ 球面的 Hawking 质量，及角平均的 Misner–Sharp 质量）的常数项，并核对两者是否相同。

**B4（`Gcorr`）**：Gralla (2012) 的系数 [附录 C.2]。记 $\mathcal E_{nn}=\mathcal E_{ij}n^in^j$，$\mathcal B_{(n)i}=\epsilon_{ijk}n^j\mathcal B^k{}_ln^l$，背景 Schwarzschild（质量 $M$）。
- (i) 近区二阶 $\ell=2$ 潮汐解，Regge–Wheeler 规范、各向同性坐标：求 $\bar g^{(2)}_{00}$、$\bar g^{(2)}_{ij}$ 中 $\mathcal E_{ij}$ 部分到 $M^2$ 阶的系数（$M^0$、$M^1$ 项的归一化按 $\bar g^{(2)}_{00}\supset-\mathcal E_{nn}\bar r^2$）。
- (ii) 最一般的静态 $\ell=2$ 形式 $(a_{00})=c\,M^2\mathcal E_{nn}$，$(a_{i0})=d\,M^2\mathcal B_{(n)i}$，$(a_{ij})=M^2[e\,\delta_{ij}\mathcal E_{nn}+f\,n_in_j\mathcal E_{nn}+g\,\mathcal E_{ij}+k\,n_{(i}\mathcal E_{j)l}n^l]$ 作为 Schwarzschild 上的 $M^2\bar r^0$ 项：求线性化真空方程对 $c,d,e,f,g,k$ 的全部约束。
- (iii) 从 (i) 的 Regge--Wheeler 解及各向同性 Schwarzschild 单极项出发，独立求取将一阶远区场变到 Lorenz 型 P 规范的平滑规范矢量。背景在 RWZ 坐标中的电型潮汐项取 $g_{00}=-1-\mathcal E_{ij}x^ix^j+O(r^3)$、$g_{ij}=(1-\mathcal E_{kl}x^kx^l)\delta_{ij}+O(r^3)$。采用 $h^{\rm P}=h^{\rm RW}-\mathcal L_vg$，要求 $\nabla^a(h^{\rm P}_{ab}-\tfrac12g_{ab}g^{cd}h^{\rm P}_{cd})=O(r^2)$，并保持质量中心。允许所有与阶数和量纲相容的平滑矢量，不预设其系数；报告 $v_i$ 的首项及直接代回 Lorenz 条件的残差。与文献印出式的比较留给比对方。[Gralla (2012) §III.A，式 (28)–(30)]

---

## 4. 交付格式

`results.json`：

```json
{
  "A1": {"points": [{"m2":1,"e":1,"e2":1.5,"ell":10,"B0":"...","B1":"...","B2":"..."}, ...],
         "mp_asymptotic": [{"R":11,"exponent":"...","coefficient":"...","method":"...","error":"..."}, "..."]},
  "A2": {"background_coefficients":"...", "through_first_order_coefficients":"..."},
  "A3": {"Delta":"...", "near_extremal_asymptotic":"...", "limit_if_exists":"..."},
  "A4": {"Delta_prime":"...", "exponent_near_MP":"..."},
  "B1": {"X_background_only":"...", "gauge_variations":["...", "... (12 items)"]},
  "B2": {"X_over_M3": {"3":"...","5":"...","9":"..."}},
  "B3": {"const_term": {"1/4":"...","1/2":"...","3/4":"...","1":"..."}, "hawking_vs_ms": "..."},
  "B4": {"tidal_g00_coeffs":"...", "tidal_gij_coeffs":"...", "a22_constraints":"...", "gauge_vector":"..."}
}
```

数值写成字符串（至少 30 位有效数字），精确结果写成有理数或有理函数的字符串。`notes` 写明每一步的方法、所作选择与不确定之处。
