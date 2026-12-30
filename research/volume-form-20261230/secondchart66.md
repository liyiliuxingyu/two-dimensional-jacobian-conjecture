# 改用第四个函数观察体积形式

## G3905a　先证没有 f 的分母

在平移后的环中仍取 $S_1=QD(f)$，并置
$$
                        H=J D(f).
$$
由 (3898) 或 G3891 的外积计算，
$$
          \omega=-H S_1^{-2}\,dS_1\wedge df .
$$
在倒置 $S_1$ 的开集上，$f,S_1$ 给出完整坐标。确实 $1/Q=D(f)/S_1$，故 $W=f/Q^2+\beta/Q$ 及 $WQ=f/Q+\beta$ 都在该环。这个开集光滑，而 $\omega$ 正则，所以
$$
                        H\in\mathbb C[S_1,S_1^{-1},f].
$$
这里不能把原先的 $J$ 对 $W,Q$ 为多项式直接当作无分母的理由。

## G3905b　保留两个独立变量

令 $A,Y$ 的权为 $1,1/k$。由 G3903–3904，
$$
      \operatorname{in} f=A Y^2,\qquad
      \operatorname{in} S_1=Y^m,\qquad
      \operatorname{in} \mathcal J=C(Y^k-b A)^{N/k}.
$$
前两个单项式代数独立，故 $H$ 的 Laurent 展开取首项不会因这一代入而发生不同单项式间的抵消。由 $\mathcal J=m A^a J$，乘以 $D(f)$ 又除去 $m A^a$ 得
$$
               \operatorname{in} H=C_1 Y^{2a}(Y^k-b A)^{N/k}.
$$
末式中的 $\operatorname{in}$ 仍在 $A,Y$ 上计算，下一章改写回 $S_1,f$。
