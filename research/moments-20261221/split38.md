# 将两批矩分开

## G1090a　一个有限截断

在 $z=\infty$ 展开
$$
       D=\tfrac83 s^{-d}\big(H(Y)-W^3-\tfrac32 W R\big).
$$
以 $f(B)=B/2-B^3/6$ 记第二项的分子，由二项式展开得
$$
        D=\frac{B^2-1}{P}+\epsilon\frac{f(B)}{P^3}
                                  +O(\epsilon^2) .             \tag{1090}
$$
更准确地，$\epsilon^j$ 的分子是 $B^{j+2}$ 和 $B^j$ 的常数线性组合，分母为 $P^{2j+1}$。对应的最高 $z$ 次不超过 $(1-j)d-j-2$。故每个指定 $z$ 系数只用有限个 $j$，而且是全部未知数和 $\epsilon$ 的多项式。特别
$$
             V=W^3+\tfrac32 W R+
                  \tfrac38 s^d[(B^2-1)/P]_{\ge0} .
$$

## G1090b　正则的方程组

要求 $[z^{-i}]D=0$ 对 $1\le i\le 2d-2$。等价地在 $\epsilon\ne0$ 处可写
$$
 \begin{aligned}
      [z^{-i}]D&=0                &&(1\le i\le d),\\
      \epsilon^{-1}[z^{-i}]P D&=0 &&(1\le i\le d-2).
 \end{aligned}                                                 \tag{1090a}
$$
因为 $P$ 首一，第二行按 $i$ 递增依次确定剩下的系数。由 (1090)，$P D$ 的 $\epsilon$ 零次项是多项式，故除以 $\epsilon$ 后的方程仍正则。方程数是 $2d-2$，恰与尺度固定后的未知数相同。$d=2$ 时第二行为空。
