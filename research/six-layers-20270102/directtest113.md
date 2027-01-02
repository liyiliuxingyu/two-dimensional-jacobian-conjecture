# 逆代入的逐项公式

## G7703a　先选择带 b 的项

设第一图输入为 $F_{j,h}X^h s^l$，$4l=11h+j-11$。在 $X^h$ 中选 $v$ 次 $b z^2$，其余选 $z^3/t$。除去 $F_{j,h}$，所得为
$$
        \binom hv b^v t^{-h+v}z^m,\qquad
            m=3h-l-v=(11-j+h)/4-v .
$$
在 $j+3v\le6$ 时，$4m=11-(j+3v)+h-v\ge5$。故实际所需的 $m$ 均为正整数。这保证本次计算只需要有限多项式展开。

## G7703b　再选择所需的 P 次数

在 $z^m$ 中取 $R$ 个 $-Pt^3$、$c$ 个 $C$、$a$ 个 $Bt^2$、$e$ 个 $-dt$，总数为 $m$。对 $(-P)^R$，其 $t$ 指数及系数分别为
$$
 \begin{aligned}
      &3R+2a+e-h+v ,\\
      &\binom hv\binom mR\binom{m-R}c
             \binom{m-R-c}a b^v C^c B^a(-d)^e .
 \end{aligned}
$$
所有组合数均为整数。在本章中 $R$ 是指数，商环仍由 $H$ 指定。
