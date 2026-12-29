# 在正中心上寻找被忽略的零点

## G3432a　零阶是局部次数的倍数

由 G3431b，$j\mid a+b$。若 $a>0$，在 $s=g=0$ 由 [G3112](../projection-gap-20261228/onecenter57.md) 知 $F-u_0$ 是 $s$ 乘一个单位，$u_0$ 为该图的常数值。因此 $j\mid a$。若 $a=0$ 当然也有此整除。故 $b\ge j$。

令 $L=R-\lfloor n/3\rfloor=\lceil m/3\rceil$。按 G3428 将 $W_0$ 写成 $s,g$ 多项式，其各项均被 $s g^L$ 整除。实际上 $s^3,s^2,s$ 的系数分别被 $g^m,g^{\lceil 2m/3\rceil},g^{\lceil m/3\rceil}$ 整除。于是
$$
                      \operatorname{ord}_P W_0\ge a+L b\ge L j .
$$
若 $W_0=W_*(T)$，则 $W_*$ 在 $T_0$ 的重数至少 $L$。当 $n\ge4$ 时，[G3131](../projection-gap-20261228/pointsemigroup57.md) 使 $m=d+3\ge2n+3\ge11$，从而 $L\ge4$，与三次多项式矛盾。此处也可直接用 $m\ge10$ 作为充分条件。

## G3432b　一条标记仍有矛盾

若 $n=1$，则 $C_1,C_2$ 都是常数，$C_1\ne0$。写 $N=1-u/\lambda$，根的位移恰为 $A=\lambda C_1$，$B=\lambda C_2$。由 [G3151](../projection-gap-20261228/traceshift57.md)，
$$
          C_2=-(R-1)C_1^2,\qquad
            W_*(T)=T\big(T^2+C_1 T-(R-1)C_1^2\big).
$$
三个根互异，因常数项非零且二次判别式为 $(4R-3)C_1^2$。这里 $L=R\ge2$ 仍不可能。故若只有近支，差 $W_0-W_*$ 不能恒零。但它在所有有限参数处正则，在每条近支都趋于零。完备曲线上的正则函数只能是常数，故只有近支的情形全部排除。
