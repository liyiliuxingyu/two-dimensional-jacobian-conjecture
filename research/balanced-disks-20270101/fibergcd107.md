# 底纤维上的公因数可由末组恢复

## G7221a　每个底值只有一个附着点

在 $Y_\infty$ 处记 $m=B_0$。底值 $c$ 上的全纤维与 $Y_\infty$ 交数一，故只有一个分量 $V_0$ 与它相交，并且交数一，纤维重数一。记 $p_j$ 为该底纤维分量 $V_j$ 在 $D$ 中的重数，零值也保留。令
$$
       g_c=\gcd(m,\operatorname{ord}_c a_0),\qquad
       b_c=\gcd\big(m,\operatorname{ord}_c a_0,
                            \{N_O/l_O:O\mid c\}\big).
$$
由 G7214b，$p_0\equiv-\operatorname{ord}_c a_0\bmod m$，故 $\gcd(m,p_0)=g_c$。若有任何正 $p_j$，G7210 的连通性要求 $p_0>0$，而且所有正 $p_j$ 落在同一方向。

## G7221b　一边整除

记 $b'_c=\gcd(m,\{p_j\})$。按 G7211，$D\cdot V_j$ 是零或对应的 $N_O/l_O$。交数由本纤维上的各 $p_j$ 与水平重数 $m$ 计算，故都被 $b'_c$ 整除。又 $b'_c\mid g_c$，因此 $b'_c\mid b_c$。

相反的整除需要从交数恢复分量重数，单凭 G7210 的实数域负半定式不够，因为这里要在任意合数模数下工作。
