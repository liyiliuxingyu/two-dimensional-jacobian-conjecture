# 首个非零幂和本身具有整除性

## G1855a　从所有更小的下标同时取因子

设 $D$ 是任意正整数，$C_0\subset\mu_D$ 非空，$S_j$ 为其幂和。令 $\nu$ 为首个非零正下标，故 $\nu\mid D$。取本原 $D$ 次根 $\xi$，令
$$
           T(X)=\sum_{0\le i<D,\ \xi^i\in C_0} X^i,\qquad
                              S_j=T(\xi^j).
$$
若 $a\mid D$ 且 $a<\nu$，由分圆不可约性 $\Phi_{D/a}\mid T$。所有这些不同的首一因子之积也在 $\mathbb Z[X]$ 中整除 $T$。

## G1855b　同一素数的每个幂都贡献一次

对任意 $d\mid D$，任何素数 $P$ 及 $1\le j\le v_P(d)$，若 $d/P^j<\nu$，则上述因子中有 $\Phi_{P^j D/d}$。对任意正整数 $M$，有
$$
                     \Phi_M(X)\mid\Phi_{P^j M}(X)
                                     \quad\text{在 }\mathbb F_P[X]\text{ 中}.
$$
事实上写 $M=P^t M_0,\ P\nmid M_0$，对 $i>0$ 用
$\Phi_{P^iM_0}(X)=\Phi_{M_0}(X^{P^i})/\Phi_{M_0}(X^{P^{i-1}})$
并在模 $P$ 下比较，得 $\Phi_{M_0}(X)^{P^i-P^{i-1}}$，$i=0$ 则为 $\Phi_{M_0}$ 本身。

取 $d=\nu$，在 $X=\xi^\nu$ 处求值。每个 $P^j\mid\nu,\ j\ge1$ 都贡献一次 $P$，不同素数的因子也可相乘，故
$$
                   \boxed{\quad S_\nu\in\nu\mathbb Z[\mu_{D/\nu}].\quad} \tag{1855}
$$
这只用过 $T$ 有整数系数，不需要 $D$ 为奇数。
