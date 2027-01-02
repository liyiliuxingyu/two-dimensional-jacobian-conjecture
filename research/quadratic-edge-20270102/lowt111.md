# 恢复两个目标的第一层

## G7549a　把两个自由度分开

将 [G7548](squarekill111.md) 的 $T$ 代入 [G7547](nextedge111.md)，得
$$
 \begin{aligned}
       U_*&=\frac{\tau}{C}(D-pD'),\\
       M_*&=\frac{\tau}{C}\left(\frac{k}{r}A-pA'\right)
                                     -\frac{\lambda}{r}D .
 \end{aligned}
$$
第二式中 $\lambda$ 项的符号可由
$$
             D^2 A'-\frac{k}{r}DD'A=\frac{C}{r}\,p D
$$
核验。分母中的 $p$ 已在多项式环的恒等式中消去。它在零点的值随后按多项式延拓取得。

## G7549b　最高 q 次固定第一个自由度

由 [G7456](../mixed-primitives-20270102/qshape110.md)，$G$ 的最高 $q$ 次系数为 $(1-z)^r$。因此 $U$ 的 $q^{3r}$ 系数与 $D$ 对应系数之比为 $-r$。由 $U_*=U-bD'$，同一比值也适用于 $U_*$。比较上节得
$$
                    \frac{\tau}{C}=\frac{r}{3r-1}
                          =:\kappa,\qquad \epsilon=\frac1{3r-1}.
$$
改用 $F$ 复查，$\kappa(k/r-3k)=-k$。这也给出正确的最高两项之比。
