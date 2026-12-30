# 余式没有共同二次因子

## G4609a　两项相差两份最小正权

沿 G4608，以 $w$ 为 [G4464](../digit-edges-20261230/symbol73.md) 的权，$w(F)=w(G)$。逐项计算得
$$
 \begin{gathered}
   w(R)-w(F)=5/11,\quad \widehat R=y^3+3y^2+10,\\
   w(W)-w(F)-w(G)=5/11,\qquad w(K)=12/11 .
 \end{gathered}
$$
所以 $V_4$ 中第二项独占，$w(V_4)-2w(F)-w(G)=10/11$。$\widehat R$ 模 $y^2+3$ 余 $-3y+1$，与 $y^2+3$ 互素。初式乘法性给
$$
                  \widehat V_4\sim(y^2+3)^3(y^3+3y^2+10).
$$
若 $B=\gcd(F,G)$ 在这条边有正长度，则 $\widehat B$ 的任一素因子须在右侧至少四重，矛盾。

## G4609b　反查预期权

本例 $c_0=2,\delta_0=1,\ h_0=6$，[G4587](../punctured-graphs-20261230/digits74.md) 的总精度是 $a=5/11$。从 [G4595](../punctured-graphs-20261230/bound74.md) 只能得到 $2a\le\lambda=12/11$，尚不能排除。上段复核表明，恰因严格小于，$KF^2G$ 在本例不进入最低权。

下面把这个观察推广到任意深度的第一族下边。若 $2a=\lambda$，两个首式可能相消，不能直接用本例的次数推理。
