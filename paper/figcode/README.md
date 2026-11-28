# 论文作图脚本

在本目录下运行（`../../.venv/bin/python 脚本名.py`），图输出到 `../figures/`，论文用 `\includegraphics` 引入。依赖：matplotlib（已装在项目的 `.venv` 中）；需要数据的图调用 `derivations/p1/code/` 中的计算。中文字体用 macOS 的宋体 `/System/Library/Fonts/Supplemental/Songti.ttc`，与正文一致；换机器时改脚本开头的 `FONT`。

| 脚本 | 输出 | 内容 | 论文位置 |
|---|---|---|---|
| fig_ab_config.py | ab_config.pdf | Alekseev--Belinski 平衡构型：(a) 物理图像与所用不变量；(b) Weyl 坐标中的棒与点源 | §6.1，图 1 |
