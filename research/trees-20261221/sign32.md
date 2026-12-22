# 以一个带符号的整数识别分叉

## G718a　从截面读取体积形式

定义
$$
 D_b=\begin{cases}
            1-a_b/B_t,& b\ne\infty,\\
            \deg P/B_t-1,& b=\infty .
      \end{cases}
$$
特别 $D_b$ 在高重根上为负。取底的参数 $f$ 为 $t-b$ 或 $1/t$，取 $W=fy$ 或 $-y/f$。则 $\omega=(df/f)\wedge dW$，$U$ 作为 $W$ 的 $N$ 次多项式，其最高系数在 $f=0$ 的阶为 $-N D_b$。比较截面与根分量的交点得
$$
                         D_b=v_o+\alpha_o .                  \tag{718}
$$
确实该点可取坐标 $f,\xi$ 使 $S$ 为 $\xi=0$。$W$ 在一般纤维只有这个单极点，写其 $\xi^{-1}$ 项为 $a(f)/\xi$。$a(f)$ 亚纯，$W$ 在这里的其他极因子只能是 $f=0$，可先乘一个 $f$ 的大幂再展开。由体积形式的阶知 $\operatorname{ord}_f a=v_o$，因为 $f^{1-v_o}\xi^2\omega$ 是单位乘坐标外积。于是 $U$ 的 $\xi^{-N}$ 项系数阶为 $N(v_o-D_b)$，另一方面由 (717) 该阶是 $-N\alpha_o$，得证。这个计算允许 $v_o$ 为负。

## G718b　带符号的量

令 $S_b=\sum_{t(D_i)=b}\lambda_i K_i$ 仅计有限正规化上的真轴。沿用 (663) 的 $n_b$，并记 $l_b$ 为给 $b$ 的新增 $V$ 极线条数，$n_\infty=l_\infty=0$。由 G716 及 G663a，各线 $V$ 极阶之和为 $n_b$。令
$$
      T_b=N D_b-q S_b+n_b+l_b .
$$
它为整数。将 (717) 第二行与 $\alpha$ 取内积，结合 (718) 及 $u_i=qK_i$ 或 $1$，得
$$
         \boxed{\quad
         T_b/N=\sum_{j\in\mathcal T}
                         (1-\#\operatorname{child}(j))\alpha_j .
         \quad}                                               \tag{718a}
$$
子结点从根 $o$ 向外数。根的系数是 $1-d_o$，其余是 $2-d_j$。这里新增直线上的负 $\lambda_i$ 导致 $n_b+l_b$ 以正号出现。
