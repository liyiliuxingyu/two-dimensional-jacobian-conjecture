# 有限参数上的高重方向如何出现

## G6553a　计算零点上方的极阶

仍取 G6549 的曲线。$X=0$ 上方令 $h=\operatorname{ord}X$，则 $h=1$ 或二，$\operatorname{ord}z=ah/2$。先设 $s=\operatorname{ord}\gamma$ 与 $a/2$ 不同。由 G6552，
$$
        -\operatorname{ord}\mathcal H
                    =h\max\{a/2,a-s\}>0,\qquad
        -\operatorname{ord}y=h\big(1+\max\{a/2,a-s\}\big).
$$
因此每支都有 $-\operatorname{ord}y>h$。这里极轴方向出现在 $r=0$，没有占用任何参数无穷处的常数片。

## G6553b　两个方向只能有一个抵消

若 $2s=a$，则有两个不分歧点，$z$ 的首系数为 $\pm\sqrt{2/c}$。至少一个与 $\gamma_s$ 不同，故仍有极阶 $a/2+1$ 的 $y$。某支匹配时，若 G6550 的下一项 $j$ 存在，$z-\gamma$ 在该支的阶为 $j$，因为 $z$ 的首项后至少再升 $a$。所以 $y$ 的极阶 $a+1-j>1$。

若匹配又无下一项，只余 $a=2$ 的取等情形。这时 $z-\gamma$ 阶为三，故该支 $y$ 有限。另一支的 $y$ 极阶为二。由此看出 [G6364](../conjugate-traces-20261231/highcharge96.md) 的逐分量结论不宜加强成每个分支都必须出现高重极点。
