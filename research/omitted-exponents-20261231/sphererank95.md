# 逐节点的局部次数下界

## G6239a　所有后继的公因数

仍设 $\gamma>1/B$。取一个节点，写
$$
       d=a/D,\qquad w=(e-nu)/d>0,\qquad \gcd(w,D)=1 .
$$
用 G6233 的 $m_t=b(u+a h_t)$，置 $c'_0=f$，$c'_t=1$ 于 $t>0$。带符号的整数满足
$$
       c'_t J_t=j_0m_t-W_0=b a r(nD h_t-w).
$$
故 $b a r$ 整除所有非零根方向的 $J_t$。对零方向不能直接约去 $f$，但由 G6231 的配平 $J_0=-\sum_{t>0}J_t$，同一整除成立。特别
$$
       \frac{J_t}{b a r}=nD h_t-w\quad (t>0),\qquad
       \frac{J_0}{b a r}=(nD h_0-w)/f .
$$

## G6239b　球面上的一次开根

令 $G=\gcd_{0\le t\le v}|J_t|$。[G3035](../local-fibres-20261227/signedode56.md)、[G3036](../local-fibres-20261227/necessary56.md) 先将各零极阶除以该处的 $T_0$，再按全部阶的公因数开根。因 $s=v$，没有额外普通零点，故所得次数恰为 $P_*/G$，在无穷的局部次数仍为 $s$。于是
$$
        k_N:=P_* /(ba)\ \ge\ s\, G/(ba)\ \ge\ s r .
$$
节点下标 $N$ 在 $k_N$ 中不指原映射次数。将本式相加，$\sum k_N=k$，得到 G6238 的界。这次它已分配到每个节点，且若在某处 $G>b a r$，该处至少还可多扣去 $s r$。
