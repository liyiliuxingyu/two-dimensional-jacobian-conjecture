# 补证二次情形的系数整性

## G2202a　第三和第四项足够

在 $d=2$ 仍可能有 $v(\delta)>0$。若如此，$\theta$ 为单位。由 (2198) 展开至 $b,c$ 的一次项，有
$$
 \begin{aligned}
 [t^{N-3}]\mathcal H
   &=-\theta (N-2)a b+
          ((N-3)\theta-a\delta)c+O((b,c)^2),\\
 [t^{N-4}]\mathcal H
   &=-a(\theta+a\delta)c+O((b,c)^2).
 \end{aligned}                                               \tag{2202}
$$
这里余项在整系数理想 $(b^2,bc,c^2)$ 内。为检查，令 $D_k=(x-c/x)(t+b+c/x)^{k-1}$，则 $\mathcal H=\delta D_N+\theta D_{N-1}$，且
$$
      D_k=x t^{k-1}+(k-1)x t^{k-2}b
          +\left((k-1)t^{k-2}-t^{k-1}/x\right)c
          \pmod{(b,c)^2}.
$$
用 $x=t-a$ 展开得到 (2202)。由 (2198a)，两行左侧赋值都严格大于 $L_c$。

## G2202b　排除非整参数

设 $B_v=v(b)$。G2199b、G2201 已给 $B_v,L_c\ge\Delta>\log_2(N-2)\ge v(N-2)$。若 $L_c>B_v+v(N-2)$，则第一行的 $b$ 项唯一赋值最小，且小于 $L_c$，不可能。因此 $L_c\le B_v+v(N-2)<2B_v$，其中 $b=0$ 时直接有 $L_c<2B_v$。第二行的 $c$ 项系数是单位，而余项赋值严格大于 $L_c$，仍矛盾。

故 $\delta$ 必为单位。对 $d=1$ 初始就有 $\delta=1$。由 (2198) 的正幂系数，两个情形的 $F$ 都有整系数，常数项为零。
