# 用竖线差商直接复算导子方程

## G2503a　三变量结式的额外幂

令 $z$ 为独立变量，$\xi,\upsilon$ 为目标坐标。取
$$
 \mathcal Q(\xi,\upsilon,w)=
       \operatorname{Res}_z(X(z,w)-\xi,\ Y(z,w)-\upsilon).
$$
则有常数 $c\ne0$ 使
$$
                   \mathcal Q=c w^{ib}\mathcal P(\xi,\upsilon;w).
                                                               \tag{2503}
$$
事实上 $\mathcal Q$ 在曲面上恒零，故可被 $\mathcal P$ 整除。在 $w\ne0$ 上没有 $z$ 的首项消失，结式只在同一点给出两个目标时消失。因而除去 $\mathcal P$ 的幂后，剩余因子只能是 $w$ 的幂。由 G2246 一般竖线的参数化本原，对一般 $w,\xi$，$X=\xi$ 的 $a$ 个根给出 $a$ 个不同的第二坐标。因此 $\mathcal P$ 在结式中只出现一次。

## G2503b　由权数求指数

给 $\xi,\upsilon,w$ 权 $p,q,1$。结式中对两组系数的次数为 $b,a$，关于 $z$ 的指数加权和为 $ab$，所以最高可能权为
$$
                bp+aq-rab=M+ib .
$$
最高权的结式直接用两个首式得到，它非零，因为独立目标不能恒在同一条参数曲线上，也可看 $\upsilon^a$ 的系数为 $(-1)^a w^{ib}$。由 G2502 的 $\mathcal P$ 权即得 (2503)。
