# 先求对数导数，再恢复真实外积

## G4534a　一般纤维的范数

记 $J_0=A\partial_A L$，其中固定 $z$。由 $g_B=A^r$，
$$
   df\wedge dg=J_1\,dA\wedge dB,\qquad J_1=A^{r-1} J_0 .
$$
置 $N_0(z,v)=\prod_{L=v}J_0,\ N(z,v)=\prod_{L=v}J_1$，均在一般纤维按 $d$ 个点计算。若 $p,Q>0$，由 [G4523](../digit-edges-20261230/lognorm73.md) 的结式计算，
$$
 \begin{split}
   N_0&=p^p(-Q)^Q\prod_{\partial_A L=0}(v-L(A,z)),\\
   N&=\left((-1)^d h_{-Q}/h_p\right)^{r-1}N_0 .
 \end{split}
$$
第一式只计非零有限的临界根，恰有 $d$ 个，含重数。结式中只用 $p,Q$ 与首末系数的比值，不要求 $h_p$ 为常数。

## G4534b　直接复核符号和次数

令 $R=A^Q(L-v)$，$S=A^Q J_0=A R_A-Q R$。根分别为 $Y_i,Z_i$。将 $\prod_{i,j}(Y_i-Z_j)$ 交换次序，得
$$
          \prod_i S(Y_i)=(-1)^{d^2}p^d\prod_i R(Z_i),
                 \qquad \frac{\prod Z_i}{\prod Y_i}=-Q/p .
$$
代入 $R(Z_i)=Z_i^Q(L(Z_i,z)-v)$ 得第一式，因为 $d^2+d$ 偶。这同时复查了前卷 $r=1$ 的常数。$N$ 的关于 $v$ 的最高次是 $d$，其系数还含根乘积的 $r-1$ 次幂，恰是高次图线与双曲线的区别。
