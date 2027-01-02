# 首相位处的两组投影

## G6135a　在早段固定平均群

取 [G6112](../corner-valuations-20261231/matrixbase93.md) 的所选行，允许跨层，仍令 $B_i$ 指最外活动片数。对 G6134 的每个共同中心，在 $s$ 张片上作全置换平均，其余片不动。[G6124](../corner-valuations-20261231/vertexproof93.md) 的单标号向量投影后内积为 $1/s-1/M$。[G6116](../corner-valuations-20261231/averages93.md) 的片对向量投影后内积为
$$
                  \gamma(s)=\frac{(M-s)(M-s-1)}{s(s-1)} .
$$
两个不同大小的标记也有同一内积，因在 $s$ 片上的有序不同片对均匀。两种内积都与相位无关，故可在合并局部标记后直接乘 $Q^+$。

## G6135b　和正幂截断以后的段相加

接入 [G6117](../corner-valuations-20261231/diagonal93.md)、[G6124](../corner-valuations-20261231/vertexproof93.md) 的终层负平方分解。不同吹起步骤的差正交，最初模型的负平方非负，故得
$$
\begin{aligned}
      I^*/M+\operatorname{diag}(1/B_i)
          &\succeq(1/s-1/M)Q^+,\\
     \operatorname{diag}(\mathcal A_i)
          &\succeq I^*+\gamma(s)Q^+ .
\end{aligned}
$$
第一式只需片传递，第二式用无序片对传递。特别，第二式中是 $\gamma(s)$，没有再减一。因为从一到终层的基数已经在 [G6117](../corner-valuations-20261231/diagonal93.md) 抵过，早段是在原先未使用的非负余项中再取一次下界。

两式也可加入 [G6123](../corner-valuations-20261231/residualpair93.md) 的补充行，只须对后段按该处改用相应对角与剩余片块，并将早段的矩阵按全部行计算一次。早段只要求标记在整个首相位盘的活动片内。
