# 常数列已在张成空间时的两项

## G5855a　几何展开只用前两层

记 $W^2=W_0+s W_1$，其中 $W_0,W_1\in\mathcal V$。G5853 的 $n=0$ 层恰为
$$
 (1-my)^2+\frac{2y(1-my)W+y^2 W_1}s+\frac{y^2 W_0}{s^2}.
$$
$n\ge2$ 的层由 G5853a 的上界，从 $s^{-4}$ 或更低次开始。$n=1$ 时把上式乘 $x/(ps^2)$，须注意 $x$ 乘基向量未必留在常向量空间。

## G5855b　乘 $x$ 会不会升次

由 G5853b 且 $\ell\le m-2$，$xW$ 的两个坐标对 $x$ 的次数至多 $m-1$，故 $xW\in\mathcal V$。另有 $\operatorname{wt} W\le m-1/2$，故 $\operatorname{wt}(xW^2)\le2m$。所以 $xW^2$ 的 $s^2$ 系数至多在常数基元上，因其他基元都有严格正权。

因此
$$
 \begin{aligned}
 V_1(p,y)&=2y(1-my)W+y^2 W_1,\\
 V_2(p,y)&\equiv y^2 W_0+p^{-1}(1-my)^2 x
                                   \pmod{\mathbb C\cdot1}.
 \end{aligned}
$$
这里只在第二式模掉常数。由 G5854 已经知道所有待用的 $L$ 都消去它。
