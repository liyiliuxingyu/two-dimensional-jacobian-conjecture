# 剩余雅可比的次数

## G1485a　第三个多项式

在 (1484a) 下，令
$$
      G=P-W^3-\tfrac32 W I,\qquad D=I^2-\tfrac83 WG .
$$
由 (1479)
$$
 G(P+W^3+\tfrac32WI)
                 =H+\alpha Q+\tfrac34 W^2 I^2+I^3 .
$$
第二因子首项为 $2 S^3$。若 $G\ne0$，则 $\deg G\le 2\deg I-B$，因为 $2B<3B$ 且 $\deg I<B$。特别若 $I=0$，必有 $G=0$，与 (1478) 矛盾。

## G1485b　外积恒等式

直接微分，得
$$
 \begin{aligned}
 [P,Q]&=\tfrac32 I[W,I]-2W[W,G]+[G,I]\\
      &=\tfrac34 [W,D]+[G,I] .                              \tag{1485}
 \end{aligned}
$$
$[G,I]$ 次数至多 $3\deg I-B-2\le B-3$，故 $[W,D]$ 次数至多 $B-3$。若 $D$ 有正次数 $d$，因 $B+d-2>B-3$，最高齐次式与 $S$ 的行列式为零。由 G1478b 及 $d\le2\deg I<2B$，必有 $d=B$ 且该式是 $S$ 的常数倍。减去同倍的 $W$ 后比较下一项，得到
$$
               D=c_0+c_1W,\qquad [G,I]=c z^{B-3}.             \tag{1485a}
$$
$D$ 原为常数时同样成立。特别 $G,I$ 均非常数。
