# 按所有中心平均根的距离

## G6052a　只在无穷端分解

取 $d=\deg_V H$，$A_*(U)=[V^d]H$。在 $U=Z^n$ 上令 $v_1,\ldots,v_d$ 为关于 $V$ 的根，计重，用无穷处的 Puiseux 级数。记 $\deg$ 为 $Z$ 的最高指数，零级数取负无穷。以 $b_\zeta=B(\zeta Z)$ 表示各个中心，$\zeta^n=1$。由 G6049，中心两两不同，令
$$
       l_\zeta=\deg(b_\zeta-b_1)\ge1\quad(\zeta\ne1),\qquad
       l_1=-\infty,\quad
       s_i=\min_\zeta\deg(Z^n v_i-b_\zeta).
$$
若选出达到最小的中心 $b_\eta$，则
$$
        \deg(Z^n v_i-b_\zeta)=\max(s_i,l_{\zeta/\eta}).
$$
不等时由最高次决定，相等时由最小性的另一方向保证。

## G6052b　不假设所有根在同一处

以 $Z,W$ 权 $1,\rho$ 对 G6051 的有限和求次数。代入根分解，乘积的首形式非零，故
$$
     D_H(\rho)=n\deg A_*-nd+\sum_{i=1}^d
                      \max(\rho,\deg(Z^n v_i-b_1)).
$$
将 $Z$ 旋转到 $\zeta Z$ 不改变此数，且保留根的多重集，因为 $Z^n$ 不变。故可将式中 $b_1$ 换成每个 $b_\zeta$ 再平均。用上式得到
$$
  D_H(\rho)=n\deg A_*-nd+
        \frac1n\sum_i\sum_{\zeta^n=1}\max(\rho,s_i,l_\zeta).
$$
这也适用于根有重数、$H$ 可约或 $d=0$。
