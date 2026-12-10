# 式 (29)（`eq:Sr0`）的独立核对

> 记号对照（2026-12-01）：论文现将电磁势扰动记为 $\mathcal A$（一阶 $\mathcal A^{(1)}$，二阶 $\mathcal A^{(2)}$），远区数据 $e$ 记为 $E^{\rm eff}$，荷质比写作 $|q|/M$。本文件是历史记录，保留原记号：$a\to\mathcal A^{(1)}$，$b\to\mathcal A^{(2)}$，$e\to E^{\rm eff}$。

2026-12-01，Codex 完成，CC 存档。核对前依赖图节点 `Sr0` 为 🟡（由 Hadamard 展开手算，只有我们算过），核对后升为 🔵。

## 范围

ZP（Zimmerman–Poisson 2014，Phys. Rev. D 90, 084030，arXiv:1406.5111）没有把这五个 $r^0$ 分量直接列成式 (29)。Codex 以 ZP 公布的奇异势通式 (6.19) 与电真空 Hadamard 系数 (8.4)、(8.18)–(8.19) 为输入，在 Fermi 同时面上独立取出 $r^0$ 阶，降指标并作迹反转。这一步独立于我们的计算；ZP 的 Hadamard 系数本身没有重新推导。

## 约定换算

$m\to M$，$e\to q$，$b_\alpha\to a^{\rm S}_\alpha$。ZP 与本文同为 $(-,+,+,+)$ 号差、相同的 Einstein–Maxwell 归一化和 Lorenz 规范。ZP 的引力变量是迹反转场 $\gamma_{\mu\nu}$，用 $h_{\mu\nu}=\gamma_{\mu\nu}-\tfrac12g_{\mu\nu}\gamma$ 还原。$F_{i0}=E_i$，$F_{ij}=\epsilon_{ijk}B_k$，势与电荷不需再翻转符号。

## 推导要点

同时面上取 $\rho=r$、$\hat r=0$、$\sigma^i=-rn^i$。保留 $r^0$ 项时，光锥距离因子为 $1-\tfrac12r\,a\cdot n$，时间方向平行移动因子为 $1-r\,a\cdot n$。代入后、施加运动方程之前：

$$
\begin{aligned}
h^{\rm S}_{00}|_{r^0}&=3M\,a\cdot n+2q\,E\cdot n, &
h^{\rm S}_{0i}|_{r^0}&=2q(B\times n)_i,\\
h^{\rm S}_{ij}|_{r^0}&=-4qE_{(i}n_{j)}+(2qE\cdot n-Ma\cdot n)\delta_{ij},\\
a^{\rm S}_0|_{r^0}&=-ME\cdot n-\tfrac12q\,a\cdot n, &
a^{\rm S}_i|_{r^0}&=M(B\times n)_i .
\end{aligned}
$$

再用零阶条件 $M\boldsymbol a=q\boldsymbol E$，逐项得到式 (29)。

## 结果

| 核对项 | 结果 |
|---|---|
| $h^{\rm S}_{00}$：$5q\,E\cdot n$ | 一致 |
| $h^{\rm S}_{ij}$：$X^D+X^F=qE$ | 一致 |
| $h^{\rm S}_{ij}$ 中 $-4qE_{(i}n_{j)}$ 与 $q\delta_{ij}E\cdot n$ 的分配 | 在 ZP 的 Lorenz 规范下一致 |
| $h^{\rm S}_{0i}$：$2q(B\times n)_i$ | 一致 |
| $a^{\rm S}_0$：$-(M+q^2/2M)E\cdot n$；$a^{\rm S}_i$：$M(B\times n)_i$ | 一致 |

$a^{\rm S}_0$ 中的附加项确为 $-\tfrac12q\,a\cdot n=-q^2E\cdot n/(2M)$。正文说它来自“Coulomb 势乘红移因子”抓住了来源；更精确地说，系数是 Coulomb 奇异项的光锥距离因子、平行移动和 Fermi 坐标下降指标共同作用后的净值。
