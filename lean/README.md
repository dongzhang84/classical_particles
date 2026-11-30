# Lean 检验（阶段 3）

用 Lean 4 + Mathlib 检验论文中给定系数矩阵之后的有限代数（L1–L10）。计划见 [`../docs/verif_plan.md`](../docs/verif_plan.md) 第 3 节。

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
ChargedBH/Statement.lean  L1–L10 的形式陈述（复查只需看这个文件）
ChargedBH/Matrix.lean     L1–L5 的证明
ChargedBH/Motion.lean     L6、L7、L10 的证明
ChargedBH/Literature.lean L8、L9 的证明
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

共 23 条定理，`./check.sh` 全部通过：编译零错误零警告，每条只依赖 `propext`、`Classical.choice`、`Quot.sound`。`python3 numeric_check.py` 通过。
