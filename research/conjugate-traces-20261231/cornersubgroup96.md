# 角点标号的交和乘积

## G6296a　确切数目

满足 G6295 的解全部由
$$
     (\widehat x,\widehat y)\longmapsto
           (\zeta\widehat x,\zeta^{-1}\widehat y),
                                \qquad \zeta^\lambda=1
$$
给出。反过来每个变换都给出固定 $U,V$ 的嵌入。确实这些变换作用于 $\mathbb C[[x^{-1},y^{-1}]]$ 的分式域，由逆坐标的形式自同构共轭得到。限制到 $L$ 后像都在 $K$ 的代数闭包中，且由 $X$ 的不同首项可分。任一正权把这个形式环单射地送入相应完成，因非零级数的最低权部分为有限非零和。因此在所有嵌入中恰有 $\lambda$ 个满足 $d(X)>0$。

## G6296b　对中间域的限制

设 $K\subseteq F\subseteq L,\ [L:F]=k$。使上式逐点固定 $F$ 的 $\zeta$ 构成子群 $\mu_l\subseteq\mu_\lambda$，$l$ 与正权无关。恰有 $l$ 个 $F$ 共轭的 $X$ 有极点。取
$$
                   H(Z_1)=Z_1^k+\sum_{i=1}^k a_i Z_1^{k-i}
$$
为 $x$ 在 $F$ 上的最小多项式，其次数为 $k$ 由 [G6280](../omitted-exponents-20261231/generates95.md)。把 $Z_1=xv$ 代入再除以 $x^k$，在任一正权处的剩余多项式为
$$
                          v^{k-l}(v^l-1).
$$
此处的群首先作用在形式分式域上。由 $l$ 个局部标号只得 $l\le k$，单凭数量不能说 $l\mid k$。
