# 倒数第二个矩恰给方向

## G1137a　两个独立导数

对 (1136a) 中任一坐标，直接计算给
$$
       s\partial_s=R s^{-\delta} v\partial_t+
                                \frac{AB}{R}s^\delta t\partial_v ,
                                                               \tag{1137}
$$
此式表示作用在 $P(X,Y),Q(X,Y)$ 上。故在固定 $Y_*=U^{1/n}$ 时
$$
 \begin{aligned}
       \partial_t V|_{Y_*}&=-K/U_v,\\
       s\partial_s V|_{Y_*}&=-K R s^{-\delta}v/U_v .
 \end{aligned}
$$
反解 $v=Y_*+O(Y_*^{-1})$。由中心化，第二式的右侧在 $Y_*^{1-n}$ 上无项。于是 $V$ 的全部 $Y_*^l$ 系数在 $l\ge3-n$ 时不依赖 $s,t$，合成 $H_*$。$2-n$ 次系数为 $KR s^{-\delta}/(n\delta)$ 加常数，$1-n$ 次系数为 $-Kt/n$ 加常数。

## G1137b　旋转消去两个常数

令 $\xi^R=1$，则把 $s$ 换为 $\xi s$ 等价于 $(t,v)\mapsto(\xi^A t,\xi^B v)$。标记开根 $Y_*$ 同时由相应代入后乘 $\xi^{-B}$ 得到。对 $V$ 的 $Y_*^l$ 展开比较，若系数恒为非零常数，则 $\xi^{Bl}=1$，故 $R\mid l$。同样比较两个变系数的常数部分。因 $R\ge3$，$R$ 不整除 $2-n$ 或 $1-n$，它们的常数部分均为零。

这证明 $H_*$ 的全部下标是 $R$ 的倍数。改写成 $v$ 的系数得 (1135)，且
$$
        \boxed{\quad \sigma=-\frac{KR}{n\delta}s^{-\delta},
                              \qquad \tau=Kt/n .\quad}         \tag{1137a}
$$
