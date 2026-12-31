# 开根怎样改变首个变系数和临界有理函数

## G6623a　先保留整个微分方程

置 $n=pB,\ L(z)=[v^n]P$，记 $R$ 为 [G245](../rulings-20261219/moving18.md) 的辅助多项式。按 G6619 记 $f=z_0+T^s$，则
$$
          \widetilde L=T^{-n(s-1)}L(f),\qquad
          \widetilde R=\frac{R(f)}{sT^{s-1}} .
$$
确实 $z_0$ 为高重根，故 $R(z_0)=0$，右侧是多项式。微分得
$$
     \widetilde R'-\frac{\widetilde L'}{n\widetilde L}
                                      \widetilde R=1 .
$$
还须确认它是实际的变系数，因为微分方程未必只有一个多项式解。取 $Y=P^{1/n}$ 的首项 $\lambda v$，$\lambda^n=L$。代入 $v=H+T^{1-s}w$，新首项为 $\lambda(f)T^{1-s}w$，在固定 $Y$ 展开的 $Q$ 各系数只是复合 $f$。除去面积常数后，[G245](../rulings-20261219/moving18.md) 的 $R$ 公式恰再除以 $s$，给所写的 $\widetilde R$。

## G6623b　剩余映射确为复合

所以 $\deg\widetilde R=1+s(\deg R-1)$。[G6300](../conjugate-traces-20261231/verticalresidue96.md) 中的细截断幂次不变，取同一 $e$ 对应的临界函数有
$$
      \frac{\widetilde R^e}{\widetilde L^{e/n}}
                    =s^{-e}\,\frac{R(f)^e}{L(f)^{e/n}} .
$$
固定相容的首根后无其它因子。故剩余映射次数乘 $s$，相应的域次数也乘 $s$。这种开根不会使一次辅助多项式变为非一次，反向也一样。
