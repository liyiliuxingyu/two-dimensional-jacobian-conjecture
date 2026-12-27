# 分歧与平面余长的共同预算

## G2061a　两种参数的统一公式

令 $\mathcal R_C$ 为正规化到像参数线在有限点的分歧总阶。Riemann–Hurwitz 给
$$
        \mathcal R_C=\ell_C+u_C+v_C+2g_C-2 .
$$
将 (2054) 的 $\ell_C$ 加入 (2060a)，注意 $\sigma$ 只取 $1,N$，得到
$$
 \boxed{\begin{aligned}
    \mathcal R_C+2\delta_{\rm fin}(C)
          ={}&\mathcal Q(C)-A_C+(m-1)V_C\\
              &-(\sigma-1)(u_C+(\beta+1)v_C).
 \end{aligned}}                                               \tag{2061}
$$
这给出在不知道亏格和有限支分配时就能算出的整数。若由 G1985、G1988 算出各个有限点分配给本分量的周期 $k$，仅须代入 $\mathcal R_C=\sum(k-1)$，便可同时恢复 $g_C,\delta_{\rm fin}(C)$。例如对于 $\mathcal B$ 曲线，(2061) 保留了 $\beta$ 项。把一个 $N$ 重的远支当成 $N$ 条互异的光滑远支，会使有限余长发生错误。

## G2061b　用图上交长再拆一次

记 $\delta'_C$ 为底曲线正规化后本分量的图在有限点的正规化余长，$\tau'_C$ 为与所有被删分量的图上交长。目标参数的局部不同分支在图中分别计，$\rho_C=\delta_{\rm fin}(C)-\delta'_C$ 是所有 G2024 的余长之和。由 [G1969b](../slice-differences-20261226/companion48.md)，
$$
                 nD_C=\mathcal R_C+2\delta'_C+\tau'_C .
$$
因此若将 (2061) 右侧记为 $W_C$，有
$$
                2\rho_C-\tau'_C=W_C-nD_C .
$$
这两个非负长度的差有确定值。特别当 $W_C<nD_C$ 时，图上本分量与删支必有总交长至少 $nD_C-W_C$。若 $W_C>nD_C$，则 $\rho_C\ge\lceil(W_C-nD_C)/2\rceil$。这里没有要求本分量在一般点之外光滑。
