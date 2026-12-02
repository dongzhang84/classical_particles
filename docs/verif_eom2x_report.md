# 复查请求：二阶运动方程的显式形式（§5.3，式 (43)–(47)）

2026-12-01，Claude Code 起草，供 Codex 独立复查。提交：`690fced`。

## 1. 改了什么

正文原来只用 (42) 一句话陈述二阶运动：二阶运动等于检验体在正则场 $(h^{\rm R},j^{\rm R};a^{\rm R},b^{\rm R})$ 中的二阶微扰 Lorentz 力方程。现在在 (42) 之后加入显式形式，中英两版都改了（`paper/paper_cn.tex`、`paper/paper_en.tex`，§5.3）。

- **(43)** `eq:LP`：一阶偏离算子与一阶扰动力。
  $$\mathcal L_i[Z]=-R_{0i0j}Z^j+\tfrac qM\big(Z^k\partial_kF_{i0}+F_{ij}\dot Z^j\big),\qquad
  \mathcal P_i[h,f]=\tfrac qMf_{i0}-\tfrac12a_ih_{00}-h_{i0,0}+\tfrac12h_{00,i}.$$
  一阶方程 (38) 写成 $\ddot Z^{(1)}_i=\mathcal L_i[Z^{(1)}]+\mathcal P_i[h^{\rm R},f^{\rm R}]$。
- **(44)** `eq:eom2x`：$\ddot Z^{(2)}_i=\mathcal L_i[Z^{(2)}]+\mathcal P_i[j^{\rm R},k^{\rm R}]+N^{ZZ}_i+N^{Zh}_i+N^{hh}_i$。
- **(45)** `eq:NZZ`（只含位移，$Z\equiv Z^{(1)}$）：
  $$\begin{aligned}N^{ZZ}_i={}&2R_{0kij}Z^k\dot Z^j-\tfrac32T_{ijk}Z^jZ^k+\tfrac12a_iR_{0j0k}Z^jZ^k+\dot Z_i(\dot{\boldsymbol a}\cdot Z+\boldsymbol a\cdot\dot Z)-\tfrac12a_i|\dot Z|^2\\&+\tfrac qM\Big[\tfrac12Z^jZ^k\partial_j\partial_kF_{i0}+Z^k\dot Z^j\partial_kF_{ij}+(\boldsymbol a\cdot Z)\big(Z^k\partial_kF_{i0}+F_{ij}\dot Z^j\big)\Big],\end{aligned}$$
  其中 $g_{00}\supset-T_{jkl}x^jx^kx^l$（$T$ 对称）。
- **(46)** `eq:NZh`（位移与一阶场的交叉，$h\equiv h^{\rm R}$，$f\equiv f^{\rm R}$）：
  $$\begin{aligned}N^{Zh}_i={}&Z^j\partial_j\Big(\tfrac qMf_{i0}+\tfrac12h_{00,i}-h_{i0,0}\Big)+\tfrac qMf_{ij}\dot Z^j-\dot Z^j\big(h_{0i,j}-h_{0j,i}+h_{ij,0}\big)-\tfrac12\dot Z_ih_{00,0}\\&-h_{ik}\mathcal L_k[Z]-\tfrac12h_{00}\tfrac qM\big(Z^k\partial_kF_{i0}+F_{ij}\dot Z^j\big)\\&+\tfrac12a_i(\boldsymbol a\cdot Z)h_{00}-\tfrac12a_iZ^jh_{00,j}+(\dot{\boldsymbol a}\cdot Z+\boldsymbol a\cdot\dot Z)h_{0i}-a_i\dot Z^jh_{0j}+\tfrac qM(\boldsymbol a\cdot Z)f_{i0}.\end{aligned}$$
- **(47)** `eq:Nhh`（一阶场的二次项）：
  $$N^{hh}_i=-h_{ik}\mathcal P_k[h,f]-\tfrac12h_{0i}h_{00,0}-\tfrac18a_ih_{00}^2-\tfrac q{2M}h_{00}f_{i0}.$$

正文还写了各组项的来源、空间度规曲率修正的相消，以及两个检验。

## 2. 推导方法

脚本在 `derivations/p1/code/`：

| 文件 | 作用 |
|---|---|
| `eom2_explicit_derive.py` | 用 SymPy 在加速 Fermi 坐标中展开带电检验体的 Lorentz 力方程（以坐标时为参数）：$\ddot x^i=-\Gamma^i_{\alpha\beta}\dot x^\alpha\dot x^\beta+\Gamma^0_{\alpha\beta}\dot x^\alpha\dot x^\beta\dot x^i+\tfrac qM\sqrt{-G_{\alpha\beta}\dot x^\alpha\dot x^\beta}\,\big(F^i{}_\nu\dot x^\nu-F^0{}_\nu\dot x^\nu\dot x^i\big)$，度规 $G=g+\lambda h+\lambda^2j$，场强 $F+\lambda f+\lambda^2k$，$x^i=\lambda Z^{(1)i}+\lambda^2Z^{(2)i}$，取 $\lambda^2$ 的系数。约 50 分钟。 |
| `eom2_explicit_reduce.py` | 用 $M\boldsymbol a=q\boldsymbol E$、$M\dot{\boldsymbol a}=q\dot{\boldsymbol E}$ 化简，检查 $\lambda^0$、$\lambda^1$ 阶。 |
| `eom2_explicit_verify.py` | 把 (43)–(47) 写成代码，与三个分量逐项比较；对 $R_{0jik}$ 施加反对称与循环恒等式后，差为零。 |

