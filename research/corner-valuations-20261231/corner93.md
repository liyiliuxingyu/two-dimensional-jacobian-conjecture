# 在同一角点选择两个变量

## G6048a　不限定非固有值集的曲线

取 [G1334](../heights-20261222/setup41.md) 的矩形归约。设雅可比为 $K\ne0$，源为 $X,Y$，目标坐标在源上为 $P,Q$。矩形顶点分别为
$$
     (a,b)=(pA,pB),\qquad(qA,qB),\qquad
     A>B>0,\quad p>q>1,\quad(p,q)=1 .
$$
沿用 $[X^a]P=Y^b$。在角点使用环
$$
        \mathcal R=\mathbb C[[X^{-1},Y^{-1}]][X,Y].
$$
每个元沿两个坐标的指数分别有上界。首角单项式乘常数项为一的幂级数是单位。对这种单位开根时先取公共分母。只要所得首项两指数都是整数，展开仍属于 $\mathcal R$。

## G6048b　常系数的公共分母

按 [G1335](../heights-20261222/groups41.md) 写 $T=P^{1/a}$，首项 $XY^{b/a}$，则
$$
        Q=\sum_{i>1-a} c_i T^i+cY^{1-b/a}T^{1-a}
                             +O_X(T^{-a}),\qquad c=K/(a-b).
$$
这里 $c_i$ 是复数，$O_X$ 只按 $X$ 次数。非零 $c_i$ 满足 $bi/a\in\mathbb Z$，由逐项比较横向最高次可得。取
$$
   h=\gcd(a,\{i:c_i\ne0\}),\quad b_0=bh/a,\quad L=h-b_0,\quad n=a/h.
$$
于是 $b_0,L$ 为正整数。$h\mid A$，故 $n=p A/h$。本卷前段的 $n$ 是不同截断的个数。
