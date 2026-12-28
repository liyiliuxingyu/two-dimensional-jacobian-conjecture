# 极点有界的函数都由低次多项式给出

## G3106a　限制映射

取 G3103 的一般 $z$ 及 $C_z$。对非负整数 $e$，置 $k_e=\lceil pe/m\rceil$，这里也允许 $e>m$。则在以下范围内有同构
$$
         \mathcal R_{k_e}\ \xrightarrow{\ \text{限制}\ }\ L(eD),
                      \qquad 0\le e<m+W .                     \tag{3106}
$$
已知 $m<p$，故 $\lfloor m k_e/p\rfloor=e$，由 G3103b 得限制映射。因 $Z-z$ 不可约且 $y$ 次数恰为 $B$，核为零。以下从曲线上的函数出发证明满射。

## G3106b　沿每个底值作部分分式

任取 $f\in L(eD)$。将其唯一写为 $F\in\mathbb C(x)[y]$，$\deg_y F<B$。原平面中的纤维光滑，$f$ 在整个仿射纤维正则，故有平面多项式代表。用 $Z-z$ 长除可知 $F$ 的系数在 $P$ 的根以外无有限极点。

在每个特殊底值和无穷取 $Z=z$ 的全部分数幂根 $y_l$，在相应的代数扩张中
$$
             \frac{F(x,y)}{Z(x,y)-z}
                   =\sum_l \frac{f(x,y_l)}{Z_y(x,y_l)(y-y_l)} .
$$
用 $\lambda$ 表当地极阶，根 $y_l$ 所在组的 $y$ 尺度极阶记为 $\rho_l$。在正方向这里用 G3102 的小盘，$\rho_l=3-W/m$，而非终式原尺度。其余用有限值原尺度。每组的首式减 $z$ 只有单根，$Z-z$ 在自由尺度极阶为零，所以
$$
       \lambda(1/Z_y(x,y_l))=\rho_l,\qquad
       \lambda(f(x,y_l))\le
           \begin{cases}e/m&\text{在正方向},\\0&\text{在其余各组}.\end{cases}
$$
最后一个 $e/m$ 用到 $X=u^m$，是相对于 $X^{-1}$ 的界。
