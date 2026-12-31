# 先独立算一次只余两片的情形

## G6128a　固定一条所选行

沿用 [G6112](../corner-valuations-20261231/matrixbase93.md) 和 [G6122](../corner-valuations-20261231/doubleedge93.md)。设下层次数 $M=a+3$，所选浸入轴的指数为二，有 [G6038](../critical-products-20261231/singletoquot92.md) 的单标记组提升，且同一正幂部分的 $a$ 个共轭在同一实际部分中。下层群在无序片对上传递。则 $a\ge3,\ k_j=1,\ B=a+1$。这里 $B$ 表示这部分的片数。暂不调用盘外轨道的次数表。

若另一同层真轴存在，由 [G6123](../corner-valuations-20261231/residualpair93.md)，它的全部标记在余下的两片中。因此是横截指数二，正规化次数一。设它同一相位有 $c$ 个共轭，负次差的总损失为 $R$。用足够晚的共同截断 $\Lambda$，令
$$
            h=1+n(\Lambda-1),\qquad n=3c .
$$
此行自身的正长度和为 $h-1+R$，因为每个旋转首次分开的差，在每个基准高度上给首差下标除以 $n$。同一高度与自身的长度单独为 $\Lambda-1$。

## G6128b　一次消去自比较

由 [G6124](../corner-valuations-20261231/vertexproof93.md) 的单标号内积，补充行中 $h/2$ 扣去上述长度和的一半，恰为 $(1-R)/2$。有限修正 $\Delta$ 由 [G369](../orbits-20261220/primitive21.md) 为零。两行矩阵因此要求对任意实数 $x$，
$$
                 0\le \frac{x^2}{a+1}
                         +\frac{(a x+c)^2}{a+3}+\frac{1-R}2 .
$$
这里原行的 $1/(a+1)$ 也可由 $2/2-a/(a+1)$ 核对，所用的一次分裂在首负项。代入 $x=-a(a+1)c/T,\ T=a+3+(a+1)a^2$ 得 $(R-1)T\le2c^2$，与 [G6125](../corner-valuations-20261231/saturatedcost93.md) 吻合。
