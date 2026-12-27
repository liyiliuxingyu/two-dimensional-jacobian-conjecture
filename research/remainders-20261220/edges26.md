# 余式的两个边长

## G494a　在长边方向比较

沿用 G493 的符号。每层 $F_j$ 的支撑满足
$$
         i-h\le a-b-1\quad (x^i y^h\in\operatorname{Supp}F_j),
                   \qquad \deg_x F_j\le a-1.                    \tag{494}
$$
取一般 $s$，写 $F(s)=\sum_h f_h(x)y^h$。先把 $U-s$ 视为 $\mathbb C(x)$ 上的 $b$ 次多项式。所有根 $y_\nu$ 都为 $O(x^{-1-\delta})$，$\delta>0$ 可取共同值。沿这些根，$V_\nu$ 有限，$1/U_y=-dV_\nu/dx=O(x^{-1-\epsilon})$，$\epsilon>0$ 也可取共同值。这里和下一节根的单性来自一般 $s$ 的光滑性和没有垂直或水平的整条直线因子。后者也可用 G248a 直接排除。

将 $F(s)$ 再按 $y$ 除以 $U-s$，小于 $b$ 次的余式记为 $G$。用首系数 $P(x)$ 插值，对 $0\le h<b$，
$$
       [y^h]G=O(x^{a-1-\epsilon-(b-1-h)(1+\delta)})
                   =o(x^{a-b+h}) .
$$
$G$ 的系数只要求是有理函数。还须把消掉的高 $y$ 次项补回。

对 $t\ge b$，$y^t$ 按该除式约成的 $y^h$ 系数为
$O(x^{-(t-h)(1+\delta)})$。先对 $t=b$ 用根的初等对称函数，再逐次乘 $y$ 归纳即得。G493 给 $\deg f_t\le a+b-1-t$，故每个高次项对 $[y^h]G$ 的贡献至多为
$$
      O(x^{a+b-1-t-(t-h)(1+\delta)})=o(x^{a-b+h}) .
$$
因此 $f_h$ 本身也是 $o(x^{a-b+h})$。这是多项式，故 $\deg f_h\le a-b+h-1$。当 $h\ge b$ 时从总次数已得 $\deg f_h\le a+b-1-h\le a-b+h-1$。两式合并，在 $h=b$ 处达到容许的最大值 $a-1$。一般 $s$ 上的消失逐系数传到全部 $F_j$，证明 (494)。

## G494b　在短边方向重新插值

这次把 $U-s$ 视为 $\mathbb C(y)$ 上的 $a$ 次多项式。其首系数是常数倍的 $y^b$，所有根 $x_\nu(y)$ 有界。在 $y=\infty$，取 G493 的 $\beta<1$。固定 $U=s$ 有
$$
           V_\nu=O(y^\beta),\qquad
           1/U_x=d V_\nu/dy=O(y^{\beta-1}) .
$$
此时已经知道 $\deg_x F(s)<a$，故插值直接恢复 $F(s)$，没有要补回的高次项。对每个 $i$，
$$
       [x^i] F(s)
        =\sum_\nu V_\nu
            \frac{[x^i]\big((U(x,y)-s)/(x-x_\nu)\big)}
                 {U_x(x_\nu,y)}
        =O(y^{b+2\beta-1}) .
$$
整数次数给出
$$
     \boxed{\quad \operatorname{Supp}F_j
       \subset\{(i,h)\in\mathbb Z_{\ge0}^2:
                         h\le b,\ i-h\le a-b-1\} .\quad}         \tag{494a}
$$
若 $\beta<1/2$，可再将 $b$ 换成 $b-1$ 作为 $h$ 的上界。这个加强暂时不能对所有高次伴随分量使用。

## G494c　最高层与总维数

G493 已定 $F_k$ 的顶点。由 (494a)，$\deg_x\sum_{j<k}U^j F_j\le ka-1$，关于 $y$ 的次数至多 $kb$。两者都低于 $V$ 的相应次数，因此
$$
                         \deg_x F_k=rA,\qquad \deg_y F_k=rB .
$$
此外，$F_k$ 在差权 $i-h$ 上的最大值为 $r(A-B)$，由 G492 中的严格衰减可知 $U$ 的该首项只有矩形顶点，$V$ 亦然。后一结论可将 G492 中两目标交换后应用。事实上对 $U-s$ 的根作对称函数估计，$h<b$ 时 $y^h$ 系数的 $x$ 次数严格小于 $a-b+h$，而 $h=b$ 时最高项显然唯一。其余 $U^jF_j$ 在差权上均低于 $k(a-b)$，故 $F_k$ 在该权上也只有顶点。

整个 (494a) 允许的单项式数恰为
$$
             \sum_{h=0}^b(a-b+h)=(b+1)(2a-b)/2 .
$$
它包括常数。在本章的推导里没有先假定任何一次矩阵的秩，也没有将 G485 的通用界直接替换为矩形界。
