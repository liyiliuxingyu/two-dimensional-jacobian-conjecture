# 在目标分支上比较两次整值条件

## G5305a　目标格的迹对偶

令 $K_X=\operatorname{Frac}U$，写 $f'=F_Y(t^m,y(t))$。对 $q\in K$ 取
$$
              \omega(q)=\operatorname{Tr}_{K/K_X}(q/f').
$$
则 $\{q:\omega(qA)\subset U\}=A$。事实上在 $1,y,\ldots,y^{m-1}$ 上，插值给 $\omega$ 读出最高次系数。乘积配对在反对角线上为一，在总次数较低处为零，其余位置因按首一式取余也都在 $U$ 中。

同样对 $t^m-X$ 作插值，可得 $O$ 关于通常迹的对偶为 $t^{1-m}O$。因 $\operatorname{ord}_t f'=2\delta+m-1$，故
$$
       \{q:\omega(qO)\subset U\}=t^{2\delta}O
                              =\{q:qO\subset A\}.
$$
最后一步也可把测试元任乘 $A$ 后再用第一式。

## G5305b　不要求被测试的格在参数下稳定

给定两个 $K$ 空间间的非退化双线性配对 $\beta$，对其中一侧的满 $A$ 格 $W$ 置 $W^{\# A}=\{x:\beta(x,W)\subset A\}$。它恰是 $\omega\circ\beta$ 的 $U$ 对偶，因为 $AW=W$，可以对每个配对值再乘 $A$ 测试。复合配对在 $K_X$ 上仍非退化。

因此若 $W_1\subset W_2$，有
$$
       \ell(W_1^{\# A}/W_2^{\# A})=\ell(W_2/W_1)
$$
由 $U$ 上的对角基即得。如果 $W_2$ 还是 $O$ 格，才进一步有 $W_2^{\# A}=t^{2\delta}W_2^{\# O}$，其中后者按 $\beta$ 的 $O$ 整值条件定义。
