# 两个次数界只剩一个临界范围

## G3529a　化成四个整数的下界

令 $z=\deg M_*/p$。由 (3527)，有 $z\ge\gamma-l+l/R$。由 $\deg Y=0$，[G3464](../axis-20261229/logarea60.md) 的左侧为
$$
            2\deg M_*+Ap-Bq .
$$
而 $q/p=a\gamma/D$，$B/D\le d/H$，$D\ge H=ad-1$，所以
$$
       \frac{(B+1)q}p
            \le\frac{a\gamma(d+1)}{H}
            =\gamma+\frac{(a+1)\gamma}{H}.
$$
为与外积上界 $p+q-2$ 矛盾，只须证明
$$
                2z+A-\gamma\ \ge\ 1+(a+1)\gamma/H .          \tag{3529}
$$
左边至少为 $\gamma-l+2l/R$，因 $A\ge l$。

## G3529b　三个直接比较

有 $H\ge a(R+1)-1>a+1$。在使用上述下界时，$\gamma$ 每增加一，左边比右边增加得更多。

若 $l\ge2R$，取最小 $\gamma=l$ 比较。由 $3H\ge2(a+1)R$，有
$$
              2l/R-(a+1)l/H\ge l/(2R)\ge1 .
$$
若 $l=R$ 且 $\gamma\ge R+1$，取 $\gamma=R+1$，由 $2H\ge(a+1)(R+1)$ 也得到 (3529)。由 $R\mid l$ 剩下 $l=\gamma=R$。此时只要 $(a+1)R\le H$ 仍成立。

因此唯一需要利用根分布的范围是 $l=\gamma=R,\ (a+1)R>H$。
