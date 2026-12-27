# 活动方向的放大数一定为整数

## G2681a　把有理幂消去一次

在 G2680 的 $s\ge2$ 情形，置
$$
              L(z)=\sum_{j\in\mathcal A}
                       r_j\prod_{k\in\mathcal A,\ k\ne j}(z-\alpha_k).
$$
首系数为 $\sum_{\mathcal A}r_j=sR$，故次数为 $a-1$，且在每个活动方向非零。将 (2680) 第一式求导再除以第二式，有
$$
           Q^{s-1}=C_4 L(z)
                  \prod_{k\in\mathcal D}(z-\alpha_k)^{1-r_k},
                          \qquad C_4\ne0 .                    \tag{2681}
$$
这些等式可以沿避开有限点的路径继续，因为右边只有多项式和有理幂。也可从 $Q=Q^s/Q^{s-1}$ 直接继续，同时避开 $L$ 的零点。

## G2681b　考察任一活动点

固定 $j\in\mathcal A$。在它附近，(2681) 的右端可延拓为不消失的全纯单位，因此所选 $Q$ 在此也是全纯单位。由 (2680) 的第二式，$Q'$ 的零阶为 $r_j-1$，必为整数。所以
$$
               \boxed{\quad \sigma\mid xP_j
                              \quad(j\in\mathcal A).\quad}    \tag{2681a}
$$
这里 $x=u_i$ 为指定分裂深度的归一化整数。等式 (2680) 的第一式现在给出一个真正的多项式
$$
           A(z)=Q^s=1+C_2\prod_{j\in\mathcal A}(z-\alpha_j)^{r_j},
                       \qquad \deg A=sR .
$$
没有先假定 $Q$ 单值。
