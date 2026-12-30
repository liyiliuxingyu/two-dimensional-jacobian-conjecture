# 两个方向都超过剩余宽度

## G4541a　正指数

代 G4540 的偏移项入 G4536，要求 $J'\ge0$ 得
$$
              b(r-1)j+D(bK+a)\le d .
$$
因 $a>0$，清掉 $D=d/h$ 及 $K$ 的分母后
$$
                       bd K<h\big(d-b(r-1)j\big).
$$
若 $k>0$，则 $b\ge2,\ d=p+rj$，故 $d-b(r-1)j\le p$。另一方面 $dK=p\ell,\ \ell=j+t\ge h$，所以左边至少为 $hp$，矛盾。这一次不再需要 [G4526](../digit-edges-20261230/hyperbolabound73.md) 中 $\ell$ 与 $d$ 的分段，额外的宽度正好提供了更强的限制。

## G4541b　负指数

若 $k<0$，由 $h\mid\ell=j-s$ 及 $d\mid bs$ 得 $h\mid bj$。若 $b\ge2$，右侧仍至多 $hp$，左侧为 $bj(p+rs)\ge hp$。若 $b=1$，则 $d\mid s$ 且 $s>0$，所以 $s\ge d$。此时 $h\le j$，左侧为 $j(p+rs)>jd\ge hd$，同样矛盾。

这就在 G4528 的两支撑条件下排除图线所在行严格正的所有矩阵。未使用另一条的次数上界。这里的结论尚未处理第一行含零或负数时的有限缺点。
