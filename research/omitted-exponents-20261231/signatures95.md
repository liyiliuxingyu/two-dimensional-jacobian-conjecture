# 用一个活动集区分片

## G6213a　保留所有共轭

取上层片集 $\mathcal X$ 上的全局单值群 $G$，固定一份首相位活动集 $A$。由 [G6131](../residual-sheets-20261231/outsideparameters94.md)，$\varnothing\ne A\ne\mathcal X$。在片集上定义等价关系
$$
     x\sim y\quad\Longleftrightarrow\quad
          \mathbf1_A(\sigma x)=\mathbf1_A(\sigma y)
                                      \quad\text{对每个 }\sigma\in G .
$$
这是 $G$ 不变的分划，因右乘任一群元素仍遍历 $G$。它至少有两类。改用 $A$ 的任何群共轭所得分划相同。改变接入路或首相位只给共轭，见 [G6132](../residual-sheets-20261231/slicetogether94.md)。

在这项构造中，不能只用 $x,y$ 本身是否同时落入 $A$。仅有 $\{A,\mathcal X\setminus A\}$ 一般不会被全群保持。

## G6213b　每一个非单块分划都细化它

取任何至少两块的 $G$ 不变分划 $\mathcal B$，也允许每块为单点。固定一个标号，其所在块的集合稳定子包含点稳定子。由正规闭包中的域对应，该分划正来自一个非平凡中间域的投影，见 [G6101](../corner-valuations-20261231/normalclosure93.md)。G6209 表明 $A$ 是这些块的并。对于同一块中的 $x,y$，任意 $\sigma x,\sigma y$ 仍在同一块，故不能由 $A$ 分开。

所以 $\mathcal B$ 细化 $\sim$ 的分划。反过来 $\sim$ 本身已是至少两块的 $G$ 不变分划。于是它是所有这类分划中唯一最粗的一个。
