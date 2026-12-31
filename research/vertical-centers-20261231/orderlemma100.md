# 两张平面图必须同时越过一次项

## G6613a　对同一条中心线使用两次阶差

以下先排除 G6609 的全正则情形。令
$$
             v_+=\frac{Z+1}{2z^m},\qquad
             v_-=\frac{Z-1}{2z^m}.
$$
由 [G6571](../double-origin-20261231/higher99.md)，$(v_\pm,z)$ 各自是 $S_m$ 内的一张平面图。限制 $P,Q$ 得常数非零行列式对。每张图都给目标平面在 $F$ 中的同一有限正规化 $W$。$C_0$ 对两张图都是无分歧补轴。其上 $z$ 取有限常数 $z_0$，由 G6608 的 $y$ 系数在 $X=0$ 消失。若某一 $v_\pm$ 在轴上没有极点，则此处有对应平面图内的中心，违反中心唯一性。

## G6613b　不等式与首项

按 [G6530](../double-origin-20261231/fixedrectangle99.md) 保持底坐标矩形化。所加的 $z$ 多项式在 $C_0$ 正则，不改极阶。由 [G6501](../conjugate-intersections-20261231/smallgap98.md) 且 $\phi$ 局部同构，在 $X=0$ 的赋值上有
$$
         s=\operatorname{ord}(z-z_0),\quad t_\pm=-\operatorname{ord}v_\pm,
                 \qquad 1\le s<\min(t_+,t_-).
$$
$z-z_0$ 的首项系数还是一个非零常数。确实 [G6501](../conjugate-intersections-20261231/smallgap98.md) 在 $v_\pm=\rho^{-t_\pm}$ 时给这一结论，而 $v_\pm$ 作为 $X$ 级数的首极项系数也必须检查。以下各例都直接从 G6608 核实常数性。单独知道 $\rho$ 为局部参数不能保证转换到任意参数后首项不变。
