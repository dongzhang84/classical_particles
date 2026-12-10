# 盲重算规格：第五轮（`bgX`、`mpX`）

本文件交给盲算方。它只写定义、约定、拟设、求解程序和交付格式，不含任何计算结果。起草：2026-12-02，待审查有无泄露。

每条约定后面的方括号注明它在本项目程序或论文英文版中的出处（`文件:行号` 指 `derivations/p1/code/` 下的程序，`paper_en.tex` 指 `papers/charged_bh_motion/paper_en.tex`），供审查时对照。交给盲算方的版本删去方括号和本段。

对应依赖图节点：B1 `bgX`，B2 `mpX`。第四轮规格（`docs/charged_bh_motion/verification/blind/verif_blind4_spec.md` 的 B1、B2）缺三阶 Fermi 数据、完整拟设、12 个规范生成元与低阶规范代表，本规格补齐。

---

## 0. 工作规则

1. 在仓库外新建一个工作目录（例如 `/tmp/cp_blind5/`），只在其中读写。不得读取 `~/Projects/` 下的任何文件，不得联网查论文、讲义或现成系数。
2. 用 Maxima（`ctensor` 或自写张量程序均可），全程精确有理数与有理函数，不用浮点数。曲率与 Maxwell 方程必须从度规分量和势出发计算。
3. 规格中没有说清的约定，不要猜：在 `notes` 中写明你的选择及理由。规格中写有“若……则报告”的地方，照做，不要自行修补。
4. 交付：`results.json`（第 7 节）、全部源文件、运行日志、`notes`。分步保存，每一阶的解单独存盘。

---

## 1. 约定

1. 号差 $(-,+,+,+)$，$G=c=1$，高斯单位。[paper_en.tex: §2.1]
2. 场方程 $R_{ab}-8\pi T_{ab}=0$，$4\pi T_{ab}=F_{ac}F_b{}^c-\tfrac14 g_{ab}F_{cd}F^{cd}$；$\nabla_bF^{ab}=0$。$F_{ab}=\partial_aA_b-\partial_bA_a$。[paper_en.tex: §2.1；trunc.py:149–150]
3. 曲率：$\Gamma^a{}_{bc}=\tfrac12g^{ad}(\partial_bg_{dc}+\partial_cg_{db}-\partial_dg_{bc})$，
   $R_{bc}=\partial_a\Gamma^a{}_{bc}-\partial_c\Gamma^a{}_{ba}+\Gamma^a{}_{ad}\Gamma^d{}_{bc}-\Gamma^a{}_{cd}\Gamma^d{}_{ba}$（单位球面上 Ricci 为正）。[trunc.py:118–146]
4. 求解时使用的残差（下标位置照此）：
   $$\mathcal E_{ab}=R_{ab}-2F_{ac}F_b{}^c+\tfrac12g_{ab}F_{cd}F^{cd},\qquad \mathcal M^a=\partial_b\big(\sqrt{-g}\,g^{ac}g^{bd}F_{cd}\big).$$
   $\mathcal E_{ab}=0$ 与第 2 条等价。[trunc.py:153–174]
5. 自检：用你的程序验证第 2.2 节的 RN 背景在每个 $\varepsilon$ 阶都使 $\mathcal E_{ab}$、$\mathcal M^a$ 为零。这一步同时检查曲率符号与 $F$ 的号向，结果写入 `notes`。

---

## 2. 近区记号与簿记

### 2.1 坐标与对称性

1. 近区坐标 $(t,x,y,z)$（即 $\bar t,\bar x^i$，下文省去横线），$R\equiv\sqrt{x^2+y^2+z^2}$，$n_i=x_i/R$，$\hat z=(0,0,1)$。[trunc.py:8–9、14–16、55–58；ckpt15_l1.py:31]
2. 所有场与 $t$ 无关（静态）。[ckpt2_axi.py:1–5]
3. 第 3、5 节（一般轴对称拟设）中只有 T 偶分量：$h_{00}$、$h_{ij}$、$A_0$；$h_{0i}=A_i=0$。[ckpt2_axi.py:4、83–93]
4. 轴对称（绕 $z$ 轴）：标量是 $(z,R)$ 的函数；对称张量写成
   $$h_{ij}=\delta_{ij}S_1+x_ix_j\,S_2+(x_i\hat z_j+\hat z_ix_j)\,S_3+\hat z_i\hat z_j\,S_4 ,$$
   $S_1,\dots,S_4$ 是 $(z,R)$ 的标量。[ckpt2_axi.py:5–6、85–88]
