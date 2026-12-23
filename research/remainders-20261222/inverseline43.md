# 把原直线收回有限坐标

## G1571a　反向变换

沿用 G1570。令
$$
 \begin{gathered}
       z=1/w,\quad T=z^3(u-F),\qquad
       F=a z^{-1}+ b z^{-2}+ c z^{-3},\\
       c=\beta,\quad b=\kappa,\quad
       a=-\kappa(d+\beta^2/\gamma).
 \end{gathered}                                                \tag{1571}
$$
在 $z\to0$、$u$ 自由时，$Z=z^{-1}+d+\beta^2/\gamma+O(z)$，故
$$
         t+\kappa/Z=O(z^3),\qquad X=1/Z,\quad
                          Y= Z^3(t+\kappa/Z)
$$
均正则。于是 $P,Q$ 是 $u,z$ 的多项式，因为换元只可能产生 $z$ 的负次幂。对每个 $T^i w^j$ 有
$$
      T^i w^j=z^{3i-j}(u-F)^i ,
$$
总次至多 $4i-j$。由 (1570)，两目标总次恰为八和三。各自的 $u^8,u^3$ 系数非零，且最高部分中 $u$ 的幂至少为二和一，因 $4i-j=n$。把 $Q$ 的 $u^3$ 系数归一为一，缩放 $P$ 使
$$
              [P,Q]_{u,z}=z^7(u-F)^2+l z+m,\quad m\ne0 .     \tag{1571a}
$$
这使用了 $[T,w]_{u,z}=-z$，归一之前右边的整体系数为 $-\lambda/\gamma$。此处 $b\ne0$。

## G1571b　三次式的一项关系

记 $Q_3=u^3+A u^2z+Buz^2$。若 $B=0$，则 $Q_3,P_8$ 都被 $u^2$ 整除，最高外积被 $u^3$ 整除，与 $z^7u^2$ 不合。因此 $B\ne0$。又 $Q$ 中 $u^0 z^1$ 只能由 $B z^2 (u-F)$ 给出。事实上 $i=0$ 只有非正 $z$ 次幂，若 $i\ge2$，取常数项后的 $z$ 次数至多 $3-2i<0$。减去 $Q$ 的常数，得到
$$
            Q=u^3+A u^2z+Buz^2+C u^2+Duz+Eu-Ba z .           \tag{1571b}
$$
由 (1571a)，$a,E$ 不可能同时为零。这比只保留两个总次数多出一条约束。
