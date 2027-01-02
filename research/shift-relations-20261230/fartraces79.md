# 如果一个分量只有远支

## G4994a　迹给出的高精度逼近

假设存在一个没有近支的非空分量，令 $J$ 为其远点标号集合，$m=|J|$。每个支在无穷不分歧，所以 $m$ 就是该分量到 $\Gamma$ 的次数。对 $1\le k\le3q$，记 $P_k(b)$ 为 $w^k$ 在该分量上的迹。它是多项式。由 G4989，
$$
 \begin{aligned}
     A_k(T)&=\sum_{\alpha\in J}T^k A_\alpha(1/T)^k,\\
     P_k(b)&=A_k(T)+O(b^{-8q-5}),\\
     [T^k]A_k&=\sum_{\alpha\in J}\alpha^k .
 \end{aligned}
$$
这里 $4(k-N-M)+3\le-8q-5$，即使 $k=3q$ 也成立。$A_k$ 属于 $\mathbb C((T^{-1}))$，最高指数至多为 $k$。

## G4994b　要证明的稀疏性

下面证明一个不依赖于分量存在性的引理。若 $A(T)$ 是最高指数为 $r$ 的 Laurent 级数，$1\le r\le3q$，且对某多项式 $P(b)$ 有
$$
                P(b)-A(T)=O(b^{-8q-5}),\qquad
                    T=(V^\circ/a)^{1/N}\sim w_0 ,
$$
则 $r=N$。这就迫使 G4994a 的幂和在 $k\ne N$ 时消失。只需对 $k$ 的首项判断，不必知道完整的迹。
