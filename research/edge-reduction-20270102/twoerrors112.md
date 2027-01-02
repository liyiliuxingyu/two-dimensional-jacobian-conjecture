# 比六个系数再低一阶的误差

## G7609a　选取分母只有一次幂的有理式

对 [G7608](toprational112.md) 的同一对首式，
$$
              \frac{D^3}{A}=\frac{h^{3r}}{h^k}\big(1+O(p^{-N})\big)
                          =h^L+O(p^{-4}) .
$$
最后用了 $3r-k=L$ 和 $3L-N=-4$。因此 [G7563](../quadratic-edge-20270102/translatecurve111.md) 的 $c_j$，$-3\le j\le2$，也全部可用有理式代替。该误差在 $p^{-4}$ 的系数非零，不能直接再多用一项。

## G7609b　第三次列比较与第二次列比较的区别

令 $R=[h^L]_{\le2}$，$\widetilde R=[D^3/A]_{\le2}$。二者相差 $O(p^{-4})$。因为 $h'=O(p^2)$，有
$$
 \frac{(\widetilde R-R)h'-h(\widetilde R-R)'/L}{p}
                                     =O(p^{-3}).
$$
所以 [G7561](../quadratic-edge-20270102/secondroot111.md) 的六个受限系数不受影响。只替换了第二次修正所用的数据。若要研究下一次修正，新的精度必须按相应的次数界重新确定。
