# 全部高次修正的解空间

## G6576a　按纵次数消项

在 G6575 的微分多项式环，记 $\mathcal D=\partial_r+2r\partial_A$。有 $\mathcal D z=0,\ \mathcal D r=1$。若 $G$ 的 $r$ 次数为 $j$，则 $\mathcal DG$ 的 $r^{j+1}$ 系数为首系数的 $A$ 导数的二倍。因此首系数为复常数，零次时此论证也成立。

对偶次 $2i$，可用 $z^i=(A-r^2)^i$ 消去首项。对奇次 $2i+1$，使用
$$
            I_i(z,r)=\int_0^r(z+s^2)^i\,ds .
$$
积分只表示逐项多项式原函数，$\mathcal D I_i=A^i$。代回 $z=A-r^2$ 后首项系数为 $\int_0^1(t^2-1)^i dt\ne0$，因为被积函数在实区间内部同号。故可以消项并保持导数关于 $r$ 为零次。

## G6576b　分解的唯一性与下降

反复严格降次，所有解唯一写成
$$
                  G=g(z)+\sum_{i\ge0}p_i I_i(z,r),
                  \qquad g\in\mathbb C[z],\quad p_i\in\mathbb C
$$
且只有有限项。唯一性由互异的最高次数。令 $P_*(A)=\sum p_i A^i$，有
$$
             dG\wedge dz=W P_*(A)\,db\wedge dA .
$$
若 $A$ 在 $\mathbb C(x)$ 中不是平方，非平凡换片把 $W,r$ 同时变号，$G,z,b$ 均不变。每个 $I_i$ 是 $r$ 的奇式，故此时 $P_*=0$。若 $A$ 已是平方，还不能用此理由，下一步用底坐标的整性。
