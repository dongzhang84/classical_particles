# Lean 检验（阶段 3）

用 Lean 4 + Mathlib 检验论文中给定系数矩阵之后的有限代数（L1–L10）。计划见 [`../docs/verif_plan.md`](../docs/verif_plan.md) 第 3 节。

## 形式化了什么、没有形式化什么

**已在 Lean 中证明**（48 条定理，见 `ChargedBH/Statement.lean`）。第 3 节（3 条）：逐阶近区方程 `eq:hier` 的系数归并（抽象的线性、对称双线性、三线性映射，含因子 2），渐近展开的唯一性（左边为 $O(\lambda^4)$ 则三阶系数都为零；前提 $O(\lambda^4)$ 不在其中），以及各向同性 RN 闭式展开到 $1/\bar r^2$ 即 `eq:RN`。第 2 节（7 条）：远近区阶次对应中 `eq:double-exp` 到 `eq:double-near` 的代入（有限截断，展开的存在不在其中）；标度对称 `eq:scaling-sym` 与近区分量 `eq:scaled-comp`，在坐标 jet 层面证明联络、Ricci、Einstein 张量与 $4\pi T$ 在 $(g,A)\to(c^2g,cA)$ 下不变、$\nabla_bF^{ab}$ 乘 $c^{-3}$，故场方程逐点保持。Mathlib 已有黎曼流形上的 Levi-Civita 联络，但缺少可直接用于洛伦兹时空 Einstein–Maxwell 方程的整套形式化，所以不在流形上陈述；`eq:scaled-comp` 只证分量缩放（坐标变换的 $\lambda$ 因子与场的缩放相消），场的取值点对应与从一点回到整个场不在此形式化；定义由 `scaling_defs_check.py` 在 RN、Schwarzschild 上核对，这只能抓住这些背景上会暴露的符号与因子错误。一阶（L1–L10，23 条）：给定系数矩阵 `eq:matrix` 之后，从矩阵出发、经主关系到一阶运动方程 `eq:eom1` 的有限代数（Lorentz 力方程的线性化、逐阶方程的读出等手写推导不在其中）。

- 未知块的左零空间恰由 $w_1,\dots,w_4$ 张成（等价于秩为 5）；
- 主关系 `eq:master` 的左边为 $2MD^A-4MD^C+4q\,e$，另外三个零向量只给出恒等式（Maxwell 行不提供额外约束）；
- 纯规范输入落在零空间中（附录 A 表 5 的 4 组，盲算的 7 组）；
- 零阶 Lorentz 力 $M\boldsymbol a=q\boldsymbol E$；
- 源项 `eq:w1s` 中的相消；
- 把远区数据和源项代入主关系，与一阶运动方程 `eq:eom1` 等价；
- 附录 C 两处文献订正的代数部分：GW 的五个印值与本文矩阵不同且通不过纯规范检验；Gralla 2012 的印值不满足由方程定出的关系。

第 5 节（S1–S8、S11、S12，15 条）：给定某个条件或方程之后的代数验证。
- `eq:ck15` 的规范依赖抵消，化为 `eq:ck15a2`，且 `eq:ck15a2` 就是主关系；
- 磁型三个解满足 `eq:dip-mag`；自旋解给出 $g=2$；外场解没有 $1/r$ 偶极项；
- $H_0=r$ 与降阶后的第二个解满足 `eq:dip-ode`，极端情形的闭式也满足；$I_1$ 满足该方程，$q=M$ 时三个不变量的形式（不含 $I_2$、$I_3$ 各自的方程组）；
- 质量通量的系数代数；
- 盲算的三阶双线性方程组中，五条不含双线性源的方程组合出 $a_2$ 的运动条件（证书）。

**不在 Lean 中**：

- **矩阵本身的计算**（由度规算线性化 Einstein–Maxwell 方程）。它由阶段 2 的两套独立实现逐元一致支持（Maxima ctensor 与我们的 SymPy 程序，见 `docs/verif_blind_report.md`），Lean 把矩阵当作输入。
- **文中的分析论证与假设**：GW 型极限假设与 (H)、匹配渐近展开的合法性、引理 B（推迟解）、近区不产生局部力的量纲与宇称论证、远区数据中奇异场不进入等。它们在依赖图 `docs/verif_blueprint.md` 中标为“文中论证”或“假设”。
- **第 5 节中条件与方程本身的计算**：`eq:ck15`、`eq:dip-mag`、`eq:dip-ode`、三阶双线性方程组都来自大规模计算，由阶段 4 的独立复算支持（`eq:ck15` 限 $q\neq0$），Lean 只检验以它们为前提的代数；解的完备性、视界正则性、二阶的协变论证与归属原则不在 Lean 中。
- **精确解部分**（第 6 节），以及正则场局部项的系数（取自 ZP）。
- 附录 C.2 中规范矢量缺因子 $M$ 的量纲判断。

