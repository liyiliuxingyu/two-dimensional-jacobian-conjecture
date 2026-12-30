# 原低次目标只能有一个高重根

## G3971a　所有补点都映到同一底值

由 G3970，沿一般 $V$ 曲线的每一补点，$H$ 的带符号极阶为零，$\omega$ 的极阶为 $b+1$。由 [G3959](../volume-form-20261230/conjugate66.md)，$\deg H_0>s$。故 [G243](../rulings-20261219/hamilton18.md) 的估计在 $t$ 有极或剩余不恒定时会给 $0\ge sb$，矛盾。在有限常值 $c$ 处，令 $\sigma_P=\operatorname{ord}_P(t-c)>0$，则
$$
       0\ge sb+(s-\operatorname{ord}_c H_0)\sigma_P .
$$
由 [G3963](../volume-form-20261230/covercase66.md)，$\operatorname{ord}_c H_0>s$ 只能在 $c=\beta$ 成立。因此全部补点都给 $t=\beta$，且
$$
               (D_\beta-s)\sigma_P\ge sb,\qquad
                           D_\beta=\operatorname{ord}_\beta H_0.
$$

## G3971b　反向排除其他高重根

在 [G246](../rulings-20261219/norm18.md) 的范数公式中将第一目标取为 $V$，第二目标取为 $U$，外积顺序仍为 $\omega$。G246b 的高重根集合正是一般第一目标纤维上第二目标的无穷补点所取的底值集合。适用条件有 $n\ge2$、$\deg L\ge n$ 以及各真轴上 $V$ 非常值，后者见 [G3877](../double-model-20261230/uniformaxes65.md)。故
$$
                \boxed{\quad\{c:\operatorname{ord}_c L>n\}
                          =\{\beta\}.\quad}                  \tag{3971}
$$
这仍允许 $\beta$ 以外另有较低重根。[G245](../rulings-20261219/moving18.md) 的微分方程另外排除了恰好 $n$ 重的根。
