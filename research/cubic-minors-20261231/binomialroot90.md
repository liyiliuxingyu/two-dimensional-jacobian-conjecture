# 取根后的多项式部分

## G5872a　用整组的平均值

固定第 $i$ 层，置 $r=m_i,\ k=D/d_i$。每组 $g$ 的中心 $c_g$ 取组内 $d_i$ 个值的平均。置 $\delta_\alpha=v_\alpha-c_g$。则 $\deg\delta_\alpha=r$，因 $r$ 次系数的旋转平均为零。不同中心的距离次数 $D_{gj}=\deg(c_g-c_j)\ge r+1$。置
$$
                  M=\sum_{j\ne g}D_{gj},\qquad R_i=M+r .
$$
第一式与 $g$ 无关，由旋转传递性。对每个先前的 $m_b$，有 $(d_b-d_{b+1})/d_i$ 个其他组在那里首次不同。

## G5872b　把每项写成一个有理函数

在 $X=\infty$ 取首项为 $X^k$ 的形式根，写作
$$
 \Phi^{1/d_i}=P(X)\prod_g\left(\sum_{n\ge0}
                b_{g,n}(X-c_g)^{-n}\right),\qquad
 P(X)=\prod_g(X-c_g).
$$
各级数来自 $\prod_{\alpha\in g}(1-\delta_\alpha/(X-c_g))$ 的 $1/d_i$ 次幂。因此 $b_{g,0}=1,\ b_{g,1}=0$，且 $\deg b_{g,n}\le rn$，由关于 $\delta$ 的齐次性。

记关于 $X$ 取非负次幂为 $[\,]_{+}$。$G_i=[\Phi^{1/d_i}]_+$ 属于 $\mathbb C[U,X]$，可直接从首一方程作二项式展开看出。计算它只需总阶 $N=\sum n_g\le k$。除 $N=0$ 外都可取 $N\ge2$。
