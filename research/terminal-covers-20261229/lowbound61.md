# 负指数时最低的重根代价

## G3538a　最低项同阶也不会破坏计数

多项式 $J_*=Q^B J$ 只有 $P$ 的素因子可能出现，不能是常数，否则与临界点冲突。故 $C>0$，且有 $P$ 的素因子满足 $u=0$。置 $\gamma=C/a$，记 $U$ 为这类因子的乘积。沿它们 $S$ 的剩余值为 $f$ 的非零根，且
$$
                  \nu(f(S))=l=\min(A,\gamma).
$$
若两者相等，由 $AD>BC$ 得 $D>aB$，而 $(X/Y)^a$ 在该因子的剩余值为 $Q^{D-aB}$ 乘非零常数，故不能抵消。

若该根的重数为 $n$，则 $n\mid l$，$\nu(J_*)=(1-1/n)l$。其余 $P$ 因子不贡献。由非常数性，最大实际重数 $R\ge2$，且 $A\ge l\ge R,\ B\ge d\ge R$。这里不必强求最大重根之外再有其他根出现。

## G3538b　直接容许等号

由 G3537，$\deg Y\ge\gamma\deg U-Bq$，而 $\deg J_*\le(1-1/R)l\deg U$。令 $T=Ap=Bq$。于是
$$
 \begin{aligned}
 \deg X+\deg Y-2\deg J
    &\ge T+\big(\gamma-2(1-1/R)l\big)\deg U\\
    &\ge T-(1-2/R)l\deg U\\
    &\ge 2T/R\ge p+q .
 \end{aligned}
$$
倒数第二步用 $l\deg U\le Ap$。仍与 [G3464](../axis-20261229/logarea60.md) 冲突。连同 G3533 和 G3536，至此排除所有 $a\ge2$ 的零权交叉同次情形。
