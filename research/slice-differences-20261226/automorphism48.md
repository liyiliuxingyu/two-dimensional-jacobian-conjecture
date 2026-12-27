# 将一行看成可逆的有理线性算子

## G2002a　只需一个严格最大阶

设 $L=\mathbb Q(\alpha,\beta)$，$\alpha,\beta$ 的阶分别为 $p,q$。其整数格 $\mathcal O=\mathbb Z[\alpha,\beta]$ 以 $\alpha^i\beta^k$ 为基，$0\le i<p-1,\ 0\le k<q-1$。这由素数分圆关系及 $\varphi(pq)=(p-1)(q-1)$ 可知。对一组正整数 $m_i$ 和自同构 $\sigma_i\in\operatorname{Gal}(L/\mathbb Q)$，考虑
$$
                       T=\sum_i \sigma_i/m_i .
$$
若某素数在某个 $m_i$ 的阶严格大于其余各项，则 $T$ 是可逆的有理线性算子。将其乘以分母的最小公倍数，矩阵为整数矩阵。模该素数后只剩一个非零标量乘一个整数可逆矩阵，行列式非零。这里用到每个自同构和它的逆都保持 $\mathcal O$。不要求剩余环为域。

若 $T(w)$ 固定于某子群，则 $w$ 也固定于该子群，因为全群交换，$T$ 与各自同构可交换，且核为零。

## G2002b　把两个坐标分开

由 G1932b、G1937、G1943、G1944a，只须排除矩形情形。设
$$
\begin{gathered}
  \mathcal D(X,Z)=\sum_{x,z}d(x,z)X^x Z^z,\qquad
  R(X)=\mathcal D(X,1),\\
  A(X)=\sum_x A_x X^x,\qquad B(Z)=\sum_z B_z Z^z .
\end{gathered}
$$
仍用 $X,Y$ 表示两个子集，作多项式自变量时另依上下文。令 $S(k)=\mathcal D(\alpha^k,\beta^k)$，则 (1942) 中
$$
            D_u=S(Pu),\qquad
            C_j=q\mathbf1_{q\mid j}A(\alpha^j)
                   -p\mathbf1_{p\mid j}B(\beta^j).
$$
后文只对分母应用 G1998b，指标差 $d(x,z)$ 与其中的素数 $d$ 无关。