5. 不使用 $\log R$ 项。[ckpt2_axi.py:32、296（`--log` 未开）]

### 2.2 RN 背景（近区零阶）

各向同性坐标，质量 $M$、电荷 $q$：记 $u=M/(2R)$，$w=q/(2R)$，$B=(1+u)^2-w^2$，
$$g^{\rm RN}_{00}=-\Big(\frac{1-u^2+w^2}{B}\Big)^2,\qquad g^{\rm RN}_{ij}=B^2\delta_{ij},\qquad A^{\rm RN}_0=-\frac{q}{R\,B},\qquad g^{\rm RN}_{0i}=A^{\rm RN}_i=0 .$$
把 $M\to\varepsilon M$、$q\to\varepsilon q$ 代入后对 $\varepsilon$ 展开，$\varepsilon^k$ 的系数称为 RN 的 slot $k$ 部分（例如 slot 0 为 $\eta_{ab}$，$A_0$ 无 slot 0 部分）。保留 $k=0,1,2,3$。[ckpt2_axi.py:45–53]

### 2.3 阶、slot 与长度幂

1. 近区阶 $m$（标记 $\lambda^m$）：RN 为 $m=0$；第 $m$ 阶的场写作 $\sum_{k=0}^{3}\varepsilon^k\,(h^{(m,k)},A^{(m,k)})$。slot $k$ 计 $(M,q)$ 的幂（包括远区数据所带的幂），slot 0 是背景在物体处的 Taylor 项。[ckpt2_axi.py:7–8；ckpt15_l1.py:10–13]
2. 全场：$g_{ab}=g^{\rm RN}_{ab}(\varepsilon)+\sum_{m\ge1}\lambda^m\sum_k\varepsilon^kh^{(m,k)}_{ab}$，$A_a$ 同理。$\lambda$、$\varepsilon$ 是形式标记：已解出的系数中出现的 $M,q$ 不再乘 $\varepsilon$。[ckpt2_axi.py:170–184；trunc.py:3–6]
3. **长度幂规则**：阶 $m$、slot $k$ 的项对 $(x,y,z,R)$ 整体是 $P=m-k$ 次齐次的。[ckpt2_axi.py:7–8、74]
4. **标量拟设**：幂为 $P$ 的轴对称标量写成
   $$s(z,R)=\sum_{a=0}^{L_m}c_a\,z^aR^{P-a},$$
   $L_1=4$，$L_2=6$，$L_3=8$（$m$ 为阶数）。[ckpt2_axi.py:28–29、56–65]
5. **slot 0 的光滑规则**：$k=0$ 时只保留 $P-a\ge0$ 且 $P-a$ 为偶数的项（即 $z$ 与 $R^2$ 的多项式）。$k\ge1$ 时 $a=0,\dots,L_m$ 全部保留。[ckpt2_axi.py:60–61、75]
6. 阶 $m$、slot $k$ 的一般拟设：$h_{00}$、$A_0$、$S_1$、$S_4$ 取幂 $P$，$S_2$ 取幂 $P-2$，$S_3$ 取幂 $P-1$（于是 $h_{ij}$ 整体为 $P$ 次），各自用上面的标量拟设。[ckpt2_axi.py:71–93]
7. **系数命名**（交付时照用）：`ho{m}s{k}_{a}` 是阶 $m$、slot $k$ 的 $h_{00}$ 中 $z^aR^{P-a}$ 的系数（例如 `ho2s0_2`）；同理 `Ao{m}s{k}_{a}`（$A_0$），`S1o{m}s{k}_{a}`、`S2o…`、`S3o…`、`S4o…`（$S_2$ 中是 $z^aR^{P-2-a}$ 的系数，$S_3$ 中是 $z^aR^{P-1-a}$ 的系数）。[ckpt2_axi.py:62、76–82]

