# 一个同余式同时解开全部节点

## G2602a　消去可能的公因子

仍取 G2593 的 $H_v=\phi_v/\delta$。若 $c$ 是下一真节点，则
$$
                 H_v-H_c=M_c(D_c H_c-D_v H_v)
                               \equiv0\pmod{J M_c}.           \tag{2602}
$$
所以所有 $H_v$ 模 $J$ 同余。但 G2303 给出 $\gcd_v H_v=1$，故每个 $H_v$ 都与 $J$ 互素。由 G2298a 它也与 $M_v$ 互素。

对根 $o$，选整数 $A$ 使
$$
                            H_o A\equiv1\pmod{J t}.
$$
则对所有真节点，$H_v A\equiv1\bmod J M_v$。因为各后继叶数整除父节点叶数，可以沿路径重复用 (2602)。令
$$
                  z_v=\frac{H_v A-1}{J M_v}\in\mathbb Z .
$$

## G2602b　严格的整数等式

对真节点到真节点的每条边 $v\to c$，有
$$
           s_v R'_v z_v
               =\frac{D_c-D_v}{J}+R_c z_c
               =b_c+R_c z_c .                                \tag{2602a}
$$
只须把两侧乘 $J M_c$，用 $H_v R'_v=H_c R_c$，再用 $R_c-R'_v=(D_c-D_v)M_c$。这里等式在整数中成立，尚未按子圈长度取模。把所有相对扭转反向时，各个 $z_v$ 也同时改为负数。
