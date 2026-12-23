# 去掉方程中的负幂

## G1033a　每条边的一组未知量

对非首结点 $y$、$k=n_y$，增加变量 $m_{y,h}$，$0\le h\le k-2$。目标是使
$$
            \mathcal M_y(w^h)=t^{(k-2-h)\delta}m_{y,h} .
                                                               \tag{1033}
$$
从树底向上，用 (1032) 的右端定义 $\widehat{\mathcal M}_x(p)$。对 $h\le k-2$，把 $t^{(h+2-k)\delta}\mathcal M_y(w^h)$ 直接换成 $m_{y,h}$；对 $h>k-2$，保留正幂并把 $\mathcal M_y$ 换成已定义的 $\widehat{\mathcal M}_y$。叶端结点只有 $\mathcal E$。这样定义的式子全部正则，且只需次数至多 $N-2$ 的测试多项式。

列方程，非首结点取 (1033) 并在左边加帽。首结点取
$$
         \widehat{\mathcal M}_o(z^h)=\gamma\,{\bf1}_{h=N-2}
                                  \quad(0\le h\le N-2) .
$$
这些方程成立时，再由树底向上归纳，全部加帽量都等于原式。因为 $B_o+(N-1)R_o=Me$，就得到 (1027)。

## G1033b　零阶的方程

在结点内省略下标，令 $\lambda=c_{j_x}U_{x,j_x}|_{t=0}$。对 $\deg p\le n-2$，零阶系统为
$$
       \lambda[z^{-1}]pF^{\theta-1}
             +\sum_{i,h}p_{u_i,h}m_{y_i,h}
                   =\Gamma[z^{n-2}]p,                        \tag{1033a}
$$
其中 $0\le h\le k_i-2$，没有继续的簇略去。首结点 $\Gamma=\gamma$，其余为母方程中传下的 $m_{x,n-2}$。
