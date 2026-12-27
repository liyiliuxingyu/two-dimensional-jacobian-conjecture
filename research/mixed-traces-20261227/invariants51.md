# 齐次核不含任何非平凡旋转分量

## G2250a　用两行式重算齐次核

在 G2249 的 $1\le t<p+q$ 内记 $u=p+q-t$。对于任意多项式对 $(C,D_*)$，置
$$
      V=qBC-pAD_*,\qquad W=A'D_*-B'C .
$$
有
$$
 \begin{aligned}
      \mathcal L_t(C,D_*)&=V'+uW ,\\
        \epsilon z^{K-1}C&=A'V+pAW,\qquad
        \epsilon z^{K-1}D_*=B'V+qBW .                        \tag{2250}
 \end{aligned}
$$
第一式由 $q-u=t-p,\ u-p=q-t$，第二行直接消元。若 $\mathcal L_t=0$ 且 $V$ 是首个非零指数为 $j$ 的多项式，$1\le j\le K-1$，则 $W=-V'/u$，而 $A'V+pAW$ 首项阶为 $j-1<K-1$，矛盾。因 $\deg V\le K-1$，非零核向量的 $V$ 必有非零常数项，且 $V(0)$ 唯一确定整个核向量。

## G2250b　按余数取投影

把 $C,D_*$ 的各项按 $z$ 指数模 $s$ 分组。每组余数 $j$ 的右端只含余数 $j-1$ 的幂。若 $j\ne0\bmod s$，对应的 $V$ 没有常数项，故齐次解必为零。对 $1\le t<l$ 逐层归纳。此前各层若均仅有余数零的项，则其行列式只有余数 $-1$。右端给定的幂也只有余数 $Nn\equiv-1$，因为尚未出现 $\phi_k$。故
$$
                A_t,B_t\in\mathbb C[z^s]\qquad(0\le t<l).
$$
这一论证只要求齐次核在给定投影上为零，不依赖线性方程对任意右端满射。
