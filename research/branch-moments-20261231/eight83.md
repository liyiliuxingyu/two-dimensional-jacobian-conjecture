# 最小模数八的不可能性

## G5260a　奇次首项带来的偶次修正

若 $h_*=8$，则 $s=4l+d_0$ 为奇数，$d_0\ge7$。取 $k=l$。由 G5258，外侧迹用 $T_0$ 代替 $T$、用 $1$ 代替 $p_*$ 后为 $\sum_{i\le1}T_0^{is/4} F_i(1)$。因 $T_0\sim w_0$，各项的奇偶性与 $i$ 相同。参数替换误差次数至多 $s-4\mu$。而
$$
   T/T_0=1+C b^{-1}w_0^{-z}(1+O(b^{-4})),\qquad C=-4A_0\beta/(Na).
$$
所以 $i=1$ 的修正在偶部以非零常数乘 $b^{-1}w_0^{s/4-z}$ 开始，余项至少低四次。其余 $i\le0$ 的修正次数至多 $-4z-1$。

## G5260b　只看偶部中的半整数次幂

在偶部按 $\mathbb C((w_0^{-1}))$ 和 $w_0^{1/2}\mathbb C((w_0^{-1}))$ 分开。由 [G5138](../outer-cycles-20261230/evennegative81.md)，上述首修正在后者的次数为
$$
 L_0-\varepsilon,\qquad L_0=s-4z-1,\qquad
 \varepsilon=\begin{cases}0&s\equiv3\bmod4,\\2&s\equiv1\bmod4.\end{cases}
$$
由 G5252、$s=j+z$ 和 $j\ge z+3$，
$$
   0>L_0-\varepsilon>\max(-2s,-4z-1,L_0-d_0,s-4\mu).
$$
未经修正的外侧偶项只有 $i\equiv2\bmod4$ 落到后者，次数至多 $-2s$。由 [G5134](../outer-cycles-20261230/outererrors81.md)，非外侧迹在整数部分外次数至多 $4l-4z-1=L_0-d_0$，不要求先补齐中心。因此半整数部分首次数为负，违反偶多项式条件。
