# 有理底必可换成多项式底

## G6310a　排除非一次情形中超过临界的次数

设 $F\cap\mathbb C(x)$ 含非常数，先取 $\deg R>1,\ k>E$。由 G6307 和 G6305，有 $m=k$，$Q_0(x)\in F$，且 $Q_0$ 的零点都在 $R$ 的低重根处，含 $A_c=0$ 的情况。$R$ 恰有 $E+1$ 个单根，其中至少一个是高重根。故不同零点至多 $E$ 个，但零点总重数为 $k>E$。必有某个零点 $c$ 的重数 $r\ge2$。

局部取解析参数 $\eta$ 使 $Q_0=\eta^r$。令 $\eta(X)=\zeta\eta(x)$，$\zeta\ne1,\ \zeta^r=1$，即得 $X(c)=c,\ X'(c)=\zeta$。这是 G6307 的一个根，故 G6309 给出矛盾。

## G6310b　其余情况

若 $\deg R>1,\ k\le E$，[G6284](../omitted-exponents-20261231/uniqueaxis95.md) 已给一元多项式。若 $\deg R=1$，G6304b 与 G6307 使交域等于 $\mathbb C((x-c)^k)$。综上，对任一矩形假想反例的任一中间域，有
$$
 \boxed{\quad F\cap\mathbb C(x)\ne\mathbb C
             \quad\Longleftrightarrow\quad
                F\cap\mathbb C[x]\ne\mathbb C .\quad}
$$
右侧又等价于 [G6282](../omitted-exponents-20261231/polynomialfield95.md) 的第一类条件。等价性是手证，依赖低重方向严格阶差、无穷轴判别和本卷剩余域计算，不作矩形最小性假设。