### 2.4 方程的提取

1. 在阶 $m$：把已解出的低阶场、本阶拟设与 RN 背景代入，计算 $\mathcal E_{ab}$、$\mathcal M^a$，取 $\lambda^m\varepsilon^N$ 的系数，$N=0,1,2,3$。所有中间量（逆度规、$\sqrt{-g}$、乘积）可截断到 $\lambda^m$、$\varepsilon^3$：slot 非负且相加，故截断不影响 $N\le3$ 的系数。$\lambda^m$ 的系数包含低阶场之间的全部非线性乘积。[ckpt2_axi.py:170–184、306；trunc.py:21–31、78–115]
2. 第 3、5 节的方程：要求上述系数作为 $(x,y,z)$ 的函数恒为零（程序的做法是取 $y=0$、用 $x^2=R^2-z^2$ 化简后取各单项式系数；对轴对称量这与恒为零等价，你可以用任何等价方式）。[ckpt2_axi.py:155–167]
3. 第 4 节的方程：投影到 $\ell=1$（见 4.3）。

### 2.5 线性求解的约定（决定低阶规范代表）

每一阶的方程对未知系数是线性的（系数在有理函数域 $\mathbb Q(M,q,E,\dots)$ 中，$\dots$ 是保留为符号的低阶参数）。按以下程序求解：[ckpt2_axi.py:229–256；ckpt15_l1.py:114–138]

1. 把未知数排成规定顺序的列：先“响应列”，后“数据列”，最后是非齐次项列。对增广矩阵在上述有理函数域上做 Gauss–Jordan 消元得到简化行阶梯形（RREF；主元取每行最左的非零元，对有理函数一般性地判定非零）。给定列序，RREF 唯一；它只依赖方程组的解集，与方程的写法无关。
2. 主元落在响应列的行给出该响应的解；主元落在数据列的行是对数据的**条件**（这些行在全部响应列上为零）。不是主元的响应列称为**自由参数**。
3. 各阶对自由参数的处理在第 3 节逐条写明。

---

## 3. 低阶：一阶与二阶近区场

低阶有两个变体，只差一处背景坐标条件：

- **变体 R（径向，Fermi）**：每阶 slot 0 的 $h_{ij}$ 满足 $x^jh^{(m,0)}_{ij}=0$。用于第 4 节（$X$）和第 6 节（MP）。[ckpt2_axi.py:33、284–285；对应运行 `ckpt2_axi.py --light --radial`]
- **变体 N（不加坐标条件）**：用于第 5 节（规范检验）。[ck2iii_gauge.py:13–21；对应运行 `ckpt2_axi.py --light`]

### 3.1 一阶（$m=1$）

1. slot 0（背景数据，不另设拟设）：$h^{(1,0)}_{00}=-2a\,z$，$A^{(1,0)}_0=E\,z$，$h^{(1,0)}_{ij}=0$。$a$、$E$ 为符号。[ckpt2_axi.py:10、265–269、281–282]
2. slot $k=1,2,3$：一般拟设（2.3 第 6 条，$P=1-k$，$a\le4$）。[ckpt2_axi.py:280–302]
3. 列序：响应列按 slot 3、slot 2、slot 1 的顺序；每个 slot 内依次为 $h_{00}$（$a=0..4$）、$A_0$（$a=0..4$）、$S_1$、$S_2$、$S_3$、$S_4$（各 $a=0..4$）。数据列为 $[a,E]$。[ckpt2_axi.py:302–304、315、328]
4. 预期得到对数据的条件。若恰为一条，把它解成 $a$ 关于 $E$ 的表达式并代入整个一阶解；若不止一条或没有，报告。[ckpt2_axi.py:330–337]
5. 全部自由参数置零（P 规范：不加一阶的单极、偶极衰减模）。[ckpt2_axi.py:300、352–353]
6. 变体 R 与 N 在一阶相同（slot 0 的 $h_{ij}$ 已为零）。

