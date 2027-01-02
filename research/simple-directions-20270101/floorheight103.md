# 从长边和取整得到的公共限额

## G6914a　横向指数至少为二

记长边轴集合为 $I_\infty$。依 [G244](../rulings-20261219/axis18.md) 及 [G248](../rulings-20261219/orders18.md)，
$$
       \sum_{i\in I_\infty} e_i h_i\ge A-B,\qquad
       \sum_{i\in I_\infty} h_i\le B,\qquad e_i\ge2 .
$$
所以
$$
                H\ge H_0:=\max\{A-2B,\lceil(A-B)/2\rceil\}.
$$
后一项来自 $2(e_i-1)\ge e_i$，在长短差相对较小时应予保留。若已知各轴实际指数，直接使用 $H$ 常更强。

## G6914b　无须低次数辅助函数的版本

取 $Z=G$，则 $b=vB$，满足 G6913 的条件，且 $d_F=m$、$a_F\le m$。故
$$
                    m\ge\frac{H+2B}{2B}\ge\frac A{2B} .
$$
如果已知每个高重根的 $T_c$，则由 [G249](../rulings-20261219/outer18.md) 另有
$$
                     a_F\le u\sum_{c\text{ 高重}}(B-T_c).
$$
取与 $m$ 较小者即可。这里只用同一个一般纤维，不把固定 $F$ 的外端数与固定 $G$ 的外端数相等处理。
