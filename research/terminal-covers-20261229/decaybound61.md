# 负权负指数分支的外积矛盾

## G3526a　三个纯幂等次

令 $u_0=\deg U,\ v_0=\deg V,\ t_0=\deg T$。由 G3523b 和 G3524，
$$
         M=\gamma u_0=dl v_0=dk t_0,\qquad
         p+q=u_0+v_0+t_0 .
$$
由 G3525，三个指数 $\gamma,dl,dk$ 均至少 $R+1$。写
$$
   L_*=M-\deg J_*,\qquad
   D_*=M-Au_0-Av_0-(dk-B)t_0=-\rho>0 .
$$
因 $U$ 无重，$\deg J_*\le(1-1/R)Au_0$。从而
$$
\begin{aligned}
    2L_*-D_*&\ge M-(1-2/R)A u_0+Av_0+(dk-B)t_0\\
          &\ge u_0+2(M-u_0)/R\\
          &\ge u_0+2M/(R+1)\ge p+q .
\end{aligned}
$$
第二步用 $A\le\gamma-1$，第三步用 $(R+1)u_0\le M$。

## G3526b　上界仍然适用

在 [G3464](../axis-20261229/logarea60.md) 中，两个棱外次数是 $0$ 和 $j\ne0$，导数是 $\ell J$，常数倍不影响次数。故
$$
         2L_*-D_*=\deg X+\deg Y-2\deg J\le p+q-2 ,
$$
矛盾。于是 $a\ge2,\ \rho<0,\ b<0$ 时不存在有理根。本步与 [G3467](../axis-20261229/arbitraryedge60.md) 相同的是最后的数值矛盾。本组的最低面判别及三个纯幂由 G3519–3525 独立给出，未对有水平棱的多面体使用顶点根次数互异的断言。
