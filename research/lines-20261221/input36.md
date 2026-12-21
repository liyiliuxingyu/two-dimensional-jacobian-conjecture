# 两条平行零线的代数输入

## G930a　从一个独立问题开始

取 $m\ge2$，令 $p=2m-1$，常数 $a,\kappa$ 非零。在 Laurent 多项式环 $\mathbb C[W,W^{-1},Q]$ 中设
$$
 \begin{aligned}
   U&=P Q^2+B Q+C=P(Q-h)^2+G,\\
   V&=R Q^p+D Q^{p-1}+E Q^{p-2}+\cdots ,\\
   U_W V_Q-U_Q V_W&=\kappa W^{-m-1}(Q^2-a^2)^m .
 \end{aligned}                                                \tag{930}
$$
各系数只依赖 $W$，$h=-B/(2P),\ G=C-P h^2$。假设在零点，按 $Q$ 的系数理解，
$$
        U=\lambda(Q^2-a^2)/W+O(1),\quad
        V=O(W^{1-m}),\qquad \lambda\ne0 .                     \tag{930a}
$$
在无穷点取 $\deg$ 为最高幂指数，再假设
$$
 \begin{gathered}
      \deg P=2m+2,\quad \deg R=p(m+1),\\
              h\sim\lambda_1 W,\quad\lambda_1\ne0,\qquad
                       G=O(1).
 \end{gathered}                                                \tag{930b}
$$

## G930b　对原问题使用的前提

由 [G892](../single-20261221/more35.md) 第一行、[G902](../single-20261221/twoaxes35.md) 第一行及 [G925–927](../single-20261221/twochange35.md)，在 G660、G716 下，首次分拆 $(1,k)$、$q=u=2$、底多项式只有一个根、无穷处两组中心距离次数一的情形，必得到以上输入。此时 $c=m+2,\ k=2c-1$。下文先不使用其余几何条件。特别，$W=0$ 不对应一整条普通线。
