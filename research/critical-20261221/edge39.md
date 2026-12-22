# 两底值的边界另作一次核查

## G1170a　反查前卷

在 [G905](../single-20261221/many35.md) 下，[G997b](../lines-20261221/several36.md) 已排除 $M=2,\ q=2$。结合 G1169 可以直接排除 $q=2,\ p=3$。以下仅用到前卷双端坐标、普通根条件和两次降阶。重证后两次降阶，另给 $p=3$ 时五阶消元，避免依赖 G993–997 的第三次降阶与参数消元。

取 $q=u=M=2,\ k=2m+3,\ p=2m-1,\ m\ge2$，这几节的 $m$ 使用第三十六卷的记号。由 [G984](../lines-20261221/twoends36.md) 取 $F=t^2-1$，令 $H$ 是重根中心的线性插值，置
$$
     \lambda^2=F,\quad r=(t+1)/\lambda,\quad x=(z-H)/\lambda,
                        \qquad r_+=r,\quad r_-=1/r .
$$
在任一端，暂以 $s=r_i$ 表示这一端的参数，取 $j$ 为另一端。两个目标是 $x,s,s^{-1}$ 的多项式，在 $(x,s)\mapsto(-x,-s)$ 下不变，且
$$
 \begin{aligned}
 U&=P_i(x)s^2+B_i(x)s+C(x)+B_j(x)s^{-1}+P_j(x)s^{-2},\\
 V&=R_i(x)s^p+D_i(x)s^{p-1}+O(s^{p-2}),\\
 J_{x,s}(U,V)&=\kappa_*s^{2m}(1-s^{-2})^{2m+1},\quad\kappa_*\ne0 .
 \end{aligned}                                                \tag{1170}
$$

## G1170b　重新核对次数

沿 [G985](../lines-20261221/ordinary36.md) 记 $h_\pm=\mp 2/(B\beta_\pm)$，$B=k+1$。则 $P_i,B_i,C$ 的次数为 $2k,2k+1,2k+2$，对应首系数 $h_i^{-2},-2h_i^{-1},1$，而 $\deg R_i=pk$。前两项次数来自首式和全根中心化。$h_-/h_+$ 是 $2m+1$ 次单位根，由 [G906](../single-20261221/scale35.md) 的 $F'(b)\beta_b^{k-2}$ 恒定即得。
