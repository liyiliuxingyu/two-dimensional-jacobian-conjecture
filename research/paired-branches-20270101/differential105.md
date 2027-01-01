# 满纵次曲线上的一条典范微分

## G7077a　保持所有正组的高次接触

取任一高度 $t>0$ 的满纵次元素 $P$，在它的几何一般纤维上计算。允许多个光滑完备分量，沿每个分量采用
$$
                         \omega=\frac{dx}{P_y}.
$$
原仿射部分在一般值上光滑，因偏导同时为零的曲线分量上 $P$ 必为常数，孤立点只有有限个。无竖线分量，因 $P(c,y)$ 对所有 $c$ 都非常数。于 $P_y=0$ 的光滑点改用 $-dy/P_x$，所以 $\omega$ 在仿射部分处处正则且非零。

在某底值的第 $i$ 组中，以 $\alpha$ 记 $P=\lambda$ 的一条根。置
$$
        l_\alpha=\sum_{\beta\ne\alpha\text{ 同组}}
                    \big(\rho_i-\nu(y_\alpha-y_\beta)\big)\ge0 .
$$
由 G7075，组内外分解线性因子给 $\nu(P_y(x,y_\alpha))=tE_i-\rho_i-l_\alpha$。零组的 $l_\alpha$ 全为零。

## G7077b　计算微分阶数

若该根所在点对 $x$ 局部次数为 $n_\alpha$，G7040 的计算给
$$
             \operatorname{ord}\omega
                =n_\alpha(\varepsilon_c+tE_i-\rho_i-l_\alpha)-1 .
$$
特别正组在有限底值，$\rho_i=1+SE_i$，故每点的贡献为 $n_\alpha((t-S)E_i-l_\alpha)-1$。符号也可从 $P=F$ 检查，这时 $\omega$ 是 $dG$ 的常数倍，正组的每个点都给负的极阶再减一。
