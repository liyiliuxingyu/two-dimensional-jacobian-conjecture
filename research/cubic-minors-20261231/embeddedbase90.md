# 从任意次数三的环元到嵌入直线

## G5843a　保留第二个低次参数

取本原多项式曲线，次数 $(3d,md)$，$m>3,\ 3\nmid m,\ d>1$。只假设其坐标环中有次数三的 $t=t(u)$，不要求已有一条互素次数的伴随曲线。由 [G5684](../outer-parity-20261231/shortestfunction88.md)、[G5529](../separated-heights-20261231/smallroot86.md) 和 [G5530](../separated-heights-20261231/baseplane86.md)，$3\nmid d$，且有
$$
   \begin{gathered}
       X=R(t),\quad K(X,Y)=S(t),\qquad
        \mathbb C[R,S]=\mathbb C[t],\\
        \deg R=d,\quad \deg S=e,\quad e\mid d,\quad e<d .
   \end{gathered}
$$
这里 $K$ 的最高权部同 G5841。对 $Y$ 作同一平移并调常数因子，取
$$
               K=Y^3-3P(X)Y-Q(X),\qquad
                  \deg Q=m,\qquad 3\deg P<2m .
$$
在 $X$ 上作可逆仿射换元可令 $Q$ 首一且次首项为零。

## G5843b　一次底参数已经排除

若 $e=1$，则 $K$ 在曲线上取三次值，由 G5839 得 $d=1$，矛盾。故 $e>1$。记 $r=d/e$，则 $r\ge2,\ 3\nmid r$。下面保留 $S$ 这个非线性多项式，不把底坐标的闭嵌入直接当作原目标的坐标更换。G5841 只处理一侧互素，不能直接消去这里的公因数。
