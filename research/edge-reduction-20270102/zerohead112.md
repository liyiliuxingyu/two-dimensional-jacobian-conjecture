# 把平移参数换成几何上的非零常数

## G7621a　对三次多项式作中心平移

继续取 $x=w_1,y=w_2,z_0=w_3$。记
$$
       P_0=y-x^2/3,\qquad Q_0=z_0-xy/3+2x^3/27 .
$$
于是 [G7610](firstresidues112.md) 的三次式为
$$
             Q(p)=(p+x/3)^3+P_0(p+x/3)+Q_0.
$$
这是对三次式的恒等改写，没有移动原微分式中特殊的根 $p=0$。[G7618](twobytwo112.md) 的 $J$ 即 $3P_0$。

## G7621b　用两个低次系数恢复 d 和 B

由 $g=w^r$ 得 $g_1=rx$，$2g_2-g_1^2=r(2y-x^2)$。代入 [G7551](../quadratic-edge-20270102/twoheads111.md)，
$$
                    d=3b+\kappa x,\qquad
                    B_*=\frac{d x}{3}-2\kappa P_0 .
$$
这里 $B_*$ 是第三张图三次变换的系数。由 [G7449](../mixed-primitives-20270102/xyregular110.md) 在原几何问题中 $d\ne0$，所以 $b=-\kappa x/3$ 不能作为几何解保留。若只问 [G7566](../quadratic-edge-20270102/conditionalgeneral111.md) 的抽象六行方程，可先允许 $d=0$。
