# 两倍阶加三的全部首面类型

## G6988a　从每个中心值极点出发

在 [G6847](../rotating-centers-20270101/nextrotation102.md) 的假设下，若映射不可逆，取 [G6776](../rotating-centers-20270101/normalizedcenter102.md) 的对称矩形。暂假定
$$
                            B=2e+3 .
$$
有 $e\ge2,\ e\mid p,\ qB\equiv1\bmod e$，故 $3\nmid e$。由 [G6782](../rotating-centers-20270101/poleprice102.md)，中心值函数在有限处有极点。固定一个这样的 $c$，以 $t$ 记旋转中心的极阶，$C$ 为原线次数的归一值。沿 [G6808](../rotating-centers-20270101/centralface102.md) 记分离处的共同底次数为 $D$，中心重数为 $J$，图线所在轨道每根重数为 $\mu$。

由 [G6809](../rotating-centers-20270101/centerbound102.md)，$B>(e+1)C$ 且 $J>C$。故 $C=1$ 或二，$J\ge2$。将 $J\equiv D\equiv3\bmod e$ 与 $J+e\le D\le B$ 合并，得 $J\ge3$。即使 $e=2$，同余允许的一也已由 $J>C$ 排除。

## G6988b　每个轨道只记一个重数

因为 $D-J$ 是正的 $e$ 倍数，[G6840](../rotating-centers-20270101/faceintegers102.md) 只给下表。重数列中每个数对应整整 $e$ 个不同非零根。

| $D$ | $J$ | 非零轨道重数 |
| --- | --- | --- |
| $e+3$ | $3$ | $1$ |
| $2e+3$ | $3$ | $1,1$ |
| $2e+3$ | $e+3$ | $1$ |
| $2e+3$ | $3$ | $2$ |

前三行均有 $C=1$，因为图线重数至少为 $C$。最后一行保留两种 $C$，不预设图线根组中是否还有其他根。
