# 一条严格递减的除数链

## G1011a　有关分母的量词

对每个结点定义
$$
 \begin{aligned}
    d&=\operatorname{lcm}\{\operatorname{den}(j/N):j\in\mathcal J,\ j\le N\theta\},\\
    d_-&=\operatorname{lcm}\{\operatorname{den}(j/N):j\in\mathcal J,\ j<N\theta\}.
 \end{aligned}
$$
空集的最小公倍数记为一。则
$$
       \boxed{\qquad d\mid\gcd(n,N),\quad d_-\mid k_i,\qquad
                    d_-\mid d,\qquad d_-<d .\qquad}           \tag{1011}
$$
事实是，$d_-\mid k_i$ 来自 (1008)，所以 $d_-\mid n$。另由 $n\theta\in\mathbb Z$ 与 $N\theta\in\mathbb Z$，$\operatorname{den}(\theta)$ 同时整除 $n,N$。若 $d_-=d$，则每个 $\theta k_i$ 都是整数，违反 G1006b。这证明了全部断言。

## G1011b　没有单支与继续支混合的结点

子结点的 $d'$ 必整除母结点的 $d_-$。因此每条路径的结点数至多为 $\Omega(N)$，即含重数的素因子数。在整棵树上将不同的 $\theta$ 递增排列，也有同一上界，因为每到一个这样的指数，分母最小公倍数都严格增大。

若有某个子簇只含一根，则 $d_-=1$，不再可能有子结点。于是**其余子簇也都只含一根**。更一般地，子簇重数的最大公因数若为一，必有同一结论。若 $N$ 是素数，只能一次分完全部根。对于没有子结点的结点，因 $d_-=1$，$\theta$ 就是 $\mathcal J$ 中 $j/N$ 的首个非整数值，在各条路径的末端相同。
