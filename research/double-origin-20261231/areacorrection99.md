# 插值余项满足一个独立微分方程

## G6575a　取外微分时消掉显含的底坐标

记 $K_*(T)=\sum_{i=0}^{m-2} k_{m-i}h_i T^i$。它的常数项非零且次数等于 $\deg H$。直接用 G6574 微分，
$$
 \begin{aligned}
       dZ_*\wedge dz
        &=\sum_i h_i z^i k_{m-i}(1-b^2)^{m-i-1}\,db\wedge dz\\
        &=(1-b^2)^m K_*(A)\,db\wedge dA .
 \end{aligned}
$$
此处 $db\wedge dz=(1-b^2)\,db\wedge dA$。代回 $Z$ 后
$$
        J\,dx\wedge dy=\frac{K_*(A)}{A^m}db\wedge dA+dG\wedge dz .
$$
因为 $db\wedge dA=-\ell A' dx\wedge dy$，$dG\wedge dz$ 的系数已与 $y$ 无关。

## G6575b　只临时开一次平方根

在函数域 $\mathcal E=\mathbb C(x)(W)$ 中取 $W^2=A$，置 $r=W b$。那么 $z=A-r^2$，$G\in\mathcal E[r]$。用 $A$ 作分离超越元，取 $\partial_A=(A')^{-1}\partial_x$ 在 $\mathcal E$ 中的唯一延拓。$A$ 非常值，$\mathcal E$ 是 $\mathbb C(A)$ 的有限可分扩张，导数常数域仍为 $\mathbb C$。

由于 $dr\wedge dA=W db\wedge dA$，上式给
$$
        dG\wedge dz=(G_r+2rG_A)\,dr\wedge dA,\qquad
                          G_r+2rG_A\in\mathcal E .
$$
只要求右侧与 $r$ 无关，尚未要求它为复常数。
