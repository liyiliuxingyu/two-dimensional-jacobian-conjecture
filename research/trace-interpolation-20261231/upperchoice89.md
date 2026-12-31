# 低区间的终结及高区间的通用标号

## G5740a　只用两次代入

若 $B\equiv0,\ B+2\equiv M\bmod E$，则 $M\equiv2$。由 $5B=20s-M-3$ 得 $E\mid5$。若 $B+2\equiv0,\ B\equiv M$，则 $M\equiv-2$，得 $E\mid9$。均违反 G5739 的 $E>12$。这给出低区间 $a\ge3$ 的独立排除，没有用 [G5638](../split-centers-20261231/orderdigits87.md) 的最后公因数。

## G5740b　当 $E>8a$ 时

此时 $E\ge9$，$B>3s$，$M<2s$。令 $b_*=(16d+3)/5$，故 $B=4s-b_*$。取 G5736 或 G5737 的 $q$。选最小 $i\ge0$ 使 $2qE5^i>b_*$，置
$$
                 m=4g-2q5^i,\qquad R=mE .
$$
若 $i=0$，则 $m\ge2g$。若 $i>0$，有 $2qE5^i\le16d+3$。这时 $g\ge2$，因为 $g=1$ 会有 $2E>16a>b_*$。于是 $2gE-16d\ge2g>3$，故 $m>2g$。

由 $5\nmid g$，$\gcd(m,8g)=2q$。因此 $\sigma_m\ne0$，$R<B$，$m>o$，$mv<h\le z$，且 $am>2$。最后一个不等式在 $a=1$ 时用 $g\ge2$。这把 [G5667](../outer-parity-20261231/fivejump88.md) 的选择推广到整个高区间。
