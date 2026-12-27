# 将二阶变分按同一分母集中

## G2104a　只有三类下标

在 (1922) 取 $n=1$。按 [G1928a](../terminal-pairs-20261223/pairings47.md) 同样合并六个排列。这里 $D$ 不再无平方因子，所用的支持条件为
$$
  pP\mid I,\quad P\mid J,\quad p\mid K,\quad
                       I+J+K\equiv1\bmod D .
$$
确实非零差必须有一个频率 $I$ 被 $pP$ 整除。剩下的两项都非本原，必各取一个不同的素因子。因此 $J\equiv1\bmod p$，$K\equiv1\bmod P$，不可能有第二个发生变化的因子，也没有零频率。各取 $1,\ldots,D-1$ 的代表，得
$$
 \begin{aligned}
       0&=\sum \Delta_I S_J^+ S_K^+ R(I,J,K),\\
       R&=C(I,J)+C(I,K)+C(J,K),\\
       C(i,j)&=\frac{1+i+j+D\mathbf1_{i+j>D}}{ij}.
 \end{aligned}                                                \tag{2104}
$$

## G2104b　固定 $K$ 后重排

令 $1\le c<p,\ Pc\equiv1\bmod p$，此处重新使用字母 $c$。所有合法的三元组恰好由
$$
 \begin{gathered}
   0\le r<p,\quad t=c+pr,\quad v=h-t,\quad K=1+Pv ,\\
    1\le u<p,\quad a=pu,\quad\delta=\mathbf1_{u>r},\quad
       b=t-a+\delta h,\quad I=Pa,\quad J=Pb
 \end{gathered}                                                \tag{2104a}
$$
给出。此时 $I+J+K=1+(1+\delta)D$。若 $\delta=0$，每对之和至多为 $D$，若 $\delta=1$，每对之和严格大于 $D$。所以
$$
       P^2 R=\frac{2(IJ+IK+JK)+(1+\delta D)(I+J+K)}{abK}.
                                                               \tag{2104b}
$$
分界处没有把等于 $D$ 计入额外项。
