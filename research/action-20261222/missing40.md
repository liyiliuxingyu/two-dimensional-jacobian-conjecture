# 开根展开的整段空缺

## G1325a　两种根的贡献分开估计

在 $x=\infty$ 取首一的 $T=U^{1/q}=x^B\sum_{j\ge0}T_j(R)x^{-j}$。所有 $T_j$ 仍为 Laurent 多项式。于 $R=\infty$ 令阶的上界以 $R$ 次数表示。由 [G1161](../critical-20261221/data39.md) 的两组根，普通根有中心 $a=O(R)$，根与中心之差为 $O(R^{-k})$。重根组各根为 $O(R^{-\epsilon})$。确实 $t-1$ 的阶为二，平移中心之差为 $O(t-1)$，还要除以 $\lambda$。

给两组分别取首一根，展开为
$$
     \bigg(\sum_{i\ge0}u_i(x-a)^{1-i}\bigg)
               \bigg(\sum_{l\ge0}v_l x^{k-l}\bigg),
    \qquad \deg_R u_i\le-ki,\quad \deg_R v_l\le-\epsilon l .
$$
这些估计由基本对称式及开根逐项相乘即得。第一组的 $i=0,1$ 对第 $j\ge1$ 项的贡献次数至多 $1-\epsilon(j-1)$。若 $i\ge2$，展开 $(x-a)^{1-i}$，需再降 $j-i-l$ 次，次数至多 $-ki+j-i-l-\epsilon l\le j-2B$。在另一端以 $R^{-1}$ 同算。

## G1325b　两端合成

因此当 $2\le j<2B$ 时，两个方向次数均小于一，$T_j$ 是常数，$j$ 奇时因符号不变为零。若 $j>1+1/\epsilon$ 则两个方向次数均负，$T_j$ 必为零。由于 $1+1/\epsilon=B+2L/r_0\le2B-4$，特别
$$
                         T_{2B-2}=0 .                         \tag{1325}
$$
这一空缺不适用于 $r_0=0$，因为那时第一组上界没有严格下降。
