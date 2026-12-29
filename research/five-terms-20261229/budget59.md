# 两个端点的总次数预算

## G3367a　一个不限项数的问题

重新设
$$
 F=\sum_i c_i s^{a_i}z^{b_i}W^{k_i},\quad
 Z_i=c_i P^{a_i}Q^{b_i}w^{k_i},\quad
 J=\sum_i k_i Z_i,\quad R_i=Z_i/J .
$$
假定 $\sum Z_i=0$，$J\ne0$，$w\in E^*$，指数满三维，$0=\min k_i<n=\max k_i$，且最小和最大各只出现一次。两端下标记为 $-$ 与 $+$。其他根次数允许重复。交换 $P,Q$ 使 $p=\deg P\ge q=\deg Q$。先作一个条件推导，只假设
$$
         R_i\in\mathbb C[x,y]\quad\text{对所有 }i,\qquad
         L=\max_i\deg R_i,\qquad 2L<p+q .                   \tag{3367}
$$
将证明这些假设已经矛盾。这里不要求三角形面，也不要求 $F$ 不可约。

## G3367b　大次数轴上每一项都要出现

令 $\nu$ 取遍源平面的仿射素因子。因为 $R_i$ 全正则且 $\sum k_i R_i=1$，每处都有 $\min_i\nu(R_i)=0$。因为 $\sum R_i=0$，最小值至少取到两次。两轴之外 $\nu(w)=0$，否则原式的唯一极端项给出唯一最小值。

沿 $P$ 因子有 $\nu(P)=1,\nu(Q)=0$。若 $t=\nu(w)$，则
$$
       l_i(t)=\nu(R_i)=a_i+k_i t-f(t),\qquad
                      f(t)=\min_i(a_i+k_i t) .               \tag{3367a}
$$
以 $\mathcal P$ 表示这些 $t$ 的集合。每个 $i$ 至少在某个 $t\in\mathcal P$ 上有 $l_i(t)=0$。否则无重因子的 $P$ 整除非零 $R_i$，但 $\deg R_i\le L<p$。这里用的是同一轴上各个因子的并，不要求 $P$ 不可约。
