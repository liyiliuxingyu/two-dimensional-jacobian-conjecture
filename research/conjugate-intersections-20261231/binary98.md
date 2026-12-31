# 二元式的乘积没有公共零点

## G6450a　直接拉回全部系数

取 $K\subseteq F\subseteq L$，令 $H_F=\operatorname{Gal}(\mathcal N/F)$，
$$
               B_F=H_F/H,\qquad k_F=|B_F|=[L:F].
$$
把 $B_F$ 看作 $\Omega$ 的子集，未将它作为商群。设 $x_i=[u_i:v_i]$，其中 $u_i,v_i$ 是 $A_i$ 的两份无公共零点截面。在 $X$ 上作
$$
                   \prod_{i\in B_F}(v_i Z_0-u_i Z_1).
$$
其系数在 $\sum_{i\in B_F} A_i$ 中。任一点上每个一次式非零，乘积仍非零，故无公共零点。在一般点它与 [G6377](../companion-contacts-20261231/coefficientimage97.md) 的齐次最小多项式相同，差一个非零比例。

## G6450b　正规化没有增加基因子

若 $F\cap\mathbb C(x)=\mathbb C$，该态射支配 [G6378](../companion-contacts-20261231/projectivenormal97.md) 的系数像 $\mathcal Z_F$。它提升到 $\mathcal Z_F$ 在 $F$ 中的有限正规化 $T_F$。确实，拉回整体环上整的元素在 $X$ 的每个有关局部环内仍整，而该环正规。于是有态射 $\pi_F:X\to T_F$，次数 $hk_F$，并且
$$
                       \pi_F^*\mathscr A_F=\sum_{i\in B_F}A_i .
$$
无需假定 $F$ 由系数生成。若系数像是一条曲线，G6450a 的公式仍然有意义。