**写论文时的准确措辞**：系数矩阵由一个独立实现重算，逐元一致；此后从矩阵出发、经主关系到一阶运动方程的有限代数已在 Lean 4 中机器检验（另有几步手写代数推导留在文中）。第 5 节的关键计算（三阶可解条件、偶极方程、交叉项）也由独立实现重算，以它们为前提的代数步骤在 Lean 4 中检验。不宜说“论文已被形式化证明”。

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

## 结构

```
ChargedBH.lean            库入口
ChargedBH/Smoke.lean      冒烟测试
ChargedBH/Defs.lean       记号：lmul（行向量左乘）、rmul（矩阵乘列向量）
ChargedBH/Data.lean       由 lean_gen.py 从 blind_results.json 生成，勿手改
ChargedBH/Statement.lean  全部 48 条定理的形式陈述（L1–L10、S1–S12、标度对称；复查只需看这个文件）
ChargedBH/Matrix.lean     L1–L5 的证明
ChargedBH/Motion.lean     L6、L7、L10 的证明
ChargedBH/Literature.lean L8、L9 的证明
ChargedBH/Laurent.lean    Laurent 多项式与逐项求导（含导数正确性的证明）
ChargedBH/Second.lean     S1–S8、S11 的证明
ChargedBH/Scaling.lean    标度对称（坐标 jet 层面）与 (9)→(10) 代入的证明
ChargedBH/Hierarchy.lean  逐阶近区方程的系数归并与 RN 各向同性展开的证明
scaling_defs_check.py     用同样的式子验证 RN 满足方程（定义的核对）
ChargedBH/CrossCert.lean  S12 的证书（由 lean_gen_s12.py 生成）
lean_gen.py               生成 Data.lean
numeric_check.py          用随机有理数核对 L1–L10 的陈述（与 Lean 无关）
check.sh                  编译零警告、无自定义公理、#print axioms
```

## 检查

```sh
./check.sh
```

## 定理对照

| 编号 | Lean 定理（`Statement.lean`） | 论文 | 依赖图节点 |
|---|---|---|---|
| L1 | `L1` | §3.3 左零向量 | `null` |
| L2 | `L2a`（线性无关）、`L2b`（张成） | §3.3，等价于 rank U = 5 | `null` |
| L3 | `L3` | `eq:master` 左边 | `master` |
| L4 | `L4` | §3.3 恒等式、Maxwell 行无约束 | `mxfree` |
| L5 | `L5_table5_*`（4 条）、`L5_blind_generator_*`（7 条；第 2、3 组输入全为零，是平凡恒等式，其余 9 条为非零检验） | §3.4、附录 A 表 5；盲算 B4 | `gauge3` |
| L6 | `L6` | 零阶 $Ma=qE$ | `lor0` |
| L7 | `L7` | `eq:w1s` 的相消 | `w1s`（只此相消一步） |
| L8 | `L8`（两行残差为 $M$、$M/2$）、`L8nz`（$M\ne0$ 时非零）、`L8coef`（五个印值与本文矩阵各不相同） | 附录 C.1 表 7 | `GWcorr`（代数部分） |
| L9 | `L9` | 附录 C.2 系数比较 | `Gcoef` |
| L10 | `L10` | `eq:DAC`、`eq:e2`、`eq:cconst`、`eq:w1s` 代入 `eq:master` 与 `eq:eom1` 等价 | `eom1alg` |

| S1–S3 | `S1`、`S2`、`S3` | `eq:ck15` 的规范抵消、化为 `eq:ck15a2`、即主关系 | `ck15alg` |
| S4–S8 | `S4field`、`S4rot`、`S4spin`、`S5a`–`S5d`、`S6`、`S7`、`S8` | §5.1 显式解满足 `eq:dip-mag`、`eq:dip-ode`；$I_1$ 与 $q=M$ 时的不变量；自旋解给出 $g=2$；极端闭式 | `dipsol`（不含 $I_2$、$I_3$ 的方程组） |
| S11 | `S11` | §5.3 通量系数代数 | `massalg` |
| S12 | `S12`（证书在 `CrossCert.lean`，由 `lean_gen_s12.py` 生成） | 附录 B.4，$a_2$ 条件由不含双线性源的方程组合得到 | `crosscert` |

S1–S12 都是“给定某个条件或方程之后”的代数验证，前提见 `Statement.lean` 第 5 节的说明。S9（$\ell=2$ 潮汐解）与 S10（MP 检验的三个分数）没有写：前者需要先导出 $\ell=2$ 的显式方程组，后者我们的程序只给出每个 $L$ 的数值、没有 $X$ 的闭式，单独检验三个分数不为零没有意义。

共 48 条定理，`./check.sh` 全部通过：编译零错误零警告，每条只依赖 `propext`、`Classical.choice`、`Quot.sound`。`python3 numeric_check.py` 通过（L1–L10 与 S1–S12）。
