# 足够覆盖一半的两个区间

## G1849a　只需较小的一个参数

若 $\min(A,C)\le\ell+1$，则
$$
                         m\le2s_0 .                          \tag{1849}
$$
若 $C\le\ell+1$，因为 $L\mid C$，
$$
                 2s_0\ge 2cC/L-2=kC/L+C/L-2 .
$$
当 $C/L\ge2$ 时已足够。若 $C=L$，则 $C$ 奇，$\ell+1$ 偶，故 $C+1\le\ell+1$。这时 $s_0\ge c$ 且 $m\le k$。

若 $A\le\ell+1$，则
$$
            2s_0+2\ge 2cA/L=(kA-c)/L+(A+c)/L>m+1 ,
$$
因为 $c>L$。由整数性仍得 (1849)。

## G1849b　不会留下空的公共部分

有 $m\nmid D$。若 $m=kC/L$，由 $\gcd(k,D)=1$ 即得。若 $m=(kA-c)/L$，则 $m\mid D$ 将给 $m\mid l=kC/L$，再由 $\gcd(k,D)=1$ 得 $m\mid C/L$，但 $kA-c>C$，矛盾。故在 [G1839](../critical-axis-20261223/criterion46.md) 的子集分离中，若 $g\mid D,\ s_0<g\le m$，就自动有 $g<m$。这也排除了 [G1840](../critical-axis-20261223/degeneracy46.md) 中 $g=m$ 的整族例子。
