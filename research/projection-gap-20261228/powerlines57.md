# 两个目标各自取幂后重算齐次导数

## G3177a　试图提升任意斜率族

保留 G3173 的无公共根条件，改用
$$
       X=P^a,\qquad Y=Q^b,\qquad a,b\in\mathbb Z_{>0},\qquad
       A(U,V)+X B(U,V)+Y C(U,V)=0 .                        \tag{3177}
$$
先假定 $A,B,C$ 对常系数线性无关。此时 $n\ge2$。仍有 (3173a)，把 $P,Q$ 换成 $X,Y$ 即可。$S$ 是非零多项式，只可能有来自 $P Q$ 的素因子。本节更精确地确定这个多项式。

列出 $A,C$ 的每一个公共射影根 $\lambda$，记
$$
    m_\lambda=\min(\operatorname{ord}_\lambda A,
                             \operatorname{ord}_\lambda C).
$$
再列出 $A,B$ 的公共射影根，用 $B$ 代替 $C$ 定义 $m_\lambda$。两表互不相交，记并集为 $I$。对每个 $\lambda$ 取以之为零点的一次式 $L_\lambda$。定义
$$
        D=\prod_{\lambda\in I} L_\lambda^{m_\lambda-1},
         \qquad r=\deg D=\sum_{\lambda\in I}(m_\lambda-1).
$$
因两表都消耗 $A$ 的零点，
$$
                       r+|I|\le n .                          \tag{3177a}
$$

## G3177b　每个素因子的阶

沿 $P=0$ 的任一分量取阶 $\nu$，$P$ 的阶为一，$Y$ 的剩余类超越。选取 $U,V$ 中的单位作分母，则 $S$ 的阶等于该图内对斜率参数取导的阶。若斜率的剩余类不是第一表的根，约化方程为 $A+Y C=0$，其中 $C$ 不消失。若导数也消失，斜率必为非常值有理函数 $-A/C$ 的临界点，故为常数，矛盾。

若斜率趋于第一表中的 $\lambda$，则 $B$ 在该点非零，$A+Y C$ 在局部参数上的最低项恰为 $m_\lambda$ 次，系数是单位，因为 $Y$ 的剩余类超越。因此
$$
      m_\lambda\nu(L_\lambda(U,V))=a,\qquad
       \nu(S)=(m_\lambda-1)\nu(L_\lambda(U,V)).
$$
在整个仿射源上，第一表的 $L_\lambda(U,V)$ 的任一素因子必在 $P$ 内，沿该因子取值即知。第二表和 $Q$ 的证明完全相同，指数用 $b$。没有要求每个表中根都在仿射源出现。唯一分解给出
$$
            S=c_0D(U,V),\qquad S\mid[X,Y],\qquad c_0\ne0 . \tag{3177b}
$$
后一整除用 $(m_\lambda-1)a/m_\lambda\le a-1$ 及另一列的同一估计。
