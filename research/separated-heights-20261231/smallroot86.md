# 取第一个共轭组的方程

## G5529a　一个二元多项式

先只给 $\Gamma$，要求 $S_\Gamma$ 含 $q$。$F$ 仍关于 $V$ 首一。赋权 $\operatorname{wt}U=p,\ \operatorname{wt}V=q$，其最高权部为
$$
                   (V^p-\lambda U^q)^d,\qquad \lambda\ne0 .
$$
确实把 $U=T^p$ 的全部根作乘积，首系数在 $p$ 个首相位上各出现 $d$ 次。令
$$
                    K=[F^{1/d}]_{\ge0,V}.
$$
$d=1$ 时 $K=F$。$K$ 的最高权部为 $V^p-\lambda U^q$。将 $V^{pd}$ 提出，展开常数项为一的形式根，各负次 $V^{-i}$ 的系数权至多 $qi$，等权部分由首式单独决定。乘回 $V^p$ 即得。特别 $K$ 关于 $U$ 的次数恰为 $q$，首系数为常数。

## G5529b　限制到正规化

取 $H$ 为 $\Gamma$ 坐标环内一个次数 $q$ 的元，G5526 给 $V=A_d(H)$。若 $d>1$，$K$ 为 [G1344](../heights-20261222/sequence41.md) 的第二近似根。由 G5524，
$$
         \deg_z K(U(z),V(z))=q d_3,\qquad
                   d_3=d/e_2\le d/2.
$$
因 $qd_3<pd$，G5526 使 $K|_\Gamma=B(H)$，$\deg B=d_3$。若 $d=1$ 则取 $B=0$。这两个低次函数将给出同一个仿射直线的嵌入。
