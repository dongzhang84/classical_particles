# 论文作图脚本

在本目录下运行（`../../.venv/bin/python 脚本名.py`），图输出到 `../figures/`，论文用 `\includegraphics` 引入。依赖：matplotlib（已装在项目的 `.venv` 中）；需要数据的图调用 `derivations/p1/code/` 中的计算。图上文字一律用英文，由 matplotlib 调用 LaTeX 排版（`text.usetex`，Computer Modern），与正文公式字体一致；需要本机装有 LaTeX。

| 脚本 | 输出 | 内容 | 论文位置 |
|---|---|---|---|
| fig_ab_config.py | ab_config.pdf | Alekseev--Belinski 平衡构型：(a) 物理图像与所用不变量；(b) Weyl 坐标中的棒与点源 | §6.1，图 1 |
| fig_ab_B.py | ab_B.pdf | AB 平衡不变量 $B_1$（闭式）、$B_2$（60 位数值）随距离 $R$ 的变化，$e_2/m_2=1.2,1.5,2$ | §6.1，图 2 |
| fig_mp_check.py | mp_check.pdf、mp_check_data.txt | MP 检验：$R=11$ 时 $|B_1|$、$|B_2|$、朴素切分剩余量 $|\Delta|$、MP 适配切分剩余量 $|\Delta'|$ 随 $e_2-m_2$ 的变化；数据表一并输出 | §6.3，图 3 |
