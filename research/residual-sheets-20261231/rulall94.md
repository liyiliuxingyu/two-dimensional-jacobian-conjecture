# 较高横截指数和小次数

## G6138a　使用同一个首相位盘

仍假设 [G6112](../corner-valuations-20261231/matrixbase93.md)，现取 $E\ge3$。若 $M=a+3$，由 G6133，
$$
            s\ge a+2=M-1,\qquad
             q\le F\le pq-wM.
$$
但 $M\ge E+2\ge5$。又 $w=pq-p-q\ge1$，且
$$
                    \frac{pq-q}{w}
                =1+\frac p w\le4 .
$$
最后一步用 $w=(p-1)(q-1)-1\ge p-2,\ p\ge3$。于是 $M\le4$，矛盾。因此 [G6121](../corner-valuations-20261231/minimalsheets93.md) 的全部所选行都满足 $M\ge a+4$。

## G6138b　保留整数因子的下界

一般地，由 G6133，
$$
          M\ge\frac{pq}{p+q}
                     \big(a+(a/t)(E-1)\big)+\frac q{p+q}.
$$
例如 $t=1$ 时括号为 $aE$，$t=a$ 时为 $a+E-1$。另一方向，若 $b_j=1$，则 G6136 还给
$$
                   M^2>\frac{p q^2}{p+q}(t+E-1)a^2 .
$$
一个随 $a/t$ 增大，另一个随 $t$ 增大。不能先在两个右边分别强行取同一个最大值。两个条件都使用该轴的真实 $t$。
