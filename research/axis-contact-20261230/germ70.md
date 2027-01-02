# 光滑曲面上一条光滑的行列式零曲线

## G4224a　对局部问题单独设定假设

在复形式幂级数环 $\mathbb C[[X,Y]]$ 上，$V,U$ 满足
$$
             V_X U_Y-V_Y U_X=R^m E,\qquad m\ge1,\quad E(0)\ne0 .
$$
$R=0$ 是过原点的光滑曲线，$V$ 在此曲线上非常值。减去 $V(0)$，记 $P=V|_R,\ Q=U|_R$，用曲线上的任一形式参数作导数。以下关心
$$
        k=\operatorname{ord} P,\qquad
        \rho=Q'/P',\qquad b_R=\max(0,-\operatorname{ord}\rho).
$$
若 $Q$ 为常数，先约定 $b_R=0$。将 $U$ 换成 $U-H(V)$ 不改变行列式，也不改变 $b_R$，因为 $\rho$ 只减去正则函数 $H'(P)$。

## G4224b　首个非整倍阶

若某个 $H$ 使 $\operatorname{ord}(Q-H(P))=j$，且 $k\nmid j$，则在 $P$ 的 $k$ 次根参数中，$j$ 是 $Q$ 的首个不为 $k$ 整倍数的指数。因此 $Q$ 非常值，且
$$
                       b_R=\max(0,k-j).
$$
若 $b_R>0$，[G4191](../mixed-cubic-20261230/localindex69.md) 给原来 $U$ 的梯度理想余长 $\mu_U=\mu_V-m b_R$。若 $b_R=0$，则只凭 $k,j$ 不能判断原来 $Q$ 的最低项。此时可对减去 $H(V)$ 后的高次目标使用同一余长公式。
