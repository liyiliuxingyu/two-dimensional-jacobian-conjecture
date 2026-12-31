# 在正权处识别所有仍有横极点的片

## G6295a　角点的精确坐标

把矩形顶点系数归一，必要时同时反向缩放第二个目标坐标。按 [G6048](../corner-valuations-20261231/corner93.md) 至 [G6050](../corner-valuations-20261231/symplectic93.md)，取 $\widehat x,\widehat y$，分别等于 $x,y$ 乘首项一的逆坐标收敛单位，有
$$
 \begin{gathered}
 Z=\widehat x^{h}\widehat y^{b_0},\quad W=\widehat x\widehat y,\quad
 U=Z^n,\quad \Omega=UV=B_*(Z)+cW,\\
 nh=D,\quad nb_0=N,\quad
 \lambda=h-b_0>0,\quad c=1/(D-N).
 \end{gathered}
$$
$B_*$ 为无常数项的多项式，所用指数与 $n$ 的总公因数为一。取 $r,s>0$。逆坐标均有正赋值，故形式换元及反换元均可在完备域内取值。

## G6295b　排除另一份中心

若 $d(X)>0$，G6294 给 $d(Y)>0$，在同一个角点有另一份 $Z',W'$，满足 $Z'=\xi Z,\ \xi^n=1$。有
$$
        d(Z)=hr+b_0s>b_0(r+s)=b_0d(W) .
$$
若 $\xi\ne1$，$B_*(Z)-B_*(\xi Z)$ 非零，其次数至少 $d(Z)$。故 $d(W')\ge d(Z)$。但
$$
             \lambda d(X)=d(Z')-b_0d(W')\le0 ,
$$
矛盾。只能 $Z'=Z,\ W'=W$，因而 $d(X)=r,\ d(Y)=s$。这个比较还排除了任意严格介于零与 $r$ 的正次数。
