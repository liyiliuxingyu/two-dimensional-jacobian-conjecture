# 同时插值所有极点的两种符号

## G6699a　按底值分开相加

用 [G6574](../double-origin-20261231/hermite99.md) 的多项式
$$
 B_j(s)=s\sum_{i=0}^{j-1}\binom{2i}i4^{-i}(1-s^2)^i,\qquad
 B_j'(s)=k_j(1-s^2)^{j-1}.
$$
其中 $k_j=(2j-1)4^{1-j}\binom{2j-2}{j-1}$。定义
$$
            u_*=\sum_{b\in S}\sum_{j=2}^{m_b}
                      h_{bj}\frac{B_j(r/W_b)}{(z-b)^j}.
$$
因 $B_j(\pm1)=\pm1$ 且相应差有 $j$ 阶零点，每项给所需主部，不在其他有限 $w$ 处产生极。$u_*$ 对 $r$ 是奇函数，且因 $r/W_b\in J$，有 $u_*\in J$。故 $G=u-u_*\in\mathcal E[r]$ 为奇多项式。

## G6699b　外积中的高次全部消去

在 $\mathcal E$ 上用 $A$ 作分离超越元。写 $\mathcal D=\partial_r+2r\partial_A$，则 $\mathcal D z=0$。由 $W_b^2=A-b$，
$$
         \mathcal D(r/W_b)=(z-b)W_b^{-3},\qquad
         \mathcal D u_*=\sum_{b,j}k_jh_{bj} W_b^{-2j-1}.
$$
因此 $du_*\wedge dz=(\mathcal D u_*)\,dr\wedge dA$。右端系数与 $r$ 无关，即使不同底值的插值项同时存在也成立。
