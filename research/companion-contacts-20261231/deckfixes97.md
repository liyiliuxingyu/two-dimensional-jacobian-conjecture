# 保持目标的对合不能移动切线族

## G6421a　同一个目标像给同一条截面

假设 $R$ 非一次且 $k>E$。设 $c,c'$ 是可应用 G6385 的普通参数，且原线 $x=c$ 和 $x=c'$ 有相同平面目标像。由 [G6339](../conjugate-traces-20261231/ordinarylines96.md)，$P_x(c)=P_x(c')$，其中 $P_x$ 为代数依赖类多项式。由 [G6315](../conjugate-traces-20261231/fixcorner96.md)，$F\subseteq F_{\rm c}\subseteq F_x$。所以相应两条线在 $W_F$ 中的像也相同。

具体地，取 $P_x(X)=P_x(x)$ 的单值局部解，初值 $X(c)=c'$。[G6308](../conjugate-traces-20261231/dependentpair96.md) 给 $Y$ 的仿射一次公式，普通处其系数正则且斜率非零。该对应固定 $F_x$，故固定 $F$ 中在目标环上整的所有元素。取 $x=c$ 后得到相同的 $W_F$ 像。经开浸入和闭包，$\mathcal H_c=\mathcal H_{c'}$。由 $\pi_2$ 满射得 $\ell_c=\ell_{c'}$。

## G6421b　自同构必须在平面上平凡

仍设 $r=2$。若 G6420 的 $\sigma$ 还固定目标函数 $U,V$，它将一般 $\mathcal H_c$ 送到某个一般 $\mathcal H_{c'}$，故两者目标像相同。前段说明 $\bar\sigma$ 逐条固定这族直线。在对偶平面上，该不可约曲线不含于直线，故可选出四个点组成射影标架。射影线性变换固定这四点必为恒等。

于是 $\sigma$ 在 $D_\infty$ 上逐点恒等，因为 $D_\infty\to\Lambda$ 是同构。本章尚允许二重平面自身的换片，但它也逐点固定该边界。
