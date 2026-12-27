# 最后一层的完整除子

## G2805a　在 $C$ 上计算 $Y$

置 $b=q(l+k)-1,\ c=ql-1$。由 G2799 至 G2801 及 (2792)，在 $C$ 上
$$
 \begin{array}{c|c|r}
             \text{条件}&\text{点数}&\operatorname{ord}Y\\ \hline
            x=1& h&1\\
            \lambda=\infty,\ x\ne1 & D-h &-b\\
            \lambda=0,\ x\ne\infty &\delta&c\\
            A=0,\ x^q=1& qh(q-1)&l\\
            z=1,\ x\ne0&q\nu&k .
 \end{array}                                                   \tag{2805}
$$
前三行原因和 G2788 相同。第四行由 (2794) 及 G2795，每处 $x-\zeta$ 是局部参数，$z$ 有单零。第五行用 G2798，因 $\lambda$ 对 $x$ 的一阶导数为零，$z-1$ 也是单零。在 $x=0$ 处，$x$ 的阶为 $k$，与 $(z-1)^k$ 抵消。在 $x=\infty$ 处 $xs$ 为单位，$z$ 趋于非零且非一值。全部零极点已计满。

## G2805b　开根亏格

以 $(a,u)$ 表示最大公因子，得
$$
 \begin{aligned}
   2g_{\widetilde C}-2={}&a(2g_C-2)+h(a-1)\\
             &+(D-h)(a-(a,b))+\delta(a-(a,c))\\
             &+qh(q-1)(a-(a,l))+q\nu(a-(a,k)).
 \end{aligned}                                                 \tag{2805a}
$$
表中阶数代数和为零。在 $p=k=1$ 时，$h=1,\ \delta=D-q,\ \nu=D-2$，逐项给回 G2788。
