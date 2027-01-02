# 逐个因子读取极阶下降

## G6620a　每个约数都给一个界

沿 G6619，$s>1$，取 $\eta$ 阶为 $d>1,\ d\mid s$。换片为
$$
          T'=\eta T,\qquad
          w'=\eta^{-1}\big(w+T^{s-1}(H(T)-H(\eta T))\big).
$$
因 G6617 的同一不动点论证，
$$
          k_d=\max\{k\mid e_k\ne0,\ d\nmid k\}
$$
必存在。因此 $\gcd(s,\{k\mid e_k\ne0\})=1$。从中心线读得新的短边极阶和底零阶
$$
                         (t',s')=(k_d-s+1,1).
$$
确实两张平面之间是常数伸缩和非零 Laurent 平移，负幂均至多为 $-2$。由 [G6530](../double-origin-20261231/fixedrectangle99.md) 新矩形化可保留 $T$ 为长边，平移短边的多项式不会改变中心极阶。

## G6620b　与先前三次构造比较

对本原 $s$ 次根，若 $s\nmid t$，得到 $t'=t-s+1$，同 [G6516](../conjugate-intersections-20261231/recenter98.md)。若 $s\mid t$，则 $k_s<t$，给更小的 $t'$。若取其他约数，还可能继续减小。无论如何，当 $s>1$ 时 $2\le t'<t$。

这里新旧平面之间的扩张次数是 $s$，而 [G6502](../conjugate-intersections-20261231/smallroot98.md) 所在三次构造另有三次因子。若同时要求保留目标次数比，还要检查新的最高项，下一章给出不经过目标消项的计算。
