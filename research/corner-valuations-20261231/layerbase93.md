# 把正幂部分当成独立的角

## G6065a　每个实际层自带一个整数

改用 [G5478](../extra-meridians-20261231/cutoff85.md)、[G5479](../extra-meridians-20261231/staircase85.md) 的层号 $j$。在这一段用 $b_j$ 表示该层分母公倍数，先前的矩形整数 $b_0$ 暂不用。令
$$
  n_j=p b_j,\quad U=Z^{n_j},\quad
  \Omega=UV,\qquad B_j(Z)=\sum_{i\le j} c_{\alpha_i} Z^{b_j\alpha_i} .
$$
首项次数 $(p+q)b_j$，全部指数与 $n_j$ 的公因数是一。确实与首项先取公因数得 $b_j$，再由分母的最小性得到一。此处只考虑有实际曲线的层。

## G6065b　旋转费用

仿 G6052，令 $l_\epsilon^{(j)}=\deg_Z(B_j(\epsilon Z)-B_j(Z))$。则
$$
 \begin{aligned}
 k_j&=\sum_{\epsilon^{n_j}=1,\ \epsilon\ne1}
                      l_\epsilon^{(j)}-n_j^2\\
    &=(pq-p-q+C_j)b_j^2,\qquad
 C_j=\sum_{i=1}^j(1/b_{i-1}-1/b_i)\alpha_i .
 \end{aligned}
$$
这里 $C_j$ 内的 $b_0=1$。首相位不同的 $(p-1)b_j$ 个贡献各为 $(p+q)b_j$，其余用 [G5480](../extra-meridians-20261231/commonweights85.md) 的分组。故 $k_j$ 为正整数。原层的末端可用任一 $X$ 极轴核对。由 [G1349](../heights-20261222/allocation41.md)，其完整正幂部分就是 G6049 的 $B(Z)$ 的各个相位，因此 $b_j=t_0,\ k_j=k$。
