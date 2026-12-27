# 把有限个 Laurent 系数指定为零

## G1027a　首一多项式的负幂

设 $A\in\mathbb C[[s]][v]$ 对 $v$ 首一，次数 $N\ge2$，并且 $A(0,v)=v^N$。给定
$$
        b(v)=\sum_{j\in\mathcal J}c_j v^{j-N},\qquad
                     \alpha_j=j/N-1>0
$$
为多项式，$\mathcal J$ 只记非零项。定义
$$
     R=\sum_j c_j A^{\alpha_j},\qquad
           B=[R]_{\ge0},\qquad
           M_i=[v^{-1}]v^i R .
$$
这里在纵变量无穷处取首一根，$[\,]_{\ge0}$ 取非负幂。$B$ 是系数在 $\mathbb C[[s]]$ 中的多项式，$B(0,v)=b(v)$。固定 $\gamma\ne0$。若
$$
          M_i=0\quad(0\le i<N-2),\qquad M_{N-2}=\gamma s^e,    \tag{1027}
$$
则
$$
                   J(A,B)=Ne\gamma s^{e-1} .
$$
事实上 $J(A,R)=0$，而 $R-B=\gamma s^e v^{1-N}+O(v^{-N})$。读 $-J(A,R-B)$ 的多项式部分即得，因 $A_s$ 次数至多 $N-1$。

## G1027b　方程数

平移消掉 $A$ 的次高项，不改变指定的首个负幂和之前的零项。故可取 $A$ 首一且中心为零，剩 $N-1$ 个系数，要解 $N-1$ 个方程。与 (1017) 相比，这里要求多个负幂恒等消失。下面证明，指定分离树并满足必要的数值条件后，局部可以解这个较强的方程组。