### 3.2 二阶（$m=2$）

1. slot 0：一般光滑拟设（$P=2$）。在命名约定下 slot 0 的未知数为 `ho2s0_0, ho2s0_2, Ao2s0_0, Ao2s0_2, S1o2s0_0, S1o2s0_2, S2o2s0_0, S3o2s0_1, S4o2s0_0, S4o2s0_2`。它们是背景在 $r^2$ 阶的 Taylor 数据（场梯度与曲率）。[ckpt2_axi.py:56–65、283]
2. slot $k=1,2,3$：一般拟设（$P=2-k$，$a\le6$）。
3. 变体 R：另加 $x^jh^{(2,0)}_{ij}=0$ 的三个分量（对 slot 0 系数的线性方程）。[ckpt2_axi.py:284–285、308]
4. 列序：响应列为 slot 3、slot 2、slot 1（每个 slot 内次序同 3.1 第 3 条，$a=0..6$），其后是 slot 0 的十个未知数（按第 1 条所列次序），没有数据列。[ckpt2_axi.py:302–304、315、328]
5. 若出现对数据的条件，报告。
6. 自由参数的处理（`--light`）：slot 0 的自由参数保留为符号（背景数据）；slot $\ge1$ 的自由参数全部置零，只有 `Ao2s1_1`（$A_0$ 中 slot 1 的 $z$ 系数，即一阶远区均匀场 $f$）若是自由参数则保留为符号。[ckpt2_axi.py:358–362、366–367]
7. 把结果代回，得到二阶场；slot 0 的主元未知数用 slot 0 的自由参数表示。记录两个变体各自的 slot 0 自由参数名单。

---

## 4. 三阶（结构化 $\ell=1$ 拟设）与 $X$（B1 主体）

### 4.1 低阶输入

用变体 R 的一阶、二阶解，并令 `Ao2s1_1` $=0$（只保留背景数据）。[ck2iii_struct.py:3–5、20–23]

### 4.2 三阶拟设

对每个 slot $k=0,1,2,3$，取幂 $p=3-k$，引入 12 个沿 $z$ 轴的矢量 $U^{X}=(0,0,u^X_k)$，$X\in\{h00,hB,hC,hM,hD,hE,hF,hMij,a0,aB,aC,aM\}$（未知数命名为 `{X}k{k}`，如 `hEk1`）。三阶场为（$n=x/R$，$\times$ 为叉积，$\cdot$ 为点积）：[ck2iii_struct.py:25–34；ckpt15_l1.py:37–53]
$$h_{00}=(U^{h00}\!\cdot n)R^p,$$
$$h_{0i}=h_{i0}=\big[(U^{hB}\!\cdot n)\,n_i+U^{hC}_i+(U^{hM}\times n)_i\big]R^p,$$
$$h_{ij}=\Big[(U^{hD}\!\cdot n)\,n_in_j+\tfrac12\big(U^{hE}_in_j+U^{hE}_jn_i\big)+(U^{hF}\!\cdot n)\,\delta_{ij}+\tfrac12\big(n_iw_j+n_jw_i\big)\Big]R^p,\quad w=U^{hMij}\times n,$$
$$A_0=(U^{a0}\!\cdot n)R^p,\qquad A_i=\big[(U^{aB}\!\cdot n)\,n_i+U^{aC}_i+(U^{aM}\times n)_i\big]R^p .$$
slot 2 的 $U^{h00}$、$U^{a0}$ 不设新未知数，而取
$$U^{h00}_{k=2}=(0,0,-2a_2),\qquad U^{a0}_{k=2}=(0,0,e_2),$$
即 slot 2 有 $h_{00}\supset-2a_2z$、$A_0\supset e_2z$。$a_2$、$e_2$ 是二阶加速度与二阶均匀场（程序中的符号为 `A2`、`F2`）。三阶只加这一 $\ell=1$ 结构，不加其他 $\ell$。[ck2iii_struct.py:27–31；ck2nz.py:153–161]

