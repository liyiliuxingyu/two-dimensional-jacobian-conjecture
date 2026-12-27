# 连续的加权幂和形成一列倒数

## G2234a　一个自由常数

设 $H_0=h$，$U_0(0)=0$，$1\le j<B$。于是 (2233) 可用 $1\le k\le B-j$。记 $M_a=\sum_{i\in F}U_0(\kappa_i)c_i^a$。则
$$
                  \boxed{\quad aM_a=jM_j
                              \qquad(j\le a\le B).\quad}       \tag{2234}
$$
因为多项式 $(X-1)^k$ 的线性组合包括每个 $X^k-1$，把 G2233b 的微分施于 $U_0(\kappa_i)(c_i s)^j((c_i s)^k-1)$ 并求和即可。这个结论允许非零常数。

若 $jM_j\ne0$，令 $l=\lfloor(B-j)/2\rfloor+1$。矩阵
$$
                  (M_{j+a+b})_{0\le a,b<l}
$$
除以 $jM_j$ 后为正定有理矩阵，因为它是区间 $[0,1]$ 上权 $x^{j-1}$ 的单项式 Gram 矩阵。另一方面按不同的 $c_i$ 分组，每组贡献秩至多一。因此至少有 $l$ 个不同首值使组内的 $U_0(\kappa_i)$ 之和非零。若 $M_j=0$ 但有这种组，由 Vandermonde 得至少 $B-j+2$ 个这种组。

## G2234b　可直接使用的函数

记 $k_0=\operatorname{ord}_0\Phi<m$。任取正整数 $a$，对 $b\ge\lceil a/k_0\rceil$ 有两图正则函数 $L^a w^b$。取最小的 $b$，则 (2234) 给
$$
          t\sum_{i\in F}\kappa_i^a c_i^t
                    \quad\text{在 } ra+\lceil a/k_0\rceil
                                      \le t\le B\text{ 为常数}.
$$
还可用 G2067b 的 $U_*$。事实上对任意 $1\le a\le m$，
$$
        U_a=L^a w+\sum_{1\le k<a}[T^k]\Phi\cdot L^{a-k}
$$
均在第二图正则。故该区间左端可改进到 $ra+1$。
