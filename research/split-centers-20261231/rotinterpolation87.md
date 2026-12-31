# 为什么低次余式不再产生新余类

## G5637a　插值分母的阶相同

取 $0\ne A(X,Y)\in\mathbb C[X^E][Y]$，$\deg_Y A<d$。$A(X,P_\nu)$ 全部非零，否则旋转给 $d$ 个不同根。它们的 $X$ 阶相同，记为 $w$，且 $h\mid w$。置
$$
       D_\nu=\prod_{\lambda\ne\nu}(P_\nu-P_\lambda) .
$$
各 $D_\nu$ 在旋转下也互相置换，故阶相同。用 $\mathbb C((X))$ 上的插值等式
$$
     A(X,P)=\sum_{\nu=1}^d A(X,P_\nu)
                   \frac{\prod_{\lambda\ne\nu}(P-P_\lambda)}{D_\nu}.
$$

## G5637b　只有一个等阶项

当 $\lambda\ne1$ 时，$P-P_\lambda$ 与 $P_1-P_\lambda$ 首项相同，因为 $P-P_1$ 阶为 $L$。故第一项的分式首项为一。对 $\nu\ne1$，相对于第一项分子，改用 $P-P_1$ 代替 $P-P_\nu$，阶严格上升。分母等阶，故
$$
                   \operatorname{ord}_X A(X,P)=w\equiv0\bmod h .
$$

单独逐项考察 $P^i-P_1^i$ 的最低阶并不足以说明这个结论。$A(X,P_1)$ 中的低次项可能已经相消，插值使误差比较相对于相消后的真实阶进行。
