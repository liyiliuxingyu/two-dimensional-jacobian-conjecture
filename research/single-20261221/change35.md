# 在重根方向平移一次

## G863a　两张平面图

在 G862 的极轴上令 $w=1/x$，如 G759 用体积零阶 $k-2$ 和留数，得到
$$
 \begin{gathered}
   y=\sum_{i=2}^{k-1} c_i w^i+w^k z,\qquad
            U,V\in\mathbb C[x,y]\cap\mathbb C[w,z],\\
                  dx\wedge dy=-w^{k-2}\,dw\wedge dz .
 \end{gathered}                                                \tag{863}
$$
这里先减去 $x$ 的多项式，$w$ 的一次项由 $U\,dV-x\,dy$ 有多项式原函数排除。各 $c_i$ 不能全零，否则 $y=0$ 上两个目标都常值。

写 $W=xy$。首次分离在 $W$ 的 $w^k$ 次，普通线给零方向，因为在该线上 $W=O(x)$；另一方向为 $\alpha\ne0$。故二目标总次数分别为 $(k+1)q,(k+1)p$，最高齐次部为
$$
              \big(z(z-\alpha w)^k\big)^q,\qquad
              \big(z(z-\alpha w)^k\big)^p
$$
乘非零常数。这个读取来自 $W/w^k=z/w+O(w^{-2})$，首图可在 $z/w$ 不定时取值。

## G863b　允许零尺度

重根在分裂前固定，终点在 $W$ 上的 $w$ 指数为 $S L/d=k-1-r/d$。令
$$
                 X=z-\alpha w-\beta .
$$
当 $r>0$ 时 $0<r/d<1$，故只需选择一个常数 $\beta$，使 $X=w^{-r/d}\xi$ 给出终点。因为 $W$ 中固定的 $c_i$ 项最高是 $w^{k-2}$，不影响首式。$r=0$ 时 $X$ 本身给终点变量，允许任意平移 $\beta$。此时用一个目标的终点单根来选原点。
