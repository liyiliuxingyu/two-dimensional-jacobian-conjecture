# 从指定赋值再算一次移动根

## G6368a　指定的次数与全部共轭

仍以 $dU\wedge dV=dx\wedge dy$ 的复矩形型假想反例为前提。取
$$
       K=\mathbb C(U,V)\subseteq F\subseteq L=\mathbb C(x,y),
                     \qquad k=[L:F].
$$
复核 [G6302](../conjugate-traces-20261231/residuefactor96.md)。由 [G6280](../omitted-exponents-20261231/generates95.md) 有 $L=F(x)$，首一最小多项式 $H(Z)$ 的次数为 $k$。令 $v$ 是 $y=\infty$ 且 $x$ 一般的赋值。[G6299](../conjugate-traces-20261231/verticalfield96.md)、[G6300](../conjugate-traces-20261231/verticalresidue96.md) 已在目标完成域取到值为负一的元素，故限制到 $F$ 不缩小值群。令 $\kappa(v|_F)=\mathbb C(Q(x))$，$m=\deg Q$。

在 $v|_F$ 的完成域上，指定延拓给一个因子。其剩余域为 $\mathbb C(x)$。因剩余特征零且分歧指数一，此因子有 $m$ 个嵌入，各自的 $x$ 剩余就是 $Q(Z)=Q(x)$ 的一个根。无重性也可由右侧超越、导数不恒为零直接核对。

## G6368b　别的完成因子不能再贡献

任一 $F$ 嵌入的像坐标记作 $X,Y$，将赋值共同归一到 $v(y)=-1$。[G6294](../conjugate-traces-20261231/weightpair96.md) 使 $X$ 有限且 $Y$ 有极。若 $\bar X$ 超越，代入 $U$ 后纵向首项系数为单位，故 $v(Y)=-1$。对每个非零多项式 $G$，同样有 $v(G(X,Y))=-\deg_y G$。故诱导赋值就是 $v$，已计入指定因子。若 $\bar X$ 为常数，则 [G6293](../conjugate-traces-20261231/bounddivisor96.md)、[G245](../rulings-20261219/moving18.md) 要求它是高重根。这样既验证了移动根不重复，又说明固定部分仍要保留重数。