### 4.3 方程：投影到 $\ell=1$

对每个 $N=0,1,2,3$，取 $\mathcal E_{ab}$、$\mathcal M^a$ 中 $\lambda^3\varepsilon^N$ 的系数（2.4 第 1 条，截断 $\varepsilon^3$），代 $x=Rn$，对出现的每个 $R$ 的幂 $R^p$ 取系数（$n$ 的多项式），再在单位球面上作下列 $\ell=1$ 投影（$\langle\cdot\rangle$ 为单位球面平均），每个分量都令其为零：[ck2iii_struct.py:43–45；ck2nz.py:94–138；trunc.py:185–239]

- 标量（$\mathcal E_{00}$、$\mathcal M^0$）：$3\langle s\,n_k\rangle$。
- 矢量 $V_i$（$\mathcal E_{0i}$、$\mathcal M^i$）：电型 $V_i=(P\cdot n)n_i+C_i$ 的 $P=\tfrac32\big(3\langle(V\cdot n)n\rangle-\langle V\rangle\big)$、$C=\langle V\rangle-P/3$；磁型 $W=\tfrac32\langle n\times V\rangle$。
- 对称张量 $T_{ij}$（$\mathcal E_{ij}$）：记 $T_{nn}=n_in_jT_{ij}$，$F=\tfrac32\big(\langle T_{kk}\,n\rangle-\langle T_{nn}\,n\rangle\big)$，$E_k=3\big(\langle T_{kj}n_j\rangle-\langle T_{nn}\,n_k\rangle\big)$，$D=3\langle T_{nn}\,n\rangle-E-F$；磁型 $2\cdot\tfrac32\langle n\times(n\cdot T)\rangle$，$(n\cdot T)_j=n_iT_{ij}$。

任何与此等价的、完整的 $\ell=1$ 投影都给出相同的解集。

### 4.4 slot 0 的径向条件

三阶 slot 0（背景的 $r^3$ 项）另加
$$u^{hE}_0=0,\qquad u^{hD}_0+u^{hF}_0=0,$$
即 $x^jh^{(3,0)}_{ij}=0$ 的极性部分（程序未对磁型的 `hMijk0` 加条件）。[ck2iii_struct.py:46–47]

### 4.5 消元与条件

数据列：slot 1 的 12 个系数（按 4.2 所列名称次序：`h00k1, hBk1, hCk1, hMk1, hDk1, hEk1, hFk1, hMijk1, a0k1, aBk1, aCk1, aMk1`），然后 `F2`（$e_2$），最后 `A2`（$a_2$）。响应列：slot 3、slot 2（除 $a_2,e_2$ 外）、slot 0 的全部系数。按 2.5 求 RREF，记下全部条件（数据列上的关系，系数为 $M,q,E$ 与二阶 slot 0 背景参数的有理函数）。[ck2iii_struct.py:55–61]

### 4.6 $X$ 的定义

规范条件（检查点 1.5 的约定）：slot 1 的 $h_{ij}$ 中 $r^2$ 阶 $\ell=1$ 的 $E$、$F$ 结构为零，
$$h_E\equiv u^{hE}_1=0,\qquad h_F\equiv u^{hF}_1=0 .$$
[ck2iii_Xmp.py:9–10；ck2iii_X.py:1–3、13–17；paper_en.tex: app:ck2]

把 4.5 的全部条件与 $h_E=h_F=0$ 联立，消去其余 slot 1 系数（作响应列），以 $[e_2,a_2]$ 为数据列（$a_2$ 在最后）求 RREF，取含 $a_2$ 的那条关系解出 $a_2$，定义
$$X\equiv6\,(Ma_2-q\,e_2),$$
写成 $E$ 与二阶 slot 0 背景参数（变体 R 的自由参数名单）的多项式，系数为 $M,q$ 的有理函数。因已令 `Ao2s1_1` $=0$，这就是 $X$ 中只含背景的部分。若 $a_2$ 的关系中仍有未消去的 slot 1 系数，或含 $a_2$ 的关系不止一条，报告，不自行固定。[ck2iii_Xmp.py:5–11；paper_en.tex: sec:second-ev、app:ck2]

