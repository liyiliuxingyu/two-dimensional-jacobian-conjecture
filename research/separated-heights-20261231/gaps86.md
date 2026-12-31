# 交数与空缺次数的互补关系

## G5523a　从有界幂基直接证明对称

取 G5521 的基。把首个 $qd$ 及其后的 $R_i$ 依次记为 $R'_h$，相应公因数之比为 $e_h$。令 $N=pd$，
$$
         B_{\max}=\sum_h(e_h-1)R'_h.
$$
有界幂基的次数 $B_{\boldsymbol a}=\sum a_hR'_h,\ 0\le a_h<e_h$ 各占模 $N$ 的一个剩余类。这个类上半群恰为 $B_{\boldsymbol a}+N\mathbb Z_{\ge0}$。取各位补数得到次数 $B_{\max}-B_{\boldsymbol a}$。

由 [G1347](../heights-20261222/bound41.md) 中的恒等式，$B_{\max}$ 是所有非恒等共轭差的次数和，即极曲线次数 $2\delta_\Gamma+N-1$。于是 $B_{\max}-N=A_*$。写任一整数 $x=B_{\boldsymbol a}+kN$，则
$$
                    x\in S_\Gamma
                    \quad\Longleftrightarrow\quad
                         A_*-x\notin S_\Gamma ,
$$
因为后一整数对应的商为 $-k-1$。这也说明 $A_*$ 是最大缺数。

## G5523b　约束混合组的旋转数

G5509 给 $I=r A_*-\ell\in S_\Gamma$，故有
$$
                          \ell-(r-1)A_*\notin S_\Gamma .
$$
当 $r=1$ 时特别得到 $n-1$ 是半群的缺数。例如不可能被 $qd$ 或 $pd$ 整除。$r>1$ 时若所检整数为负，这一判据自动满足。
