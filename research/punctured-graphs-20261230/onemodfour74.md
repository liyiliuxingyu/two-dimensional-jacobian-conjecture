# 素数模四为一时的简式

## G4599a　前面的偶数位

现假定 [G4479](../digit-edges-20261230/smallbound73.md) 的同时例外，故 $l,t\ge1$，且 $\bar v=-\bar u$。设 $\pi\equiv1\bmod4$。则 $g$ 偶，G4598 给 $j<l$ 时 $\delta_j=0$。若 $i>l$，令 $b=i-l\ge1$，G4595 要求
$$
                b\le\sigma_i+2\sum_{j=l}^{i-1}\delta_j\sigma_j .
$$
当 $\pi\ge13$，有 $\sigma_i\le1/3$，每个 $\sigma_j\le5/28$，故 $b\le1/3+5b/14$，矛盾。以上不等式的数值也适合更小的一些素数，但前面各位为偶数的条件在此有用。

## G4599b　单列例外用符号排除

当 $\pi=5$，有 $\sigma_i\le1/2,\ \sigma_j\le3/10$，上式得 $b\le1/2+3b/5$，只容许 $b=1$。此时必须 $\delta_l=1$，于是 $h_l=3$ 而此前每个 $h_j=2$，违反 G4598 的偶数和条件。

已得 $i\le l$。由 G4595 又有 $i\le t+\sigma+\sigma_i$。后两项和至多为 $3/10+1/2<1$，$t$ 有限时是整数，故在两族中都有
$$
                           i\le\min(l,t).
$$
该式没有排除末位恰好达到界的边。
