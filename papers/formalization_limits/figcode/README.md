# 短文作图脚本

《Can Physics Derivations Be Formally Verified? The Case of a Small Charged Black Hole》的八幅图。其中 `lim_setup.pdf`（图 1，物理图像）直接复制自主论文 `papers/charged_bh_motion/figures/setup.pdf`，不由本目录脚本生成。在本目录下运行（`../../../.venv/bin/python 脚本名.py`），图输出到 `../figures/`。

| 脚本 | 输出 |
|---|---|
| lim_fig_fullgraph.py | lim_full_graph.pdf（全部 97 个节点的依赖图，需要 graphviz 的 dot 与 tred，标签复用 lim_fig_graph.py） |
| lim_fig_graph.py | lim_eom1_graph.pdf（一阶方程上游的依赖图，需要 graphviz 的 dot 与 tred） |
| lim_fig_schematics.py | lim_questions.pdf、lim_counts.pdf、lim_pipeline.pdf、lim_jets.pdf、lim_layers.pdf |
| lim_nodes.json | 两个脚本共用的节点数据 |
