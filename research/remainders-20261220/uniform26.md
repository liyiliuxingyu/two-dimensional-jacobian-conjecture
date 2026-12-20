# 不预设短边上界的次数限制

## G515a　计入可能发散的常数项

取 $d=1$，写 $H=L_{N,M}$，$h=[\mathbb C(x,y):\mathbb C(U,V,H)]$。在 $y=\infty$ 的全部组上令
$$
 \tau_\alpha=\max\left(\{\lambda_\alpha\}\ \cup\
       \{\lambda_\beta-(e_\beta-d_{\alpha\beta}):\beta\ne\alpha\}\right),
 \qquad \Lambda=\max_\alpha\lambda_\alpha .
$$
则 $\lambda_\alpha\le\tau_\alpha\le\Lambda$，当 $\lambda_\alpha<\Lambda$ 时第二个不等式严格。由 (505a)、G507b，组中全部系数的极阶至多 $\tau_\alpha$，包括可能受到干扰的常数项。这个估计同时适用于 $U=s$ 和 $V=v$，因为两类根在同一组中 $z$ 都有界。在 $x=\infty$ 的各组则一律有界。由 G514c，
$$
 \begin{aligned}
      2h &\le \deg(H|_{U=s})\le q\sum_\alpha m_\alpha\tau_\alpha
                                             \le q A\Lambda,\\
      2h &\le \deg(H|_{V=v})\le p\sum_\alpha m_\alpha\tau_\alpha
                                             \le p A\Lambda .
 \end{aligned}                                                  \tag{515}
$$
根数计数同 G511。还可对每个 Puiseux 共轭轨道先对其总极阶上界取整。这里没有以每个共轭根为一个不同的曲线点。

## G515b　只用矩形参数

由 $\Lambda<1/S$，已得
$$
                          2h(p+q)<q A .                        \tag{515a}
$$
再取实现 $\Lambda$ 的一组，仍用 G501 的 $C,\mu,d_0$。由 G501a，
$$
           C\le\Lambda+(B-C)(1-S\Lambda-d_0).
$$
因 $C\ge1,\ d_0\ge1/A$ 且 $1-S\Lambda-d_0>0$，
$$
         1\le\Lambda+(B-1)(1-S\Lambda-1/A).
$$
联立 (515) 得
$$
          \boxed{\quad
             2h\big((p+q)(B-1)-1\big)
                          \le q\big(A(B-2)-(B-1)\big) .\quad}   \tag{515b}
$$
若已知哪一根提供最大值，可保留该根的 $A_\xi,C$ 及实际斜率。右侧的 $A$ 来自总根数，不可未经证明就将所有出现的 $A$ 都换成 $A_\xi$。

这是对 G247 的任一归约矩形给出的必要条件，不使用 $B\le S$。它和 (514b) 约束不同的量。若 $B\le S$，还可直接结合 (514b) 与前卷的映射次数上界。上述所有证法都仍允许 $A,B$ 同时增长。
