# 以代数依赖定义一个不变分划

## G6314a　对称性与传递性

取正规闭包在 $L/K$ 的全体嵌入上作用，按 $X_i=\sigma_i x$ 标记。定义
$$
          i\sim j\quad\Longleftrightarrow\quad
                  \operatorname{trdeg}_{\mathbb C}
                              \mathbb C(X_i,X_j)=1 .
$$
所有 $X_i$ 都超越 $\mathbb C$，所以该条件等价于彼此代数，也是等价关系。正规闭包的群保持它。取含原片的类 $B_x$，其集合稳定子包含原片稳定子，对应中间域 $F_x$。该集合稳定子在本类传递，因为把原片送到本类的任一元素都会保持整个类。

## G6314b　最大依赖类

$F_x$ 上最小多项式的每个根都在 $\mathbb C(x)$ 上代数。因此每个系数在 $\mathbb C(x)$ 内，G6307、G6310 给一个首一多项式 $P_x$，使
$$
                   B_x=\{i:P_x(X_i)=P_x(x)\},
                  \qquad \deg P_x=|B_x| .
$$
对任何 $F$，含原片的 $F$ 共轭类包含于 $B_x$ 当且仅当 $F\supseteq F_x$，也当且仅当 $F\cap\mathbb C(x)\ne\mathbb C$。$\deg R>1$ 时由 [G6284](../omitted-exponents-20261231/uniqueaxis95.md)、G6310，这进一步等价于 $[L:F]\le E$。这不是说任意 $F$ 都与 $F_x$ 按包含可比。
