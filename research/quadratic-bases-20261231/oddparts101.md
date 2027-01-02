# 奇多项式余项由一个复多项式控制

## G6700a　余项的唯一表达式

据 G6697 和 G6699，$\mathcal DG$ 在 $\mathcal E$ 内。若 $G$ 最高次为 $2i+1$，则其首系数对 $A$ 的导数为零，故属 $\mathbb C$。用
$$
       I_i(z,r)=\int_0^r(z+s^2)^i ds,\qquad
                           \mathcal DI_i=A^i
$$
消去该项。代 $z=A-r^2$ 后它的最高系数为 $\int_0^1(t^2-1)^i dt\ne0$。逐次降阶，与 [G6576](../double-origin-20261231/correction99.md) 相同，得唯一表达
$$
                   G=\sum_i p_i I_i,\qquad P(A)=\sum_i p_i A^i ,
                   \qquad p_i\in\mathbb C .
$$
无偶项，故不再有任意底平移。若 $P\ne0$，必有 $\lambda\in\mathbb C(T)$。否则扩域的换片固定 $w,A,z,u,u_*$ 而把 $G$ 变为 $-G$。

## G6700b　总面积方程

因 $A$ 非常数，记 $A'=dA/dT$。比较 $dr\wedge dT$ 的系数，得
$$
       \lambda A'\Phi=1,\qquad
            \Phi=P(A)+\sum_{b,j} k_j h_{bj} W_b^{-2j-1}.
$$
特别 $\Phi$ 非零。以下反复使用 $-\lambda^2=C\in\mathbb C[T]$。它约束的是整个和的零点，不能只检查每个加数的零点。
