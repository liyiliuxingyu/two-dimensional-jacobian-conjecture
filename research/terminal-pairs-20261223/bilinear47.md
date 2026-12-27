# 双线性估计的两次平方

## G1897a　分开两个权函数

设 $M<m\le M_1\le2M,\ N<n\le N_1\le2N$，两个上端均小于 $q$。权的绝对值不超过 $q^{o(1)}$，只在可逆类中取值。令
$$
                 W=\sum_{m,n}\alpha_m\beta_n e_q(a\bar m\bar n).
$$
有
$$
         |W|\le q^{o(1)} MN
            \left(\frac{qJ(M_1)J(N_1)}{M^4N^4}\right)^{1/8}. \tag{1897}
$$
确实第一次对 $m$ 作 Cauchy 不等式得
$$
  |W|^2\le M q^{o(1)}
                  \sum_m\left|\sum_n\beta_n e_q(a\bar m\bar n)\right|^2 .
$$
每个绝对值平方可写为内和的平方再乘一个模一的 $\gamma_m$。展开后按 $n_1,n_2$ 作 Cauchy 不等式，得
$$
  |W|^4\le (MN)^2 q^{o(1)}
     \sum_{n_1,n_2}\left|\sum_m\gamma_m
                e_q\big(a\bar m(\bar n_1+\bar n_2)\big)\right|^2 .
$$

## G1897b　最后的正交性

对每个 $n_1,n_2$ 再用相同办法将绝对值平方改为平方乘一个模一的数。展开后，最后的和形如
$$
                   \sum_{u,v\bmod q} A_u B_v e_q(a u v),
$$
其中 $A_u,B_v$ 的模分别不超过两个区间上倒数和为 $u,v$ 的对数。对 $u$ 用 Cauchy 不等式，再对 $u$ 用正交性，因为 $a$ 可逆，上式的模至多
$\sqrt{qJ(M_1)J(N_1)}$。代回开四次根得 (1897)。
