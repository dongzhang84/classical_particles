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

## 检查

```sh
./check.sh
```

## 定理对照

（L1–L10 完成后填写：Lean 定理名、论文标签、依赖图节点。）
