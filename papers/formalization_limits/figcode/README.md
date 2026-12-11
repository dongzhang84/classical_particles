# 短文作图脚本

《Can Physics Derivations Be Formally Verified? The Case of a Small Charged Black Hole》的六幅图。在本目录下运行（`../../../.venv/bin/python 脚本名.py`），图输出到 `../figures/`。

| 脚本 | 输出 |
|---|---|
| lim_fig_graph.py | lim_eom1_graph.pdf（一阶方程上游的依赖图，需要 graphviz 的 dot 与 tred） |
| lim_fig_schematics.py | lim_questions.pdf、lim_counts.pdf、lim_pipeline.pdf、lim_jets.pdf、lim_layers.pdf |
| lim_nodes.json | 两个脚本共用的节点数据 |
