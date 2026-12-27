# 将逐组估计变成总次数

## G1484a　少一个纵次数的作用

假设各组满足 $(r_a+1)k_a\ge B$。由 G1483，在 $t=b_a+z^{1-k_a}u$ 有 $\deg_z W\le E_a$，从而 $\deg_z I\le 2E_a$。若 $I\ne0$，记总次为 $i$，最高齐次式为 $I_i$。于是
$$
      i\le\max_a\{2E_a+(r_a-1)k_a\}
             =\max_a\{2B-(r_a+1)k_a\}.                       \tag{1484}
$$
否则对每个 $a$ 和 $0\le j<r_a$，在 $t=b_a$ 有
$$
          \deg_z\partial_t^j I\le2E_a+j(k_a-1)< i-j .
$$
但 $z^{i-j}$ 的系数正是 $\partial_t^j I_i(a,1)$，故全为零。这强迫 $I_i(t,1)$ 被 $S(t,1)$ 整除，与 $\deg_t I\le B-1$ 矛盾。

## G1484b　只有单根和二重根时

单根在 (1484) 中给零，二重根给 $(2B-1)/3$。因而如果所有 $r_a\le2$，则
$$
                    \boxed{\quad 3\deg I\le2B-1 .\quad}       \tag{1484a}
$$
约定零多项式次数为负无穷。这里用到的是 $I$ 的总次数，只有 $\deg_t I<B$ 还不足以继续。这个估计没有假设二重根只有一个。
