# 迹的中间系数全部为零

## G2221a　对指数取二阶差分

假定 $N\nmid H_0,\ D(1)\ne0$。则对 $1\le j\le B$，
$$
 \boxed{\qquad
        T_j(s)=A s^j+A_{j0},\qquad
        A=\sum_{\rho\in I}D(\rho)/D(1)=a_0+S_1 .
       \qquad}                                               \tag{2221}
$$
最高次系数已经由 G2220 确定。记 $y=-x/\alpha=1/w_E$，
$$
           Q_i(V)=\sum_{k=0}^i A_{ik}y^{i-k}V^k,\qquad
           B_j(V)=Q_j(V)-2Q_{j-1}(V)+Q_{j-2}(V)
$$
其中 $2\le j\le B$。对 (2219a) 作相同的差分，近支项成为
$\sum_\rho V_\rho^{j-2}(V_\rho-1)^2$，从 $2H_0$ 阶才可能出现。又有 $2H_0<\beta$，因为 $3H_0\le K(Nr+1)$ 且 $\beta=NrK+Nn+1=K(Nr+1)$。故
$$
              B_j'(1)(V_1-1)
                    \in \mathbb C[[x]]+u^{2H_0}\mathbb C[[u]] .
$$
若 $B_j'(1)$ 非零，其关于 $y$ 的次数至多 $j-1\le B-1$。于是乘积首项阶为 $H_0+N\operatorname{ord}_y B_j'(1)<2H_0$，且不被 $N$ 整除，矛盾。

## G2221b　恢复全部多项式

因此 $Q_j'(1)=2Q_{j-1}'(1)-Q_{j-2}'(1)$。又 $Q_0'(1)=0,\ Q_1'(1)=A$，归纳得 $Q_j'(1)=jA$。按 $y$ 逐项比较，
$$
                 k A_{jk}=0\qquad(1\le k<j\le B).
$$
特征零给 (2221)。对 $B=1$ 无中间项可证。这个证明只忽略二次及以上的修正项，没有假定 $2H_0$ 本身仍为非整幂阶。
