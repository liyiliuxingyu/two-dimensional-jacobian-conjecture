# 从有理函数回到分次曲面

## G2277a　有序点对的不可约性

用 $X_0=w^p A(z),\ Y_0=w^q B(z)$ 暂记首式映射的两个输出，取 $pu+qv=1$。在函数域上有
$$
 \begin{split}
       \mathbb C(X_0,Y_0)&=\mathbb C(\mathcal R,W),\\
           W=X_0^uY_0^v&=wA(z)^u B(z)^v,\qquad
       \mathbb C(z,w)=\mathbb C(z,W).
 \end{split}
$$
因变换指数矩阵行列式为一，$W$ 纯超越，原正规闭包添 $W$ 后次数与全部自同构不变。故分次商曲面的几何单值群同为 $A_M$。

特别，
$$
       \frac{A(z)^q B(t)^p-B(z)^p A(t)^q}{t-z}
                           \in\mathbb C[z,t]                 \tag{2277}
$$
不可约。对固定的一般 $z$，其余 $M-1$ 个原像由点稳定子传递置换，故在 $\mathbb C(z)$ 上不可约。又无只依赖 $z$ 的非常数因子，因为任取有限 $z$，分子不恒为零。由 Gauss 引理即得。

## G2277b　比例能恢复第二个点

在 (2277) 的函数域中，令 $\gamma=A(z)^u B(z)^v/(A(t)^u B(t)^v)$。则
$$
             A(t)=A(z)\gamma^{-p},\qquad
             B(t)=B(z)\gamma^{-q}.
$$
由 G2269 得 $\mathbb C(z,\gamma)=\mathbb C(z,t)$。故 $\gamma$ 在 $\mathbb C(z)$ 上次数为 $M-1$。这一点对一般 $z$ 成立，不能直接代入 $z=0$ 推断所有远支的比例两两不同。