另外交出“未加 $h_E=h_F=0$ 时”的 $a_2$ 关系（即 4.5 中所有含 `A2` 的条件，按 4.5 的列序写出），供比对。

---

## 5. 三阶（一般轴对称拟设）与 12 个规范生成元（B1 规范检验）

### 5.1 三阶求解

1. 低阶：变体 N 的一阶、二阶解；二阶 slot 0 的自由参数与 `Ao2s1_1`（若为自由参数）都保留为符号（作系数，不作列）。[ck2iii_gauge.py:13–21；ckpt2_axi.py:318–324]
2. 三阶拟设：slot $k=0,1,2,3$ 的一般拟设（2.3 第 6 条，$P=3-k$，$a\le8$；slot 0 用光滑规则，即 `ho3s0_1, ho3s0_3, Ao3s0_1, Ao3s0_3, S1o3s0_1, S1o3s0_3, S2o3s0_1, S3o3s0_0, S3o3s0_2, S4o3s0_1, S4o3s0_3`）。不加坐标条件。[ckpt2_axi.py:277–302]
3. 定义：$a_2$ 列为 `ho3s2_1`（slot 2 的 $h_{00}\supset$ `ho3s2_1`$\,z$，于是 $a_2=-$`ho3s2_1`$/2$），$e_2$ 列为 `Ao3s2_1`（$A_0\supset$ `Ao3s2_1`$\,z$）。[ckpt2_axi.py:318–319]
4. 方程：2.4 第 2 条（逐点恒为零，不投影）。
5. 列序：响应列 = slot 3（次序同 3.1 第 3 条，$a=0..8$）、slot 2（同，去掉 `ho3s2_1`、`Ao3s2_1`）、slot 0（按第 2 条所列次序）；数据列 = slot 1 的全部系数（次序同 3.1 第 3 条，$a=0..8$），然后 `Ao3s2_1`，最后 `ho3s2_1`。[ckpt2_axi.py:302–304、318–324、328]
6. 按 2.5 求 RREF，记下全部条件 $C_1,C_2,\dots$（按 RREF 行序，每行主元系数为 1）。标出哪些含 `ho3s2_1`。

### 5.2 规范生成元

12 个静态轴对称矢量（$\xi^0=0$），属近区三阶、slot 1（$\xi$ 的长度幂为 3）：[ck2iii_gauge.py:2–5、29–36]
$$\xi^i=x^i f(z,R)+\hat z^i g(z,R),$$
$$f_a:\ f=z^aR^{2-a},\ g=0\qquad(a=0,\dots,5);\qquad g_a:\ f=0,\ g=z^aR^{3-a}\qquad(a=0,\dots,5).$$
命名 `f0..f5`、`g0..g5`。

### 5.3 生成元对三阶系数的作用

在三阶只需对 RN 背景求 Lie 导数（作用在低阶近区场上的项属四阶以上）：[ck2iii_gauge.py:40–46]
$$\mathcal L_\xi g_{ab}=\xi^c\partial_cg_{ab}+g_{cb}\partial_a\xi^c+g_{ac}\partial_b\xi^c,\qquad \mathcal L_\xi A_b=\xi^c\partial_cA_b+A_c\partial_b\xi^c ,$$
$g$、$A$ 取 2.2 的 RN。三阶 slot $k$（$k=1,2,3$）的变化 $=\mathcal L_\xi$ 作用在 RN 的 slot $k-1$ 部分上（slot 1 的变化来自 $\eta$，即 $\partial_i\xi_j+\partial_j\xi_i$；slot 2、3 的变化来自 RN 的 slot 1、2 部分，包括 $A_0$）。把每个 slot 的变化按 2.3 第 6 条的一般拟设（$a\le8$）展开，读出每个三阶系数 $s$ 的平移 $\delta_\xi s$（符号约定：拟设系数 $=+\mathcal L_\xi$ 的对应系数）。若某个 slot 的变化不能用拟设表示，报告。[ck2iii_gauge.py:47–64]

