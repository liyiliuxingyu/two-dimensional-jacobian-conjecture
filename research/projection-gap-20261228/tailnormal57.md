# 对二次关系约化后只剩一个尾项

## G3094a　按独立变量展开

取独立变量 $z,g,t_1$。用 G3093b 的右侧作为 $V$ 的表达式，在 $z$ 的无穷处展开 (3075) 的有限和。因 $p=5h-3,\ q=2h-1$，原来的每一项 $z^i g^\epsilon t_1^\ell$ 都满足
$$
                i+h\epsilon+q\ell\le p,\qquad
                  \epsilon,\ell\ge0,\quad i\in\mathbb Z .
$$
这是把 $V$ 除以 $z^q$ 后直接按二项式展开所得。使用 $g^2=zt_1+ag+b$ 作约化，$1+q=2h$，权不增加，最终只留 $\epsilon=0,1$。

代入 $z=Z,g=G,t_1=T_1$ 的 $y$ 最高次数为 $(3i+2\epsilon+\ell)b_1$。原展开中此量有下界的项有限，因为 $3h>2,\ 3q>1$，每个固定三元组也只由有限项给出。约化过程中上述 $y$ 次数界不增加。这保证可以逐项约化、重排，再与 G3075 比较。

## G3094b　负幂的两层

将约化后的非负 $z$ 幂部分记为 $P_0(z,g,t_1)$。在 $i=-a'$，$a'\ge1$ 时，
$$
 \begin{array}{ll}
 \epsilon=1:& \ell\le 2+\lfloor(a'-1)/q\rfloor,\\
 \epsilon=0:& \ell\le 2+\lfloor(h-1+a')/q\rfloor .
 \end{array}
$$
对 $a'=1$ 两者均至多二。对 $a'=2$ 分别至多二和三，因此只有 $g t_1^2$ 能使 $2\epsilon+\ell>3$。对 $a'\ge3$ 总有 $2\epsilon+\ell\le3(a'-1)$，由 $q\ge3,\ h-1<q$ 即得。因此其余各项代入后次数至多 $-3b_1=-B$。
