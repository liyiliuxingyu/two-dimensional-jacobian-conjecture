# 三次方程的精确归一化

## G4063a　保留全部低阶系数

将 $V$ 除以 G4062 的 $c'$ 并将 $U$ 同时乘非零常数。以下记
$$
 \begin{aligned}
           V&=F_0(Q)+QA^2,\qquad F_0'(Q)=a Q^2+h Q+c,\\
           B&=Q+g_1=S+T,\qquad S=(B+A)/2,\quad T=(B-A)/2,\\
       L_0(S,T)&=QS^4-g_3 S^2+\delta S+\alpha .
 \end{aligned}
$$
首行的 $V$ 是缩放后的低次目标，$F_0$ 也随之缩放。仍有 $\alpha\ne0$。此后的行列式全部相对于 $Q,A$。因仿射变换的行列式为常数，调整 $U$ 倍数使
$$
             \operatorname{Jac}(V,U)=8L_0(S,T).
$$

## G4063b　偶式与奇式

设 $D=U-U^\iota,\ E=U+U^\iota$。交换 $S,T$ 时 $A$ 反号，所以
$$
\begin{aligned}
\operatorname{Jac}(V,D)&=
 Q(B^4+6B^2A^2+A^4)-4g_3(B^2+A^2)+8\delta B+16\alpha,\\
\operatorname{Jac}(V,E)&=
                   4A\big(Q(B^3+BA^2)-2g_3 B+2\delta\big).
\end{aligned}
$$
第一式是 $8(L_0(S,T)+L_0(T,S))$，第二式取差。两个右端均有总次数五。整个计算使用多项式等式，故可在 $Q=0$ 或 $A=0$ 直接取系数。