### 5.4 不变性的含义

对每个条件 $C_i=\sum_sc_{is}\,s+c_{i0}=0$（$s$ 跑遍三阶系数，按 5.1 第 6 条的归一化），定义
$$\delta_\xi C_i=\sum_sc_{is}\,\delta_\xi s .$$
条件在 $\xi$ 下不变指 $\delta_\xi C_i$ 恒为零（作为 $M,q,E$ 与背景参数的有理函数）。对全部条件、全部 12 个生成元报告 $\delta_\xi C_i$（化简后的精确表达式，为零就写 `"0"`），并标出哪些条件含 $a_2$。[ck2iii_gauge.py:66–80]

另外报告每个生成元对 `ho3s2_1`、`Ao3s2_1` 和 slot 1 的 $\ell=1$ 系数的平移（完整的 `shifts` 字典）。

### 5.5 可选

在变体 R 下重做 5.1–5.4（三阶 slot 0 另加 $x^jh^{(3,0)}_{ij}=0$），作为补充。

---

## 6. MP 检验（B2）

### 6.1 背景

单位质量与电荷的极端 RN，各向同性坐标 $y^i$，中心在 $y=(0,0,L)$：[ck2iii_mp.py:1–4、11]
$$ds^2=-U^{-2}dt^2+U^2\delta_{ij}dy^idy^j,\qquad U(y)=1+\frac1{\sqrt{y_1^2+y_2^2+(y_3-L)^2}},\qquad A_t=+\frac1U .$$
$A_t$ 的号向对应背景电荷与 2.2 中 $A_0^{\rm RN}=-q/(RB)$ 同一约定下的 $+1$，与 $q>0$ 的物体同号。观测者静止于 $y=0$。记 $U_0=U(0)=1+1/L$。[ck2iii_mp.py:30–38]

### 6.2 Fermi（径向）坐标

1. 空间度规 $U^2\delta_{ij}$ 的 Christoffel 符号 $\Gamma^i{}_{jk}=\big(\delta_{ij}\partial_kU+\delta_{ik}\partial_jU-\delta_{jk}\partial_iU\big)/U$。[ck2iii_mp.py:14–18]
2. 以原点为中心的 Riemann 法坐标 $X^a$（$t=$常数的切片在静态时空中全测地，故即为静止观测者的 Fermi 坐标）：令 $v^i=X^i/U_0$，
   $$y^i(X)=v^i-\tfrac12\Gamma^i{}_{jk}(0)v^jv^k+\tfrac16\Big[-\partial_l\Gamma^i{}_{jk}(0)+2\,\Gamma^i{}_{mk}(0)\Gamma^m{}_{jl}(0)\Big]v^lv^jv^k .$$
   [ck2iii_mp.py:19–25]
3. Fermi 时间 $t=U_0\,t_F$。度规与势：
   $$g_{00}(X)=-\frac{U_0^2}{U(y(X))^2},\qquad A_0(X)=U_0\Big[\frac1{U(y(X))}-\frac1{U_0}\Big],\qquad g_{ab}(X)=U(y(X))^2\sum_i\frac{\partial y^i}{\partial X^a}\frac{\partial y^i}{\partial X^b}.$$
   都展开到 $X$ 的二次（含）。[ck2iii_mp.py:26–33、50–51]
4. 近区坐标取 $x=X^1$、$y=X^2$、$z=X^3$（$z$ 轴指向背景黑洞中心）。

### 6.3 读出局部数据

