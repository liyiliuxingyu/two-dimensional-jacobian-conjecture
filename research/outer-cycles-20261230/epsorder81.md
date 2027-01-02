# 复查扰动下的整基与一般基

## G5095a　总行列式的首系数

下方 $\mathbb C[[z,v]]^{\mu_j}$ 在 $\mathbb C[[X,Y]]$ 上自由。先在上方用有限性及两坐标构成正则序列，再对群平均取直和因子，见 [G5039](../ramification-traces-20261230/discformal80.md)。其迹判别式为 $F^{k(e-1)}$ 乘单位，$F$ 为像芽的约化方程。因为一般像点有 $k$ 个横向 $e$ 重点，离开像芽无分歧，而二维幂级数环是唯一分解环。

作 $(X,Y)=(t^m,y(t)+\varepsilon)$ 换底。先用 $\mathbb C[[t,\varepsilon]]$ 上的整基，取 $\varepsilon$ 最低次数项，系数的 $t$ 阶为
$$
                         P=k(e-1)(2\delta_A+m-1).
$$
用到 [G381](../ramification-20261220/polar22.md) 的偏导阶。整基在 $\varepsilon=0$ 下给 $B_0$ 的 $O$ 基，因为取不变元的投影与这次换底交换。

## G5095b　哪里要保留行列式的平方

再到 $K[[\varepsilon]]$ 上，由互补幂等元提升分成轴块及普通块。普通块模 $\varepsilon$ 为可分代数，取 $R$ 的基作模 $\varepsilon$ 的基再提升。轴块同样取 $L'_0$ 的基再提升。可任意提升，因为模 $\varepsilon$ 后成基，且各块是自由模。

设轴块的判别式首系数阶为 $A_0$，普通块的为 $D$。从这两块的基到原整基，换基行列式模 $\varepsilon$ 的 $t$ 阶由 G5091 得 $\tau_0-\lambda_0$。故
$$
                    P=A_0+D+2(\tau_0-\lambda_0).
$$
[G5040](../ramification-traces-20261230/towerdisc80.md) 只比较奇偶，正好不用这个偶数。
