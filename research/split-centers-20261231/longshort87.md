# 倒序后的两个次数现在都已知

## G5595a　统一的低次空缺

取 $z\ge j-1$，故 $n=4z+2-j\ge3z+1=:L$。按 [G5563](../separated-heights-20261231/onlypositive86.md) 记倒序多项式为
$$
      D_0(x)=1+\sum_{i=1}^4 c_i x^{is}+p x^n=M(x)K(x).
$$
$p\prod c_i\ne0$，$M,K$ 的常数项均为一，次数分别为 $\mu,n$，由 G5594 得出。$n$ 不是 $s$ 的倍数，这是 [G5061](../ramification-traces-20261230/evensetup80.md) 的分母条件。

对 $1\le k<\min(L,2s)$，$w^k$ 的迹给出除 $s$ 以外的正次幂和消失，按 [G5257](../branch-moments-20261231/projection83.md) 逐次比较即可。因 $n\ge L$，由形式对数与相除，
$$
        M=1+a x^s+O(x^{\min(L,2s)}),\qquad
        K=1+b x^s+O(x^{\min(L,2s)}).
$$

## G5595b　排除次数太短的因子

若 $\mu<\min(L,2s)$，则 $M$ 只能是 $1+a x^s$，$a\ne0$。取它的非零根 $x_0$ 和本原 $s$ 次单位根 $\zeta$。$x_0,\zeta x_0$ 同为 $D_0$ 的根，但
$$
                D_0(\zeta x_0)-D_0(x_0)=p(\zeta^n-1)x_0^n\ne0 .
$$
故 $\mu\ge\min(L,2s)$。因 $\mu+n=4s$，$n\ge L$，且 $\mu\ne2s$，这也迫使 $L<2s$。