1. 一阶：$a=-\tfrac12\partial_{X^3}g_{00}(0)$，$E=\partial_{X^3}A_0(0)$，对应 3.1 第 1 条的 $h_{00}=-2az$、$A_0=Ez$。核对其他一阶系数为零。[ck2iii_mp.py:34–35]
2. 二阶：取 $g_{00}+1$、$A_0$、$g_{ab}-\delta_{ab}$ 的二次部分。轴对称下在 $X^2=0$ 平面上写 $h_{00}=c_RR^2+c_zz^2$、$A_0=d_RR^2+d_zz^2$（$R^2=x^2+z^2$），并把 $h_{ij}$ 拟合为 2.1 第 4 条的形式，其中 $S_1=s_{1R}R^2+s_{1z}z^2$，$S_2=s_2$，$S_3=s_3z$，$S_4=s_{4R}R^2+s_{4z}z^2$。核对 $x^jh_{ij}=0$。[ck2iii_mp.py:39–66]
3. 对应关系：`ho2s0_0`$=c_R$，`ho2s0_2`$=c_z$，`Ao2s0_0`$=d_R$，`Ao2s0_2`$=d_z$，`S1o2s0_0`$=s_{1R}$，`S1o2s0_2`$=s_{1z}$，`S2o2s0_0`$=s_2$，`S3o2s0_1`$=s_3$，`S4o2s0_0`$=s_{4R}$，`S4o2s0_2`$=s_{4z}$；`Ao2s1_1`$=0$。[ck2iii_Xmp.py:14；ck2iii_mpcheck.py:10–15]
4. 一致性检查：把变体 R 的二阶 slot 0 自由参数取 MP 值，算出其余 slot 0 系数，与 MP 数据逐项比较；并核对 $a$、$E$ 满足 3.1 第 4 条得到的一阶条件（取 $q=M$）。如有不符，报告，不要修改数据。[ck2iii_mpcheck.py:1–22]

### 6.4 $X$ 的值

把 $E$ 与变体 R 的二阶 slot 0 自由参数的 MP 值代入第 4.6 节的 $X$，令物体也极端，$q=M$。对 $L=3,5,9$ 报告 $X/M^3$ 的精确有理数；若 $X/M^3$ 不是与 $M$ 无关的常数，报告 $X$ 本身。[ck2iii_Xmp.py:12–16；paper_en.tex: app:ck2]

---

## 7. 交付格式

`results.json`：

```json
{
  "lower_orders": {
    "variant_R": {"order1_conditions": ["..."], "order2_conditions": ["..."],
                  "order2_free_slot0": ["..."], "order2_free_kept_slot1": ["..."]},
    "variant_N": {"order1_conditions": ["..."], "order2_conditions": ["..."],
                  "order2_free_slot0": ["..."], "order2_free_kept_slot1": ["..."]}
  },
  "bgX": {
    "struct_conditions": ["... (4.5, RREF rows in the stated column order)"],
    "a2_relation_before_gauge": ["..."],
    "X_background_only": "...",
    "X_monomial_coefficients": {"<monomial in E and slot-0 parameters>": "<rational function of M, q>"},
    "unresolved": "... (slot-1 coefficients left in the a2 relation, if any)",
    "gauge_check": {
      "condition_columns": ["... (5.1 item 5)"],
      "conditions": ["C_1", "C_2", "..."],
      "contains_a2": [true, false, "..."],
      "variations": {"f0": ["delta C_1", "delta C_2", "..."], "...": [], "g5": ["..."]},
      "shifts": {"f0": {"<coefficient>": "<shift>"}, "...": {}},
      "fit_failures": []
    }
  },
  "mpX": {
    "local_data": {"3": {"a": "...", "E": "...", "h00_quad": ["c_R", "c_z"], "A0_quad": ["d_R", "d_z"],
                         "hij_fit": {"s1R": "...", "s1z": "...", "s2": "...", "s3": "...", "s4R": "...", "s4z": "..."},
                         "radial_check": "..."},
                   "5": {}, "9": {}},
    "consistency": {"3": "...", "5": "...", "9": "..."},
    "X_over_M3": {"3": "...", "5": "...", "9": "..."}
  }
}
```

精确结果写成有理数或有理函数的字符串（Maxima 的线性输入格式即可）。`notes` 写明每一步的方法、所作选择与不确定之处，特别是：截断的实现方式、$\ell=1$ 投影的实现、RREF 的实现（主元判定）、每阶方程与未知数的个数、运行时间。
