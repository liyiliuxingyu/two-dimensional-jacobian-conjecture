# 从恢复等式计算根的第二项

## G7560a　先保持 p 固定

在 [G7554](translateflow111.md) 的模型上取根得到 $\zeta h(\pi)$。由 [G7555](canonicalflow111.md)，真实 $G$ 减去模型的第一个可能差异是 $z^{r-2}\widehat V$。两根首项都是 $z h(p)$，在系数域中可以除以 $D(p)$。因此
$$
        Y=\zeta h(\pi)+z^{-1}\frac{h(p)\widehat V(p)}{rD(p)}
                                     +O(z^{-2}).
$$
二次及更高次的相对误差起于 $z^{-4}$，乘上一次首项后不影响所取系数。这里 $p$ 是超越参数，不在 $p=0$ 直接求值。

## G7560b　把高次项换成低次尾部

由 [G7556](flowsecond111.md) 与 [G7558](homogeneous111.md)，
$$
        \frac{h\widehat V}{rD}=\frac{hS'/L-S h'}{p}.
$$
因 $h\Theta'/L-\Theta h'=0$，记 $R=[h^L]_{\le2}$，就有
$$
 \frac{hS'/L-S h'}p
    =\lambda\big(2h/L-p h'\big)+\rho\,\frac{R h'-h R'/L}p .
$$
右边的两个括号或分式次数均至多三。尤其第二项的计算只需要 $h^L$ 的低次尾部，避免高次相消时误丢交叉项。
