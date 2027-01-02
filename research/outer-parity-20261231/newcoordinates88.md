# 以 $F$ 和移位后的变量作坐标

## G5652a　行列式变换

记 [G4957](../shift-relations-20261230/centerreview79.md) 中的首系数为 $A(w)$，$B_0$ 为其平移函数。令
$$
    \xi=\sqrt A (X-B_0),\qquad L=\sqrt A B_0,\qquad
    V=F+\xi^2,\qquad U=\sum_{i=0}^3 b_i\xi^i .
$$
只在无穷的 Laurent 域取根，符号依 [G5062](../ramification-traces-20261230/halfpower80.md)。由 $F\sim F_t w^t$，$F'\ne0$。将对 $F$ 的导数写成 $\dot{\ }=(F')^{-1}d/dw$。从 $(w,X)$ 到 $(F,\xi)$ 的行列式为 $F'\sqrt A$，所以
$$
  U_\xi-2\xi\dot U
     =\Lambda\left((\xi+L)^4-\frac{4A}{w}(\xi+L)^2
                                     +\frac{16cA^2}{w}\right),
         \qquad\Lambda=\frac{w}{F'A^{5/2}} .
$$
左边对 $F$ 求导时固定 $\xi$。

## G5652b　先精确展开

按 $\xi$ 的各次幂比较，得到
$$
\begin{aligned}
 b_1&=\Lambda (L^4-4AL^2/w+16cA^2/w),\\
 2b_2-2\dot b_0&=4\Lambda (L^3-2AL/w),\\
 3b_3-2\dot b_1&=\Lambda(6L^2-4A/w),\\
 -2\dot b_2&=4\Lambda L,\qquad -2\dot b_3=\Lambda .
\end{aligned}
$$
这些是原有行列式恒等式在新坐标下的必要条件。没有在 $F'$ 的有限零点上约去公因式。
