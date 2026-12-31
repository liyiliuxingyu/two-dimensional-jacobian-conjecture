# 当迹的精度只够走到中间以前

## G5156a　将范围下移

回到 G5124 的分量问题。在 [G4956](../shift-relations-20261230/quadraticagain79.md) 的偶次模型内，先假设
$$
       j\ge4,\qquad j-1\le z<2j-1,\qquad \gcd(s,\mu)=1 .
$$
维持 $s=j+z,\ \mu=5j-2,\ N=2s,\ t=2z+1-j/2$。特别 $s$ 奇。现在 $N-1>3z$，G5127 的最后一段不能照抄。

假定某不可约分量没有外侧解。[G5078](../ramification-traces-20261230/evensimpletrace80.md) 的展开和 G5126 都只用 $z\ge1$、唯一五重中心与 G5125 的精度。仍可在取全三条近支时补入两份轴，得到首根多重集 $J$，由 G5127a 知它非空。对 $1\le k\le3z$，补齐后的多项式迹为
$$
     Q_k(T)+O(b^{4k-20z-5}),\quad
            \deg_TQ_k\le k,\quad [T^k]Q_k=\sum_{\alpha\in J}\alpha^k .
$$

## G5156b　只保留能证实的空缺

误差次数至多 $-8z-5$。若首幂和非零，当 $k\le z$ 时用 [G5080](../ramification-traces-20261230/slotsquadratic80.md) 第一部分与第三部分，当 $z<k\le3z$ 时用第三部分。后者迫使 $\binom{k/s}3=0$，而 $k<2s$。故至多 $k=s$ 例外。

置 $L=3z+1$，有 $s<L<2s$。形式对数再取指数得
$$
                 \prod_{\alpha\in J}(1-\alpha x)
                        =1+a_1x^s+O(x^L).
$$
这次尚不能用次数和直接推出其中一个因子只含 $x^s$ 的多项式。下文改用乘积的两行系数。
