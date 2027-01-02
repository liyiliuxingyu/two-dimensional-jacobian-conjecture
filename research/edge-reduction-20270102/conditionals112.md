# 两次修正现在能检查到什么程度

## G7627a　按是否消去第四系数分开判定

给定特征零的首一边式，先检查 [G7608](toprational112.md)。用 [G7610](firstresidues112.md) 至 [G7613](lowermoments112.md) 计算五个根和和低次系数。若 $w_4\ne0$，[G7619](reducednonzero112.md) 要求 $B_4\ne0$，[G7618](twobytwo112.md) 与 [G7620](squarecompat112.md) 同时成立才可恢复六行。还要检查 [G7621](zerohead112.md) 的 $d\ne0$。

若 $w_4=0$，用 [G7623](residualfree112.md) 的解集与二次式。若选到 $\rho=0$，再以 [G7624](positivity112.md) 的固定比值复查。无论哪一支，都要按 [G7616](nextrow112.md)、[G7615](firstelim112.md) 还原 $b'$ 与伸缩，不能删去 [G7552](../quadratic-edge-20270102/affinegeneral111.md) 的另外几何关系。

## G7627b　不依赖根式表示的新问题

单个根和 [G7625](obstructionroots112.md) 只需要次数至多四的权多项式，但求和仍遍及 $3k-1$ 个非零根。下一步可从 [G7608](toprational112.md) 的对数导数同时约束两个根集，先问固定 $k$ 的根配置有多少自由度，再看哪些约束能在所有 $k$ 上统一使用。

这一段没有扩大已经排除的参数集合。它把任意 $k$ 的第二层相容性转化为有限个可精确比较的数，并分开了会造成错误约消的零值。
