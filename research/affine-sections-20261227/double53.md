# 导子曲线的二重覆盖

## G2477a　连同零纤维的方程

G2476a 的商同构给出短正合列
$$
 0\longrightarrow B_0/(U,V)
 \longrightarrow A_0/(U,V)
 \longrightarrow A_0/B_0\longrightarrow0 .
$$
理由是导子作为两个环的理想相同。于是以 $1,\lambda$ 为 $\mathbb C[w]$ 基，有
$$
           \mathbb C[\mathcal N]=
              \mathbb C[w,\lambda]/(\lambda^2+E\lambda+w h). \tag{2477}
$$
特别 $w=0$ 时也须保留长度二。判别式
$$
          E^2-4wh=-4(wB-CE+3E^2/4)
$$
右侧正好出现 [G149](../seven-20261215/completed10.md) 的配方多项式。

## G2477b　判别式的次数

取 $L=\kappa w^r$ 后的两个原始首式
$$
     A_*=P_p+B_q\kappa+C_{r+1}\kappa^2+\kappa^3,\qquad
     B_*=Q_q+E_{r+1}\kappa+\kappa^2 .
$$
$E_{r+1}\ne0$，由 G2330。在 $\kappa_*=-E_{r+1}/2\ne0$，$B_*'=0$，而 $A_*'\ne0$，否则首式雅可比在非零点消失。这个 $A_*'(\kappa_*)$ 正好是 $wB-CE+3E^2/4$ 的 $2r+2$ 次系数。故判别式次数为 $2r+2$，一般点为两个不同根，整条导子曲线也约化。最后一步可用 (2477) 的自由性将幂零元送入一般纤维。这里没有要求二重覆盖连通。
