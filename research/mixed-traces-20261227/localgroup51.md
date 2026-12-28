# 单轴局部盘的完整置换群

## G2306a　核内的位移

仍假定 $t>1$，置 $C_\delta=\mathbb Z/\delta$。由 G2303，与实际群交换的同一个 $\delta$ 阶旋转给每块标号，故实际群 $G$ 嵌入 $C_\delta^{n_2}\rtimes G_*$，投到 $G_*$ 为满射。一条轴点经线 $\tau$ 在组上为 $E$ 轮换，其位移和 $a_\tau$ 必生成 $C_\delta$，因为组外逐点不动，组内合成一个 $e=\delta E$ 轮换。于是 $\tau^E$ 是 $E$ 元支撑上各坐标同为 $a_\tau$ 的向量。

由 G2305 与 $E<n_2$，同 G2301 得核内含全部坐标和为零的平移。模去这些平移，只需计算 $C_\delta\times G_*$ 中的像。导群给 $\{0\}\times A_{n_2}$，因为投影满且 $E$ 奇时 $n_2\ge5$。再模去此交错群，若 $E$ 奇即余整个 $C_\delta$。若 $E$ 偶，经线给 $(a_\tau,1)$，末位记奇偶性。当 $\delta$ 偶时每个 $a_\tau$ 都是奇数，一个这样的元素即可生成同奇偶的子群。当 $\delta$ 奇时一个即可生成直积。

## G2306b　精确结果

在 G2294 的单原始轴局部块上，$t=1$ 时群为 $e$ 阶循环群。$t>1$ 时
$$
 \boxed{
 G=\begin{cases}
   \{(v,\sigma)\in C_\delta^{n_2}\rtimes G_*:
     \sum v_i\bmod 2=\operatorname{par}(\sigma)\}
                                  &2\mid\delta,\ 2\mid E,\\
   C_\delta^{n_2}\rtimes G_*       &\text{其他情形}.
 \end{cases}}                                                 \tag{2306}
$$
这与 G321 形式相似，循环因子的来源则由 G2298–2303 的逐层比较给出。