脚本所用的输入如下：
- **背景度规**：取 `eq:fermiacc`（到 $O(x^2)$），另在 $g_{00}$ 中加一般的三阶项。$g_{0i}$、$g_{ij}$ 的三阶项不影响 $\lambda^2$ 的结果。
- **背景系数**：$\boldsymbol a$、$\boldsymbol E$、$\boldsymbol B$、$R_{0i0j}$ 都取到对时间的一阶。
- **背景场强**：$F_{i0}$ 取到 $O(x^2)$，$F_{ij}$ 取到 $O(x)$。
- **一阶度规扰动 $h$**：取值、一阶导数，以及空间–空间、空间–时间的二阶导数。第一次推导漏了这些二阶导数，补上后重跑。
- **一阶场强 $f$、二阶场 $j$、$k$**：取值与一阶导数。
- **质量与电荷**：$M$、$q$ 是常数。

**已通过的检查**
- $\lambda^0$ 阶给出 $a_i-\tfrac qME_i$。
- $\lambda^1$ 阶精确给出 (38)。
- $\lambda^2$ 阶与 (44)–(47) 逐项一致。

## 3. 请 Codex 复查

请按重要性列出问题。

1. **公式本身**：请独立推导，或独立复算。至少核对以下几处：
   - 引力磁项的系数和指标顺序：$2R_{0kij}Z^k\dot Z^j$；
   - $T_{ijk}$ 项的系数 $-\tfrac32$，以及 $T$ 的归一化（$g_{00}\supset-T_{jkl}x^jx^kx^l$）；
   - 含速度的项：$\dot Z_i(\dot{\boldsymbol a}\cdot Z+\boldsymbol a\cdot\dot Z)-\tfrac12a_i|\dot Z|^2$；
   - $N^{Zh}$ 中的 $-\dot Z^j(h_{0i,j}-h_{0j,i}+h_{ij,0})$；
   - $N^{hh}$ 的四项。
2. **背景输入是否完整**：
   - 是否确实不需要 $g_{0i}$、$g_{ij}$ 的三阶项，以及 $F_{ij}$ 的二阶项；
   - 时间导数是否只需要一阶（结果里出现的只有 $\dot{\boldsymbol a}$，$\dot{\boldsymbol B}$、$\dot R$ 都消失了）。
3. **与文献对照**：
   - 取 $q=0$ 且真空背景（$\boldsymbol a=0$）时，$N^{ZZ}$、$N^{Zh}$、$N^{hh}$ 应与 Gralla 2012 的二阶微扰测地线方程一致，Pound 等人的二阶运动方程也可作参照。请核对。
   - 取 $h=0$、度规平直时，应退化为平直时空中 Lorentz 力方程在 $\boldsymbol F$ 附近的二阶偏离方程。
4. **$T_{ijk}$ 的说明**：正文写的是“由曲率的梯度和加速度给出”，没有给出具体组合。请判断这样写是否足够，还是应当写出三阶 Fermi 系数的显式形式。
5. **P 规范检验的表述**：正文说在 P 规范中 $Z=0$、$h^{\rm H}(\gamma)=0$，所以 $N$ 三项全为零，(44) 在 $Z^{(2)}=0$ 时化为 $\mathcal P_i[j^{\rm H},k^{\rm H}]=0$，“这正是下一小节由近区计算检验的前提”。请核对这与 (49) $M\boldsymbol a_2=q\,e_2-MD^C_2$ 的对应关系是否成立，包括 $a^{\rm H}$ 在 $\gamma$ 上为纯规范这一点。
6. **排版与中英对应**：
   - 两版的 (43)–(47) 是否一致，正文说明是否对应；
   - 编译有无 Overfull 或未定义引用；
   - 新增的中文段落里有没有分号。
7. **连带修改**：(42) 之后的式号整体后移五位。请检查论文、附录 D、依赖图 `docs/verif_blueprint.md`、图 4，以及 Lean 注释中引用的式号是否都已正确（Lean 中写死的“式 (45)”已改为 `eq:ck2C`）。
8. **依赖图节点 `eom2x`**：现为 🟡（只经我们的 SymPy），“能否进 Lean”一栏标为“原则上可以，待做”。请判断这个分类是否合适。
