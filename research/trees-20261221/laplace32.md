# 从链反算底坐标的接触

## G714a　一个显式公式

令 $\ell_0=\lfloor w/h\rfloor$，记
$$
             \rho_j=\ell_0+\sum_{a<j}\frac1{n_a n_{a+1}} .
$$
与 (713a) 相比，这次分子没有 $D_a$。则
$$
   \boxed{\quad
             C_{ij}=R_iR_j\rho_{\min(a(i),a(j))}
                          +\mathbf1_{i=j}\frac{R_i}{n_{a(i)}} .
        \quad}                                                \tag{714}
$$
证明时令 $B$ 为选择矩阵，第 $i$ 列是第 $a(i)$ 个单位向量。记 $J=\operatorname{diag}(n_{a(i)}/R_i)$。由 (706b)、(709) 有
$$
 C^{-1}=J-B^{\mathsf T} F B,\qquad
        F=G^{-1}-\frac{A A^{\mathsf T}}{hw},
                  \qquad A=(A_1,\ldots,A_d)^{\mathsf T}.
$$
这里对角项用 (709a)，非对角用 (709)。由 $G^{-1}$ 的第一列是 $A/h$ 且 $A_1=w_0$，当 $\ell_0>0$ 有
$$
             F^{-1}=G+\ell_0^{-1}{\bf e}_1{\bf e}_1^{\mathsf T}.
$$
所以 $F^{-1}-B J^{-1}B^{\mathsf T}$ 是 G712a 的 $H$ 在左上角加 $1/\ell_0$。两侧乘 $\operatorname{diag}(n)$ 后，其二次型为
$$
                 \frac{x_1^2}{\ell_0}
               +\sum_{a<d} n_a n_{a+1}(x_a-x_{a+1})^2 .
$$
从首项和逐项差还原各坐标，逆矩阵第 $a,b$ 项为 $\rho_{\min(a,b)}$。因而
$$
     C=J^{-1}+J^{-1}B^{\mathsf T}
          (F^{-1}-B J^{-1}B^{\mathsf T})^{-1}B J^{-1}
$$
正是 (714)。矩阵式由相乘即可核验。$\ell_0=0$ 时，先固定 $G,n,J,B$，将 $w$ 改为 $w_0+\varepsilon h$，右边首项改为 $\varepsilon$，再令 $\varepsilon\downarrow0$。两侧有限，乘积恒等式保持，故不需对奇异的 $F$ 求逆。

## G714b　无任意的符号抵消

两个不同分量之间，$C_{ij}/(R_iR_j)$ 是相应两个位置中较早一个的 $\rho$。和 (709) 配合，给出两张表在非对角处的直接公式。特别 $C_{ij}\ge0$，且 $m_i'm_j'$ 整除 $C_{ij}$。后者仍用实际截断的结式，不能仅从有理表达式的非负性得出。这里控制的是组间总接触，下一章在有普通直线时把它读成单个首幂。
