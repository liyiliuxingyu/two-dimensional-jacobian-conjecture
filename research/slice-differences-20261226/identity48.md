# 变分方程和一个范数界

## G1934a　只要求行号小于大素数

按 [G1869](../terminal-pairs-20261223/subgroup47.md) 推出
$$
    \sum_{u=1}^{h-1}D_u C_{n-Pu}
      \left(\frac1{Pu}+\frac1{n+P(h-u)}\right)=0
                       \qquad(1\le n\le s).                   \tag{1934}
$$
这里 $P$ 可以小于 $h$。确实幂和之差只在 $P$ 的倍频出现，而 $n<P$，故一阶卷积的两个下标中至多一个改变。另一因子的下标模 $P$ 为 $n$。在特征零中关于切片 $z$ 有系数属于 $\mathbb Q(\mu_h)$ 的等式，权为 $z^n$。因本原 $P$ 次根在该域上次数为 $P-1$，各切片的系数相等，相减即 (1934)。在这一步没有约化分母。

## G1934b　不同的自同构可以分别取均方

对 $K=\mathbb Q(\mu_a)$ 和 $w\in K$，记 $\mathcal N_a(w)=|N_{K/\mathbb Q}(w)|^{1/\varphi(a)}$。若 $f$ 为 $\mu_a$ 上的整数值函数，且 $\gcd(j,a)=1$，则
$$
      \mathcal N_a(\widehat f(j))^2\le
                 \frac a{\varphi(a)}\sum_y|f(y)|^2 .           \tag{1934a}
$$
将各共轭的模方作几何与算术平均比较，再补入非本原频率并用正交性即可。若 $0\ne w\in T\mathbb Z[\mu_a]$，$T$ 为正整数，则 $\mathcal N_a(w)\ge T$，因为 $w/T$ 的范数为非零整数。
