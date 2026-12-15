# 短文作图脚本

《Can a Theoretical Physics Paper Be Formally Verified? The Case of a Small Charged Black Hole》的九幅图。其中 `lim_setup.pdf`（图 1，物理图像）直接复制自主论文 `papers/charged_bh_motion/figures/setup.pdf`，不由本目录脚本生成。在本目录下运行（`../../../.venv/bin/python 脚本名.py`），图输出到 `../figures/`。

| 脚本 | 输出 |
|---|---|
| lim_fig_fullgraph.py | lim_full_graph_a.pdf、lim_full_graph_b.pdf（全部 97 个节点的依赖图，分两页：一阶部分 53 个节点，二阶与精确解 44 个节点；需要 graphviz 的 dot、tred、unflatten） |
| lim_legend.py | 依赖图共用的图例（六种证据状态的彩色圆点，两行各三项对齐）。图 4、图 7 的图例画在图内顶部，图 3 的图例单独输出为 lim_legend.pdf，在 LaTeX 中放在图上方 |
| lim_fig_fullgraph_labels.py | 97 个节点的英文短标签与配色，供 lim_fig_fullgraph.py 读取 |
| lim_fig_graph.py | lim_eom1_graph.pdf（一阶方程上游的依赖图，需要 graphviz 的 dot 与 tred） |
| lim_fig_schematics.py | lim_questions.pdf、lim_counts.pdf、lim_pipeline.pdf、lim_jets.pdf、lim_layers.pdf |
| lim_fig_workflow.py | lim_workflow.pdf（5.3 节的六步验证流程，读取 lim_fig_schematics_style.py 中的配色和画框函数） |
| lim_fig_modeling.py | lim_modeling.pdf（5.3 节建模层：一句物理的话经三个建模决定变成一条定理，以本文一阶结果为例） |
| lim_fig_schematics_style.py | 示意图共用的配色、box、arrow，从 lim_fig_schematics.py 开头抽出 |
| lim_nodes.json | 两个脚本共用的节点数据 |
