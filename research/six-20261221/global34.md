# 不作投影就能计算的总次数

## G822a　同一张平面上的各个方向

设 $U,V\in\mathbb C[s,z]$。本章给出一个与 G816 不同的比较。给定整数 $B>1$ 和一组正整数 $k_i$，$\sum_i k_i=B$。设在 $s=\infty$ 有不同的方向 $a_i$，局部图为
$$
    f=1/s,\quad Z=fz,\qquad
        Z=A_i(f)+f^{\lambda_i}v,\qquad A_i(0)=a_i,
        \qquad\lambda_i=(B-\mu_i)/k_i>0 .                   \tag{822}
$$
各 $A_i$ 为幂级数，$v$ 不定，$\mu_i$ 是非负有理数。对普通方向取 $k_i=1,\ \mu_i=0$。允许不同的图在共同开根后给出。说多项式属于 $\mathcal V_n$，是指在各图的极阶至多为 $n\mu_i$。$n\ge0$，这里没有先限制总次数。

令 $F$ 是 $\mathcal V_n$ 的非零元素，$d=\deg F$，$F_d$ 为最高齐次部。则
$$
 \begin{gathered}
     m_i(d,n)=\max\{0,\lceil k_i(d-n\mu_i)/(B-\mu_i)\rceil\},\\
       \prod_i(z-a_i s)^{m_i(d,n)}\mid F_d,\qquad
                         \sum_i m_i(d,n)\le d .              \tag{822a}
 \end{gathered}
$$
事实上 $f^d F(f^{-1},Z/f)$ 模 $f$ 即 $F_d(1,Z)$。若 $a_i$ 在其中重数为 $m$，将 $Z$ 按 (822) 代入后 $v^m$ 系数的阶恰为 $m\lambda_i$。因为整个式子的阶至少为 $d-n\mu_i$，即得。总和取等时 $F_d$ 唯一到常数倍。

## G822b　第一条普遍界

只要存在一个 $\mu_i>0$，就有 $d\le Bn$。否则 $(d-n\mu_i)/(B-\mu_i)\ge d/B$，且某一处严格，违反 (822a)。当 $d=Bn$ 是整数且 $n$ 是整数时，等号强制各重数为 $nk_i$。不要求 $\mathcal V_n$ 中真的存在取等的多项式。
