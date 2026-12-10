# Lean 检验

[![Lean](https://github.com/dongzhang84/classical_particles/actions/workflows/lean.yml/badge.svg)](https://github.com/dongzhang84/classical_particles/actions/workflows/lean.yml)

用 Lean 4 + Mathlib 检验论文 *The Motion of a Small Charged Black Hole in Electrovacuum* 中的有限代数。计划见 [`../docs/charged_bh_motion/verification/verif_plan.md`](../docs/charged_bh_motion/verification/verif_plan.md)，结论依赖图见 [`../docs/charged_bh_motion/verification/verif_blueprint.md`](../docs/charged_bh_motion/verification/verif_blueprint.md)（开头一节“Lean 形式化的现状与限制”说明哪些能进 Lean、哪些不能）。

## 形式化了什么、没有形式化什么

**已在 Lean 中证明**：94 条定理，陈述全部在 `ChargedBH/Statement.lean`。按论文的节分组：

- **第 2 节（7 条）**：标度对称 `eq:scaling-sym`，在坐标 jet 层面证明联络、Ricci 张量、Einstein 张量、$4\pi T$ 在 $(g,A)\to(c^2g,cA)$ 下不变，$\nabla_bF^{ab}$ 乘 $c^{-3}$，故场方程逐点保持；`eq:scaled-comp` 的分量缩放；远近区阶次对应中 `eq:double-exp` 到 `eq:double-near` 的代入（有限截断）。
- **§3.2 `ℓ = 1` 电宇称结构的完备性（3 条）**：`harm_scalar`、`harm_vector`、`harm_tensor`：对常矢量 $V$ 线性、角向依赖为 $n$ 的三次以内多项式、系数张量在无穷小转动下不变的标量、矢量、对称张量，在 $|n|=1$ 下只有 `eq:harm` 列出的结构（`eq:block-output` 同理）。证书由精确有理消元求出（`iso_certs.py`、`iso_mklean.py`）。`eq:block-input` 中数据为 $\bar x$ 的多项式（光滑性）与各块互不混合（与转动、反射、时间反演对易）留在文中。
- **第 3 节（3 条 + 23 条）**：逐阶近区方程 `eq:hier` 的系数归并（含因子 2）与渐近展开的唯一性；各向同性 RN 闭式展开到 $1/\bar r^2$ 即 `eq:RN`。给定系数矩阵 `eq:matrix` 之后，从矩阵出发、经主关系到一阶运动方程 `eq:eom1` 的有限代数（L1–L10）：左零空间恰由 $w_1,\dots,w_4$ 张成，主关系的左边，另外三个零向量只给出恒等式，纯规范输入落在零空间，零阶 Lorentz 力，`eq:w1s` 中的相消，代入后与 `eq:eom1` 等价；附录 C 两处文献订正的代数部分。
- **第 3、4 节的手写代数（18 条）**：§3.5 宇称与时间反演的乘法表 `parity_table`（只有 $c\times$电型、$c_{0i}\times$磁型进入决定运动的块）；§4.4 单极修正 `mono_coeff`（背景沿参数变化时线性化算子的一次项是 $2\mathcal Q[\delta G,X]$）与 `mono_matrix`（$w_1$ 投影为 $4(\delta q E-\delta M a)$）；§4.6 一阶运动方程的规范协变（规范模式满足齐次方程，耦合项系数 $-\tfrac12$ 由协变唯一确定）；近区二阶的远区数据 `eq:DAC`、`eq:e2`（近区坐标的张量变换与远区场展开读出 $D^A$、$D^C$，$E^{\rm eff}$ 由场强读出，与规范无关。$E^{\rm eff}$ 旧记为 $e$，Lean 定理名沿用 `data_e`）；规范变换 `eq:gauge1` 中势的李导数 $\mathcal L_\xi A=\xi\cdot F+\mathrm d(\xi\cdot A)$；检验体 Lorentz 力方程在 Fermi 坐标中的线性化 `eq:testbody`；常数度规 `eq:cconst`；表 1 各极限；微分同胚恒等式 `eq:Qident` 中 $\mu_1\mu_2$ 系数的读出（协变性是前提）；`eq:Sr0` 在调和基下的电型、磁型系数与近区一阶解的对照。
- **第 5 节（16 条，S1–S8、S11、S12 与 `gralla_diff`）**：`eq:ck2C`，两种正则场定义之差只依赖规范矢量在 $\gamma$ 上的值与时间导数；：`eq:ck15` 的规范依赖抵消并化为主关系；磁型三个解满足 `eq:dip-mag`，自旋解给出 $g=2$，外场解没有 $1/r$ 偶极项；$H_0=r$、降阶方程与 $v'=D^{-2}$、极端闭式满足 `eq:dip-ode`；$I_1$ 与 $q=M$ 时的不变量；质量通量的系数代数；盲算三阶双线性方程组中五条不含双线性源的方程组合出 $a_2$ 条件（证书）。
- **§5.3 二阶显式方程（12 条）**：主定理 `eom2x`：坐标时 Lorentz 力方程在 $g+\lambda h+\lambda^2j$、$F+\lambda f+\lambda^2k$ 中沿 $x=\lambda Z^{(1)}+\lambda^2Z^{(2)}$ 展开（模 $\lambda^3$ 的截断代数，背景为加速 Fermi 坐标），$\lambda^2$ 系数等于 `eq:eom2x`–`eq:Nhh`（$g_{00}$ 三阶项以 $T$ 写出）；`eom2x_c0`、`eom2x_c1`：同一展开的 $\lambda^0$ 阶为零、$\lambda^1$ 阶即 `eq:eom1`；`nzz_nabla`：$T$ 由 `eq:g00cubic` 给出时与正文 $\nabla R$ 写法一致；`eom2x_inverse`、`eom2x_sqrt`：展开中所用的 `Gi` 确是截断度规的逆（$\sum_s\mathrm{Gi}^{ms}G_{sn}=\delta^m_n$），归一化因子的平方确是 $-G_{\alpha\beta}\dot x^\alpha\dot x^\beta$；$g_{00}$ 三阶系数 `g00_cubic`、`fermi_riem_E`；截断代数 `jet2_cube_zero`、`jet2_inv`、`jet2_sqrt`、`jet2_sqrt_unique`。主定理的前提只有零阶方程、$T$ 的对称性与 $R_{0jik}$ 的 Riemann 对称性；`g00_cubic` 另需 $E$、$\dot W$、$S$ 的对称性，`nzz_nabla` 以 $9T$ 的关系（即 `g00_cubic` 的结论）与 $R$、$\nabla R$ 的对称性为前提。
- **第 6 节（10 条）**：棒上 $\kappa_1$ 的公式由 AB 原文的度规函数推出（`ab_kappa_ratio`：$H/(\rho^2f)$ 约去零因子后的有理式；`ab_kappa_rod`：其在棒上的值即正文公式；前提为 Weyl 静态度规的 $\kappa^2=\lim H/(\rho^2f)$）；AB 解小黑洞视界上的表面引力为常数（给定棒上 $\kappa_1$ 的公式，在平衡条件下、分母不为零的范围内对任意 $\varepsilon$ 精确成立，多项式证书）与棒中点 $\sigma_1/\kappa_1$ 化为 $r_+^2$ 的表达式（面积关系是前提）；AB 解的检验体极限 $B=1$（`eq:Bexp` 零阶）与 $B_1$ 闭式 `eq:ABB1`（有理参数化；各量的一阶系数按求导规则写成定义，Lean 检验由定义导出的有理恒等式，求导规则及其应用未形式化）；近极端检验体拉氏量 `eq:r2L`，即拉氏量在 $\eta=\delta=v^2=0$ 处的值与三个一阶偏导数。

涉及计算结果的定理都写成“给定某个计算结果或方程之后的代数结论”，前提写在陈述里。

**不在 Lean 中**：

- **大规模张量计算本身**：系数矩阵、近区解、第 5 节的可解条件与偶极方程、交叉项方程组。Mathlib 已有黎曼流形上的 Levi-Civita 联络，但缺少可直接用于洛伦兹时空 Einstein–Maxwell 方程的整套形式化，这些计算靠独立实现重算（`docs/charged_bh_motion/verification/blind/verif_blind*_report.md`），Lean 把结果当作输入。
- **分析论证与假设**：解族的极限与光滑性、渐近展开的存在与余项、匹配渐近展开、引理 B（微局部分析）、视界正则性与解的完备性、二阶的协变论证与归属原则、量纲与宇称论证。它们在依赖图中标为“文中论证”或“假设”。
- **精确解一节（第 6 节）的数值结果**（$B_2$、各切分下的剩余量）与 AB 解本身，以及正则场局部项的系数（取自 ZP）。
- 依赖图“节点与论文的对应”表中标“可以，待做”“原则上可以”的节点，是还没写进 Lean 的代数步骤。

**写论文时的准确措辞**：主要计算由独立实现重算；从这些计算出发的有限代数，以及若干第 2、3 节的代数步骤，在 Lean 4 中机器检验。不宜说“论文已被形式化证明”。

## 环境

| 项目 | 版本 |
|---|---|
| Lean | `leanprover/lean4:v4.37.0-rc1`（见 `lean-toolchain`） |
| Mathlib | tag `v4.37.0-rc1`，commit `31ce06eaadf4a200c0e1407c5f10953cf606b8f8`（见 `lake-manifest.json`） |

与 `geometry-research/lean` 相同。

## 搭建（2026-11-29 实际执行）

```sh
export PATH=$HOME/.elan/bin:$PATH        # 工具链已由 geometry-research 安装
cd lean
cp -c -R ~/Projects/geometry-research/lean/.lake/packages .lake/   # APFS 克隆 Mathlib 缓存，约 19 秒，不占额外磁盘
lake build                                # 约 45 秒
```

没有那个目录时，改用 `lake exe cache get` 下载 Mathlib 缓存（约 8 GB）。`.lake/` 不进仓库。

## 文件说明

### 库入口与基础

| 文件 | 内容 |
|---|---|
| `ChargedBH.lean` | 库入口，导入下面各文件（`Statement.lean` 再导入其余全部），`lake build` 从这里编译整个库。 |
| `ChargedBH/Smoke.lean` | 冒烟测试：一条一行的 `linear_combination` 例子，确认 `lake build` 真的在检查证明，而不是跳过。 |
| `ChargedBH/Defs.lean` | 记号。`lmul w B` 是行向量左乘矩阵 $(wB)_j=\sum_i w_iB_{ij}$，`rmul B v` 是矩阵乘列向量 $(Bv)_i=\sum_j B_{ij}v_j$，都在 $\mathbb Q$ 上。 |
| `ChargedBH/Statement.lean` | **全部 94 条定理的形式陈述**，按论文的节分组，每条附中文注释说明它对应论文的哪一式、前提是什么、不包括什么。证明不在这里，每条陈述只引用其他文件中带撇号（如 `L1'`）的证明。**复查只需看这个文件。** |

### 数据（生成文件，勿手改）

| 文件 | 内容 |
|---|---|
| `ChargedBH/Data.lean` | 由 `lean_gen.py` 生成。系数矩阵取自第一次盲算的 `blind_results.json`（Maxima ctensor 独立实现，与我们的 SymPy 结果逐元一致）：数据块 `AD M q`（9×6，元素是 $M$、$q$ 的一次式）、未知块 `U`（9×9）；左零向量 `w₁ … w₄`；附录 A 表 6 的四组规范输入和盲算的七组规范输入；附录 C 中 GW 与 Gralla 2012 的印值。行序 $R^A,\dots,R^F,R^X,R^Y,R^Z$，列序见文件开头。 |
| `ChargedBH/CrossCert.lean` | 由 `lean_gen_s12.py` 生成。S12 的证书：从第二次盲算的三阶双线性方程组 `blind3_V4_m3_eqs.txt` 逐字取出五条方程（第 1、7、59、61、63 行，都不含背景场与一阶数据的乘积），定理 `S12'` 证明它们的一个线性组合正好是 $a_2$ 的运动条件。组合系数由 SymPy 求出，Lean 只检验恒等式。 |

### 第 2、3 节

| 文件 | 内容 |
|---|---|
| `ChargedBH/Scaling.lean` | **标度对称（坐标 jet 层面）**。`MJet`、`FJet` 把一点处的度规、逆度规及其一二阶偏导数、场强及其一阶偏导数当作数组；`chr`、`dchr`、`ric`、`scal`、`ein`、`T4pi`、`Fup`、`dFup`、`maxw`、`einEq` 把 Christoffel 符号、Ricci 张量、标量曲率、Einstein 张量、$4\pi T_{ab}$、$F^{ab}$ 及其导数、$\nabla_bF^{ab}$、Einstein 方程左边写成这些数组的有理式。`*_scale` 系列证明各量在 $(g,A)\to(c^2g,cA)$ 下的缩放，`solution_scale` 得出场方程逐点保持；`inv_scale` 证明缩放后的逆度规仍是逆。`scaled_comp` 是 `eq:scaled-comp` 的分量缩放。`double_near_term`、`double_near` 是 `eq:double-exp` 到 `eq:double-near` 的代入（整数次幂的恒等式，有限截断）。 |
| `ChargedBH/Hierarchy.lean` | **逐阶近区方程与 RN 展开**。`hier`：$\mathcal E^{(1)}$ 线性、$\mathcal Q$ 对称双线性、$\mathcal C$ 三线性，代入 $\delta=\lambda G_1+\lambda^2G_2+\lambda^3G_3$ 后前三阶系数即 `eq:hier`，余项显式写成 $\lambda^4$ 乘多项式。`coeff_zero`、`pow_isBigO_pow`、`hier_unique`：用 Mathlib 的 `IsBigO` 证明渐近展开的唯一性，即左边为 $O(\lambda^4)$ 时三阶系数都为零。`rn_iso`：各向同性 RN 闭式减去 `eq:RN` 的二阶多项式等于 $\bar r^{-3}$ 乘正则有理式（三个分量）。 |
| `ChargedBH/Matrix.lean` | **L1–L5 的证明**：四个左零向量确实在零空间中（L1），它们线性无关且张成整个左零空间（L2a、L2b，等价于秩为 5），$w_1$ 作用在数据块上给出主关系的左边（L3），另外三个零向量作用在数据块上为零（L4），纯规范输入落在零空间中（L5）。证明方式是把有限和展开后 `norm_num`、`ring`。 |
| `ChargedBH/Motion.lean` | **L6、L7、L10 的证明**。`masterLHS` 是主关系左边对数据的作用。L6：零阶时主关系等价于 $Ma=qE$。L7：源项 `eq:w1s` 中的相消。L10：把远区数据 `eq:DAC`、`eq:e2`、常数度规 `eq:cconst` 和源项代入主关系，与一阶运动方程 `eq:eom1` 等价。 |
| `ChargedBH/Literature.lean` | **L8、L9 的证明（附录 C）**。L8：GW 印出的矩阵两行对纯规范输入的残差为 $M$、$M/2$，$M\ne0$ 时非零，且五个印值与本文矩阵各不相同。L9：Gralla 2012 的印值不满足由方程定出的关系。 |

### 第 3、4 节的手写代数与第 6 节

| 文件 | 内容 |
|---|---|
| `ChargedBH/FirstOrder.lean` | `dot` 是三维点积。`lorentzRHS` 按文中列出的成分写出线性化之前的 Lorentz 力方程右边（`ε` 标记一阶小量），`testbody` 证明在零阶方程 $Ma=qE$ 下一次项即 `eq:testbody`、其余为 $\varepsilon^2$ 项。`cconst`：$-(1+a\cdot x)^2$ 在 $x=\lambda(\bar x+\zeta)$ 处与 $dx^i=\lambda(d\bar x^i+\dot\zeta^idt)$ 给出 `eq:cconst` 的 $-2a\cdot\zeta$、$\dot\zeta_i$。`selfForce`、`limits`：表 1 各极限。`qident_coeff`、`qident`：`eq:Qident` 中 $\mu_1\mu_2$ 的系数（因子 2 来自 $\mathcal Q$ 的对称性）。`lie_A`：`eq:gauge1` 中势的李导数（坐标 jet 层面）。`data_DA`、`pullback_i0`、`data_DC`、`pullback_F`、`data_e`：近区坐标 $x=\lambda(\bar x+\zeta(t))$、$t=t_0+\lambda\bar t$ 下的张量变换与远区场展开，读出 `eq:DAC`、`eq:e2`。`sr0_harm`、`sr0_mag`：`eq:Sr0` 写成调和基 `eq:harm` 后的电型系数、磁型系数（`cross` 为叉积）与近区一阶解对照。 |
| `ChargedBH/ABExact.lean` | **AB 精确解（第 6 节）**。用 `ab_closed2.py` 的有理参数化（`v, d > 0`，覆盖 $e_2>m_2$、间距大于零力半径），使所有平方根成为有理式。`Q`、`L`、`a₁`、`g₁` 等是平衡条件 `eq:AB` 的一阶解，`σ`、`W`、`r₁`、`μ₁`、`N₀`、`R₀` 是各量的首项（平方根用 `Real.sqrt`，`*_eq` 引理证明它们等于参数化下的有理式）；`bonnor_limit` 证明 $B_0=1$。`a₂`、`g₂`、`S₃`、`σ'`、`W'`、`r₁'`、`μ₁'`、`N₁`、`sq₀`、`sq₁`、`R₁`、`B₁` 是按一阶求导规则写出的一阶系数，`B₁_eq`、`B₁_closed` 证明 $B_1$ 等于 `eq:ABB1`。`ab_nz` 宏列出参数化下所有为正的因子。中间量的闭式由 SymPy 生成（生成步骤见 CHANGELOG 2026-12-01 的条目）。 |
| `ChargedBH/ABHorizon.lean` | **AB 解的视界**。`γ`、`D`、`N`、`κ₁` 是棒上 $c$ 处的量与表面引力（公式取自 `ab_invariants.py`，由 AB 度规函数取极限，是前提）；`DK`、`NK` 是去分母后的形式。`cert` 是多项式证书 $(N(c)D(0)^2-N(0)D(c)^2)K^3=A\,h_1+B\,\mathrm{bal}$，乘子 $A$、$B$ 由 SymPy 求出（对 $\sigma_1$ 作多项式除法，余项再被平衡多项式整除），`linear_combination` 检验，编译约 2 分钟。`kappa_const`：$\kappa_1(c)=\kappa_1(0)$。`rplus_sq`：棒中点的 $\sigma_1/\kappa_1$ 即正文的 $r_+^2$。 |
| `ChargedBH/GaugeCov.lean` | **李导数的 jet 计算**。`Lg`、`dLg`、`LF`、`dLA` 按 Leibniz 公式给出度规、场强、一形式的李导数及其导数（`ξ`、场及其一二阶导数都是数组）。`gauge_cov`：规范模式 $\delta\zeta=-\xi$、$\delta h=\mathcal L_\xi g$、$\delta f=\mathcal L_\xi F$ 满足 `eq:eom1` 的齐次方程（`eomRes`），背景取 Fermi 坐标在 $\gamma$ 上的值，只用 $Ma=qE$、$M\dot a=q\dot E$ 与混合偏导可交换。`gauge_cov_coeff`：耦合项系数换成 $c$（`eomResC`）时残差为 $(c+\tfrac12)qE_i(\mathcal L_\xi g)_{00}$。`gralla_diff`：`eq:ck2C`。 |
| `ChargedBH/FermiCubic.lean` | **$g_{00}$ 的三阶 Fermi 系数（§5.3 `eq:g00cubic`）**。`ChL`、`ChU`、`dChU` 是 Christoffel 符号及其导数，`Riem`、`dRiem`、`nablaR` 是 Riemann 张量、其导数与协变导数，全部由一点处的度规 jet（数组）按标准公式写成；该点度规为 $\eta$。`jdg`、`jddg`、`jdddg` 是 Fermi 度规在 $x=0$ 的一、二、三阶导数：一、二阶由 `eq:fermiacc` 完全确定（背景系数取到时间一阶），三阶只固定 $\partial_k\partial_l\partial_mg_{00}=-6T_{klm}$、$\partial_t\partial_k\partial_lg_{0i}$、$\partial_t\partial_t\partial_kg_{ij}=0$ 三类，其余为任意数组 `D`。`riem_E`：由 jet 算出的 $R_{0i0j}$ 等于 `E`。`g00_cubic`：$\nabla_{(k}R_{|0|i|0|j)}=3T_{ijk}-\tfrac43a_{(k}E_{ij)}$，27 个指标组合逐个 `linear_combination`，系数由 `fermi_cubic_certs.py` 求出、`fermi_cubic_mklean.py` 写入。 |
| `ChargedBH/Jet2.lean` | **模 $\lambda^3$ 的截断幂级数**（二阶运动方程形式化的第 1 步）。`J2` 的元素 $\langle c_0,c_1,c_2\rangle$ 代表 $c_0+c_1\lambda+c_2\lambda^2$，乘法截去 $\lambda^3$。`cube_zero`：常数项为零的元素立方为零；`inv_one_add`：$(1+u)(1-u+u^2)=1$（逆度规）；`sqrt_one_add`：$(1+u/2-u^2/8)^2=1+u$（归一化因子）；`sqrt_unique`：常数项为 1 的平方根唯一；另有交换、结合、分配律。 |
| `ChargedBH/Eom2.lean` | **二阶运动方程的显式形式（§5.3 `eq:eom2x`–`eq:Nhh`）**。`Fields` 收集背景与扰动的全部 jet，`Traj` 是 $Z^{(1)}$、$Z^{(2)}$ 及其时间导数。`G`、`dG`、`Ft` 是度规、其导数与场强在轨道上的值（jet 的 Taylor 多项式，取值于 `J2`），`Gi` 是逆度规 $\eta-\eta D\eta+\eta D\eta D\eta$，`Gam` 是 Christoffel 符号，`sq` 是归一化因子，`resid` 是 Lorentz 力方程的残差。`Kop`、`Pop`、`NZZ`、`NZh`、`Nhh`、`rhs` 按正文写出 (43)–(48)。`eom2x`、`eom2x_c0`、`eom2x_c1`、`nzz_nabla` 见上。`inv_series`（一般情形：常数项为零的 $D$ 有 $(\eta-\eta D\eta+\eta D\eta D\eta)(\eta+D)=I$）、`Dm_c0`、`Gi_inv`、`norm_c0`、`sq_sq` 把逆度规与归一化因子接到截断代数的定义式上。扰动用 `sym2`、`asym2` 按对称、反对称读取；背景 Fermi 形式不确定的三阶分量是任意数组 `D`。逐分量 `linear_combination` 的系数由 `eom2x_certs.py` 生成。 |
| `ChargedBH/Isotropy.lean` | **`ℓ = 1` 电宇称结构的完备性（§3.2 `eq:harm`）**。`eps` 是 Levi-Civita 符号，`srt` 把三个指标排序，`rd3`、`rdv`、`rdD1`、`rdD3` 按对称方式读取系数数组。`harm_scalar`、`harm_vector`、`harm_tensor` 的前提是系数张量在三个无穷小转动生成元下不变（每个指标上 $\varepsilon_{aim}$ 作用之和为零），结论是在 $|n|=1$ 下等于 `eq:harm` 的结构组合，见证系数显式给出。证书由 `iso_certs.py`（`iso_gen.py` 中的精确有理消元）求出，`iso_mklean.py` 写入。 |
| `ChargedBH/NearExtremal.lean` | `lag` 是带电检验体在 RN$(m,m(1+\eta))$ 中的拉氏量（变量 $\eta,\delta,w=v^2$）。`lag_zero`、`lag_dw`、`lag_dδ`、`lag_dη` 用 `HasDerivAt` 证明它在原点的值与三个一阶偏导数，合起来即 `eq:r2L`。 |

### 第 5 节

| 文件 | 内容 |
|---|---|
| `ChargedBH/Laurent.lean` | **Laurent 多项式**。`LP` 是 `(指数, 系数)` 的列表，`LP.eval` 求值，`LP.d` 逐项求导。`LP.hasDerivAt` 证明逐项求导就是通常意义下的导数（$r\ne0$），所以第 5 节用 `LP.d` 写的常微分方程就是论文里的方程。 |
| `ChargedBH/Second.lean` | **S1–S8、S11 的证明**。`ck15LHS` 是 `eq:ck15` 的左边：S1 规范依赖抵消，S2 化为 `eq:ck15a2`，S3 即主关系。`magODE₁`、`magODE₂`、`magSolves` 是 `eq:dip-mag`：S4 三个磁型解（外场、刚性转动、自旋）满足它。`odeH` 是 `eq:dip-ode`：S5 $H_0=r$ 满足它、降阶公式、$v'=D^{-2}$ 满足降阶方程且 $-2D'/D^3$ 确是其导数；S8 极端闭式满足它。`I1`、`I2`、`I3` 是电型规范不变量：S6 $I_1$ 满足方程及 $q=M$ 时三者的形式（不含 $I_2$、$I_3$ 各自的方程组）。`LP.coef` 取系数：S7 外场解无 $1/r$ 项，自旋解读出 $J$、$\mu$，得 $g=2$。S11 质量通量的系数代数。 |

### 脚本

| 文件 | 内容 |
|---|---|
| `check.sh` | 一键检查：`lake build` 零错误零警告；搜索自定义公理、`unsafe`、`implemented_by`；对 `Statement.lean` 中每条定理运行 `#print axioms`，要求只依赖 `propext`、`Classical.choice`、`Quot.sound`（`sorry`、`native_decide` 会在这里暴露）。 |
| `lean_gen.py` | 从 `blind_results.json` 生成 `Data.lean`；表 6 与文献印值按论文写入，来源在脚本中注明。 |
| `lean_gen_s12.py` | 从 `blind3_V4_m3_eqs.txt` 生成 `CrossCert.lean`。 |
| `fermi_cubic_certs.py`、`fermi_cubic_mklean.py` | 重新生成 `ChargedBH/FermiCubic.lean`，在 `lean/` 下按顺序运行：① `python fermi_cubic_certs.py`（按 `FermiCubic.lean` 的定义展开 $\nabla_{(k}R_{|0|i|0|j)}$，把与 `eq:g00cubic` 之差写成 Riemann 对称性的线性组合，写入 `fermi_cubic_certs.pkl`）；② `python fermi_cubic_mklean.py`（生成 `ChargedBH/FermiCubic.lean`）。 |
| `iso_gen.py`、`iso_certs.py`、`iso_mklean.py` | 重新生成 `ChargedBH/Isotropy.lean`，在 `lean/` 下按顺序运行：① `python iso_certs.py`（三块的不变性方程做精确有理消元，求见证系数与证书，写入 `iso_cert_*.pkl`）；② `python iso_mklean.py`（生成 `ChargedBH/Isotropy.lean`）。 |
| `eom2x_proto.py`、`eom2x_target.py`、`eom2x_certs.py`、`eom2x_mklean.py`、`eom2x_head.lean.txt`、`eom2x_tail.lean.txt` | 重新生成 `ChargedBH/Eom2.lean`，在 `lean/` 下按顺序运行：① `python eom2x_proto.py`（按 `Eom2.lean` 的定义在 J2 中展开，写出 `eom2x_proto_res.pkl`）；② `python eom2x_target.py`（与 (43)–(48) 比较，差写入 `eom2x_diffs.pkl`）；③ `python eom2x_certs.py`（求 $T$ 与 $R_{0jik}$ 对称性的组合系数，写入 `eom2x_certs.pkl`）；④ `python eom2x_mklean.py`（由手写的定义 `eom2x_head.lean.txt`、证书与手写的其余定理 `eom2x_tail.lean.txt` 生成 `ChargedBH/Eom2.lean`）。系数按符号名排序，结果确定；`.pkl` 是中间文件，不入库。 |
| `numeric_check.py` | 与 Lean 无关的独立核对：用随机有理数抽查 L1–L10、S1–S12 中的部分陈述，防止陈述本身写错。 |
| `scaling_defs_check.py` | 核对 `Scaling.lean` 里几何量的定义：用完全相同的指标公式（SymPy），验证 RN 满足 Einstein–Maxwell 方程、Schwarzschild 的 Ricci 为零、去掉 Coulomb 场的反例不满足。只能抓住这些背景上会暴露的符号与因子错误。 |

## 检查

```sh
./check.sh                         # Lean：编译、公理
python3 numeric_check.py           # 陈述的随机数值核对
../.venv/bin/python scaling_defs_check.py   # 几何定义的核对
```

## 定理对照

| 编号 | Lean 定理（`Statement.lean`） | 论文 | 依赖图节点 |
|---|---|---|---|
| — | `scale_inverse`、`scale_einstein`、`scale_stress`、`scale_maxwell`、`scale_solution` | §2.2 `eq:scaling-sym` | `scalealg` |
| — | `scaled_components` | §2.2 `eq:scaled-comp`（分量缩放） | `scalealg` |
| — | `double_near` | §2.4 `eq:double-exp` → `eq:double-near` | `ordalg` |
| — | `hier` | §3.1 `eq:hier` 的系数 | `hieralg` |
| — | `hier_unique` | §3.1 `eq:hier` 各阶系数为零 | `hier` |
| — | `rn_iso` | §3.1 `eq:RN` | `RNalg` |
| — | `qident_coeff`、`qident` | §3.6 `eq:Qident` | `Qid` |
| — | `lie_A` | §4.1 `eq:gauge1` 中的 $\mathcal L_\xi A$ | `LieA` |
| — | `testbody` | §4.1 `eq:testbody` | `testbody` |
| — | `sr0_harm`、`sr0_mag` | §4.2 `eq:Sr0` 与近区解（电型、磁型） | `match1` |
| — | `cconst` | §4.2 `eq:cconst` | `cconst` |
| — | `gauge_cov`、`gauge_cov_coeff` | §4.6 规范协变 | `gcov1` |
| — | `data_DA`、`pullback_i0`、`data_DC`、`pullback_F`、`data_e` | §4.3 `eq:DAC`、`eq:e2` | `dataalg` |
| — | `limits` | §4.5 表 1 | `limits` |
| — | `ab_kappa_ratio`、`ab_kappa_rod` | §6.1 棒上 $\kappa_1$ 的公式（由 AB 的 $H$、$f$） | `ABinv` |
| — | `ab_kappa_const`、`ab_rplus` | §6.1 视界上 $\kappa_1$ 为常数、$r_+^2$ | `ABinvalg` |
| — | `bonnor_limit` | §6.1 `eq:Bexp` 零阶 | `Bon0` |
| — | `ab_B1` | §6.1 `eq:ABB1` | `B1` |
| — | `r2L_zero`、`r2L_kinetic`、`r2L_delta`、`r2L_eta` | §6.4 `eq:r2L` | `r2L` |
| — | `solv_necessary` | §3.1、§3.3 可解条件是必要条件 | `classify`（代数部分） |
| — | `vac_no_quadratic` | §5.4 一阶场为零时无二次、三次项 | `vacprem`（代数部分） |
| L1 | `L1` | §3.3 左零向量 | `null` |
| L2 | `L2a`（线性无关）、`L2b`（张成） | §3.3，等价于 rank U = 5 | `null` |
| L3 | `L3` | `eq:master` 左边 | `master` |
| L4 | `L4` | §3.3 恒等式、Maxwell 行无约束 | `mxfree` |
| L5 | `L5_table5_*`（4 条）、`L5_blind_generator_*`（7 条；第 2、3 组输入全为零，是平凡恒等式，其余 9 条为非零检验） | §3.4、附录 A 表 6；盲算 B4 | `gauge3` |
| L6 | `L6` | 零阶 $Ma=qE$ | `lor0` |
| L7 | `L7` | `eq:w1s` 的相消 | `w1s`（只此相消一步） |
| L8 | `L8`（两行残差为 $M$、$M/2$）、`L8nz`（$M\ne0$ 时非零）、`L8coef`（五个印值与本文矩阵各不相同） | 附录 C.1 表 8 | `GWcorr`（代数部分） |
| L9 | `L9` | 附录 C.2 系数比较 | `Gcoef` |
| L10 | `L10` | `eq:DAC`、`eq:e2`、`eq:cconst`、`eq:w1s` 代入 `eq:master` 与 `eq:eom1` 等价 | `eom1alg` |

| S1–S3 | `S1`、`S2`、`S3` | `eq:ck15` 的规范抵消、化为 `eq:ck15a2`、即主关系 | `ck15alg` |
| S4–S8 | `S4field`、`S4rot`、`S4spin`、`S5a`–`S5d`、`S6`、`S7`、`S8` | §5.1 显式解满足 `eq:dip-mag`、`eq:dip-ode`；$I_1$ 与 $q=M$ 时的不变量；自旋解给出 $g=2$；极端闭式 | `dipsol`（不含 $I_2$、$I_3$ 的方程组） |
| S11 | `S11` | §5.3 通量系数代数 | `massalg` |
| — | `parity_table` | §3.5 宇称计数 | `dimpar`（乘法表部分） |
| — | `mono_coeff`、`mono_matrix` | §4.4 单极修正 | `mono` |
| — | `gralla_diff` | §5.6 `eq:ck2C` | `gdiff` |
| — | `fermi_riem_E`、`g00_cubic` | §5.3 `eq:g00cubic` | `g00cubic` |
| — | `jet2_cube_zero`、`jet2_inv`、`jet2_sqrt`、`jet2_sqrt_unique` | §5.3 截断代数 | `eom2x` |
| — | `harm_scalar`、`harm_vector`、`harm_tensor` | §3.2 `eq:harm`、`eq:block-output` | `harmalg` |
| — | `eom2x`、`eom2x_c0`、`eom2x_c1`、`nzz_nabla`、`eom2x_inverse`、`eom2x_sqrt` | §5.3 `eq:eom2x`–`eq:Nhh` | `eom2x` |
| S12 | `S12`（证书在 `CrossCert.lean`，由 `lean_gen_s12.py` 生成） | 附录 B.4，$a_2$ 条件由不含双线性源的方程组合得到 | `crosscert` |

S1–S12 都是“给定某个条件或方程之后”的代数验证，前提见 `Statement.lean` 第 5 节的说明。S9（$\ell=2$ 潮汐解）与 S10（MP 检验的三个分数）没有写：前者需要先导出 $\ell=2$ 的显式方程组，后者我们的程序只给出每个 $L$ 的数值、没有 $X$ 的闭式，单独检验三个分数不为零没有意义。

共 94 条定理，`./check.sh` 全部通过：编译零错误零警告，每条只依赖 `propext`、`Classical.choice`、`Quot.sound` 中的若干条（`check.sh` 允许更少）。`python3 numeric_check.py` 通过（抽查 L1–L10 与 S1–S12 中的部分陈述）。

## 持续集成

每次推送改动 `lean/` 或 `.github/workflows/lean.yml` 时，GitHub Actions（`.github/workflows/lean.yml`）用 `leanprover/lean-action` 下载 Mathlib 缓存、编译，再运行 `./check.sh`（不许有警告和 `sorry`，不许有自定义公理，94 条定理只依赖 Lean 的三条标准公理）。结果见上方徽章。
