# 两端的权恰好相反

## G897a　一个没有负幂的坐标

在 $(t,X)$ 中，目标为 $X$ 的多项式，系数为 $t$ 的 Laurent 多项式。取其单项式 $t^{-j}X^i$。在 $t=0$ 及 $t=\infty$ 分别用 G896 的图，同权项的 $\xi$ 次数各异，所以
$$
            0\le uj-i\le n,\qquad n=2,\ p .                  \tag{897}
$$
这里上界用 $\mu=1/u$。令
$$
               W=X^u/t,\qquad Q=1/X .
$$
则 $t^{-j}X^i=W^j Q^{uj-i}$，$j\ge0$，所以两个目标都是 $W,Q$ 多项式。写
$$
       U=P(W)Q^2+B(W)Q+C(W),\qquad
       V=R(W)Q^p+D(W)Q^{p-1}+\cdots .
$$
此处 $P$ 为新的一元多项式，不再指 $P(t)$。直接用 $dW\wedge dQ=X^{u-2}t^{-2}dt\wedge dX$ 得
$$
        J_{W,Q}=\kappa W^{c-2}Q^{u(c-1)-2}
                          =\kappa W^{c-2}Q^{p+1} .            \tag{897a}
$$

## G897b　同时比较最高次和最低次

首次分离在 $t^{-cn}$ 给 $X^{kn}(X+\beta)^n$ 乘常数，故 $[W^{cn}]$ 给 $(1+\beta Q)^n$ 乘常数，且均无更高次。这证明 $\deg P=2c,\ \deg R=pc$ 且 $h=-B/(2P)$ 趋于 $-1/\beta$。

由 $i\ge0$，$Q^j$ 的系数至少有 $\lceil j/u\rceil$ 阶零点。故 $P,B$ 均被 $W$ 整除，$R$ 至少有 $c-2$ 阶，$D$ 至少有 $c-3$ 阶。由 $pP'R-2PR'=\kappa W^{c-2}$ 得 $P,R$ 的零阶恰为 $1,c-2$。
