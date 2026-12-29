# 最高极阶项的系数没有低次修正

## G3135a　把一般值保留为变量

分别取 G3134b 给出的两个最大项。若 $e=m$ 用于 $U$，$e=d$ 用于 $V$，记最大项为 $u^i v^j A_e(w)$。则
$$
                 j\equiv2\pmod3,\qquad
                 A_e(w)=b_e w^{(j+1)/3},\quad b_e\ne0 .
                                                               \tag{3135}
$$
前式由 $3i+nj=e$ 且 $e\equiv -n\bmod3$。对后式，取 G3102 的小盘，写成 $x=t^m,\ g=t^3\eta$。此处重新居中的 $g$ 与 G3102 的中心差是 $\beta x$，$m>3$，不影响首项。于是
$$
        u=t^{-3}\eta^{-1},\qquad v=t^{-n}\eta^{-R},
             \qquad w=\gamma\eta^m+O(t),\quad\gamma\ne0 .
$$
$w$ 的常数已用 $z_0$ 消去，因为在 $g=0$ 上 $Z=z_0$。在 $U$ 的首阶有
$$
                \eta^{-i-Rj} A_m(\gamma\eta^m)=c_1\ne0 ,
$$
在 $V$ 的首阶右边换为非零常数乘 $\eta$。而 $3(i+Rj)=e+mj$，$m-d=3$。两式分别给出 (3135)。尤其只用一般 $w$ 值的极阶还不足以确定此处的系数。

## G3135b　外积

在 $S$ 的函数域内有
$$
           dU\wedge dV=dx\wedge dy=
             \frac{u^{2R-2}}{v^3}\,du\wedge dv
             =\frac{u^{2R-2}}{H_u}\,dw\wedge dv .            \tag{3135a}
$$
第一变换直接用 $dx\wedge dy=x^{-3}dx\wedge dg$。第二变换对 $wv^3=H$ 微分。最后写法在 $H_u=0$ 时不直接作为坐标使用，此时可用 $v\ne0$ 的前一写法。由于 $v=0$ 时 $H_u$ 不为零，$dU\wedge dV$ 在光滑曲面上仅在 $u=0$ 消失。
