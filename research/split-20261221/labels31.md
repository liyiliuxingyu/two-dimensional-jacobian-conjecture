# 情形 II 至多两个高重底值

## G664a　两个标记的记账方式

恢复 G650–659 的情形 II。用表中两个标记分别写 $M_i,\gamma_i$ 表示 (657a) 的 $M,\gamma$，暂不使用 G655 的轴下标。$\ell=0$ 时每个标记取一个无穷点。$\ell=1$ 时两项都取相同的数据，若 $j$ 奇，按开根前的有理指数 $M$ 各记一次，实际极点上零阶为 $2M$。置
$$
  n_i^*=
    \begin{cases}q b_i=p+r_i,&\epsilon_i=1,\\
                   p=q b_i+1,&\epsilon_i=0 .
    \end{cases}
$$
令 $\delta_i=q$ 若 $\epsilon_i=0$。总有 $n_i^*=pq m_i/\delta_i$，且 $n_1^*+n_2^*=n$。置 $L_i=M_i/m_i$，两个伸缩图的阶为
$$
                 R_i^*=\delta_i L_i .
$$
若 $\ell=0$ 则 $L_i$ 为正整数，$\ell=1$ 时 $2L_i$ 为正整数。上标星号避免与轴极阶混淆。

由 (662a) 在一般 $H$ 曲线上计算 $t-b$ 的零点，每个有限交点按重数贡献 G663 的 $N_b$ 中的相应项，其余零点正是 G655b 的无穷端。故
$$
                  M_b=\sum_{\gamma_i=b} M_i .                 \tag{664}
$$
特别 G663 的高重根集合 $\Gamma$ 就是 $\{\gamma_1,\gamma_2\}$。这里只确定个数至多为二，未要求二者相同。

## G664b　和原源极组核对

任一原源极组取一般终式参数。此时 $H$ 极阶为 $\lambda$，$U/H^q$ 有超越剩余，$V/H^p$ 是 G658a 的某个 $v$。比较 (658)、(659) 和 (660) 得
$$
               \gamma_\alpha=\gamma_i,\qquad
                    \sigma_\alpha=R_i^*\lambda_\alpha .
$$
取相应图即可，因为 $t$ 是 $U,V,H$ 的有理函数，一般首项不会在超越剩余上消失。组的 $b_i$ 由 $v$ 的次数认出，因而 $m_i,\delta_i$ 也确定。若 $\gamma_1\ne\gamma_2$，每个 $b=\gamma_i$ 只接收其对应标记的组，于是
$$
      M_i=M_b=\frac1h\sum_{\gamma_\alpha=b}
                   m_i\delta_i L_i\lambda_\alpha,\qquad
              \sum_{\gamma_\alpha=b}\delta_i\lambda_\alpha=h .
$$
特别当两个最高部因子相同时也成立。再由 (663)，在所有情形都有
$$
                    n_b=\sum_{\gamma_i=b} n_i^* ,              \tag{664a}
$$
因为两者相同时只需用总和。
