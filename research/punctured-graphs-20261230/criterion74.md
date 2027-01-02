# 将问题化为对数导数近似

## G4586a　需要两项估计

将 $w$ 通过商的差延至有理函数，初式取商，见 [G4464](../digit-edges-20261230/symbol73.md) 的乘法性。对非零 $D$ 写 $\mathcal L(D)=\theta D/D$。假如对某个正数 $a$，有
$$
 \begin{gathered}
  w(\mathcal L(F)-L)\ge a,\quad L\in\mathbb Q[Z,Z^{-1}],\\
  w(W)\ge w(F)+w(G)+a .
 \end{gathered}
$$
那么只要 $\deg\widehat B>0$，就必有
$$
                            2a\le\lambda .
$$
否则 G4585 的四重整除式中第一项独占，初式除去单项式后给出 $\widehat B^4\mid\widehat F^2\widehat G$。任取 $\widehat B$ 的一个不可约因子，右侧至多有三重，矛盾。$T_0$ 的权为零。

## G4586b　第二项估计怎样从第一项产生

设两个对数导数在严格低于 $a$ 的部分均可由 Laurent 多项式表示，且这两个近似和
$$
                       (u-v)Z/(2T_0)
$$
的低权部分全部指数落在同一长度小于步长的区间。若 $w(W/(2T_0FG))<a$，该商的初式只能是单项式，因为同权两项的次数差必为最简分母的倍数。此时 $\widehat B^3\mid\widehat F\widehat G$，也不可能。

故只要 $\deg\widehat B>0$，两个估计都成立。要证明的宽度限制针对低于 $a$ 的部分，在恰为 $a$ 时尚不能直接使用。这点在比较等号时十分重要。
