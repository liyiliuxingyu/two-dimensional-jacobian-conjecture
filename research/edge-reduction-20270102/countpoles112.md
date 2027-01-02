# 重数总和给出严格差一

## G7581a　各根所需的消失

依 [G7580](triplecollapse112.md) 的限制，在每个不同的根 $a$ 处 [G7579](residuepowers112.md) 的首项都不会相消。因此有
$$
         \operatorname{ord}_a W=(\eta-1)\operatorname{ord}_a H+1+b_a .
$$
记 $h$ 为 $H$ 的不同根个数。由 $H(0)=0$ 以及 $K$ 代数闭，所有 $\operatorname{ord}_a H$ 之和为 $e$，所有 $b_a$ 之和为 $b$。故
$$
           \deg W\ \ge\ e(\eta-1)+h+b .
$$
这里只数了 $H$ 上的根，允许 $W$ 有其他根。

## G7581b　两界相抵

由 [G7578](firstintegral112.md) 又有 $\deg W\le e(\eta-1)+b+1$，相减得 $h\le1$。但选定的伸缩使 $H$ 在原点之外至少还有一个根，必须 $h\ge2$，矛盾。

所以在 [G7580](triplecollapse112.md) 的范围，所选伸缩后的 $\gamma$ 为单位。关键是根个数每增加一个，就要在 $W$ 中额外付出一个消失阶。只保留底式的总次数而略过不同根的个数会使这两个界无法产生矛盾。
