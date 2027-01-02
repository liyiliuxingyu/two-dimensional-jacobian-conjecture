# 暂时只用正横次的本层算子

## G7798a　在更大的层号范围内的同一支撑

固定 $i\ge1$。先只在本层未知量中取正指数 $h$ 且 $h\equiv1-3i\bmod n$。这些指数始终对应非负 $s$ 次。即使 $i\ge v$，正指数部分的同余类、次数及维数计数仍和 [G7720](../six-layers-20270102/rowdimension113.md) 相同。

若 $i<S$，则 $L=S-i\ge1$，$3L>2$，且 $3i\le3S-3=nN-1$。于是 [G7738](fixedreverse114.md) 中 $q<N$。[G7713](../six-layers-20270102/auxseries113.md) 至 [G7722](../six-layers-20270102/omitfirst113.md) 的核推导只使用这些不等式及正指数支撑，故原证明同样成立。

## G7798b　在 i 小于 S 时的对偶行

对正横次的输入，核维数仍为 $1+\mathbf 1_{\{n\mid i\}}$，值域仍由 [G7722](../six-layers-20270102/omitfirst113.md) 的一条关系给出。若旧层含常数横次，[G7730](normalizedjet114.md) 的两个上界仍成立，因为零次未增加任何次数上界。[G7734](eulertrace114.md) 的双常数项证明也仍成立。

此时旧层雅可比可能出现 $p^0$。它不影响对偶行，因为 $B_-$ 最高次至多 $-3$，但需要先求出该常数行的方程。见 [G7802](limitatv114.md)、[G7803](originissues114.md)。
