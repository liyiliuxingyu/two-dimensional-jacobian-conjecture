# 不限旋转的局部多项式空间

## G7032a　普通矩形上的全部圆盘

以下不要求存在旋转。取 [G247](../rulings-20261219/rectangle18.md) 的矩形 Keller 对 $F,G$，纵次 $uB,vB$，$u,v>1$ 互素，$S=u+v$。缩放令 $[y^{uB}]F=a(x)^u$，$a\in\mathbb C[x]$。记目标映射的次数为 $m$。在 $x$ 的每个底值 $c$ 取局部参数 $w^{-1}$，即有限处 $w=(x-c)^{-1}$，无穷处 $w=x$，以 $\nu$ 记 $w$ 的最高指数。

对高重根使用 [G6918](../simple-directions-20270101/verticalgroups103.md)、[G6919](../simple-directions-20270101/verticalends103.md) 的末组，对低重根及无穷使用 [G298](../square-20261219/rows19.md)。每组的中心 $b_i$ 只保留指数严格高于尺度 $\rho_i$ 的项，故在有限分母的 Puiseux 域内。每组含 $u m_i$ 条一般 $F$ 根，$v m_i$ 条一般 $G$ 根。记 $d_{ij}=\nu(b_i-b_j)>\max(\rho_i,\rho_j)$，则
$$
    \sum_i m_i=B,\qquad
     E_i=\nu(a)+m_i\rho_i+\sum_{j\ne i}m_jd_{ij}\ge0 .
$$
普通有限底值采用单组 $b=0,\rho=0,m_i=B,E_i=0$。

## G7032b　要控制整个圆盘

定义 $\nu_i(P)=\nu(P(x,b_i+w^{\rho_i}Y))$，$Y$ 独立，按各系数最高指数取最大值。它是乘法可加的。给整数 $k\ge1$，以 $\mathcal L_k$ 表示所有 $P\in\mathbb C(x)[y]$ 满足
$$
             \deg_y P<kB,\qquad \nu_i(P)\le kE_i
                           \quad\text{在每处每组}.
$$
加宽纵次到 $\le kB$ 时记为 $\mathcal V_k$。有限处总有包含自由有界 $y$ 的原线组，$E_i=0$，故这些空间的全局元素都在 $\mathbb C[x,y]$ 中。
