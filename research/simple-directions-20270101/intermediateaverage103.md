# 相对迹仍然只依赖第一目标

## G6909a　固定第一目标的导数

取 $K(F)$ 上固定 $F$、把 $x$ 送到一的导数 $\partial$。扩张在特征零下可分，故此导数唯一延拓至代数闭包。由面积得
$$
     \partial G=G_x-\frac{F_x}{F_y}G_y
                    =-\frac{c}{F_y}
                    =-\frac{c}{A_Z(x,T)T_y} .
$$
各式在分式域中进行。$A_Z(x,T)$ 在中间域里非零。取所有 $T(x,Y)=T(x,y)$ 的根 $y_1,\ldots,y_r$，它们恰是 $y$ 在 $E$ 上的共轭，因次数正好为 $r$。各嵌入与 $\partial$ 交换，由延拓唯一性。

## G6909b　消去分母中的导数

对常数一在 $r$ 个根上作 Lagrange 插值，比较 $Y^{r-1}$ 次系数。因 $r>1$ 且 $T$ 首一，
$$
                \sum_{i=1}^r \frac1{T_y(x,y_i)}=0 .
$$
故
$$
                  \partial\left(\frac1r\operatorname{Tr}_{L/E}G\right)=0 .
$$
对 $L$ 中任一元素 $H$，$\partial H=0$ 等价于 $dH\wedge dF=0$。由 [G6770](../rotating-centers-20270101/closedtarget102.md) 的相对代数闭证明，平均迹属于 $\mathbb C(F)$。这里用到 $F$ 在整个原平面没有微分零点。若只有一元合成 $F=A(T)$ 而无面积条件，这个迹结论没有依据。
