# 把两种外端放到同一个局部坐标

## G2133a　使用真实原平面的坐标

后面只在两处之一计算。令 $T$ 为趋于无穷的坐标，$Z$ 为同时趋零的乘积。局部常数写成下表
$$
 \begin{array}{c|c|c|c|c|c}
    &T&Z& m& J_0& \mathcal L\\ \hline
  \text{低重根 }b& y&(x-b)y&A_b&B-A_b& h-\alpha_b\\
  R\text{ 一次，极端}&x-b&(x-b)y&B&A-B&L
 \end{array}                                                   \tag{2133}
$$
第二行 $b$ 是唯一高重根。设 $\epsilon=-1$ 在第一行，$\epsilon=1$ 在第二行，则
$$
       dU\wedge dV=\epsilon\,dT/T\wedge dZ,\qquad
       pJ_0=d_0\mathcal L,\qquad d_0=N/h .
$$
这里 $J_0$ 是局部首项的整数，不是 G2119 的指数 $J$。由 [G464](../widths-20261220/finite25.md) 和 [G468](../widths-20261220/slice25.md)，
$$
             T^{-pJ_0}U=c Z^{pm}+O(T^{-1}),\quad c\ne0 ,
$$
右侧是 $T^{-1},Z$ 的多项式。两行中 $Z$ 的符号已按上表选择。这两类外端的轴分别是 $J_b$ 和 $I$。

## G2133b　一条轴且没有分数幂分裂

本节至 G2140 假定本组只有一条轴 $D$，令 $a=-\operatorname{ord}_D T$。用 G364 的方法按 $1/T$ 开根，设
$$
           T=\rho^{-a},\qquad
           Z=Q(\rho^a)+\rho^e v,\qquad
           Q(X)=\beta X^k+\cdots,\quad \beta\ne0,\quad
                       1\le ak\le a\deg Q<e .                 \tag{2133a}
$$
这里假定截断不含 $1/T$ 的分数幂，即开根的稳定子阶为 $a$。等价于 $j_D=a$。确实这一图的商阶由 G364 给出，非平凡时是轴上唯一奇点的局部穿孔基本群的阶，使用 $x$ 或 $y$ 计算相同。由 G248b、c 截断非零，且 $(a,e)=1$。第一行满足 $(r_D,s_D)=((k+1)a,a)$，第二行 $r_D=a$。

记轴到像正规化的次数为 $f_D$，简记为 $F$。轴像写为 $\Gamma_D$，本原次数为 $d_0 w_D$。重数与终宽度给出
$$
         pm=aF d_0 w_D,\qquad \mathcal L=eF w_D .             \tag{2133b}
$$
第一式用 G2118 或 G2124b。第二式可用 [G446c](../layers-20261220/pole24.md)，也可直接代入 (2133a)。在 $U(\rho,v)$ 中 $v^{pm}$ 的系数首项为 $c\rho^{epm-apJ_0}$，而 $\rho=0$ 处 $U$ 的次数为 $aF d_0 w_D=pm$，迫使指数为零。
