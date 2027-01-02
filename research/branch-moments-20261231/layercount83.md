# 从旧曲线的交长重算厚轴交长

## G5307a　换底前逐层计数

厚轴与普通部分在旧环上的交长分量记 $\sigma_a$。由互素因子 $z^e,G$ 有
$$
  0\to B^0\to L\oplus C\to S/(z^e,G)\to0 .
$$
最后一项按 $z$ 次过滤，$i$ 层是 $z^i$ 乘 $\mathbb C[[v]]/(v^r)$，$0\le i<e$。这是因为 $z$ 在 $S/(G)$ 上为非零因子。计数 $i-eu$，$0\le u<r=jk(2\delta-1)+1$，得
$$
 \sigma_a=ek(2\delta-1)+n_a,\quad
 n_a=\#\{0\le i<e:i\equiv a\bmod j\}.
$$
逐层每满 $j$ 个便各权一次，最后一项权为 $i$。$\delta=0$ 时 $j=k=1$，直接代入也成立。

## G5307b　与另一条计算路线相交

置 $\tau_a=\ell(((H\oplus R^+)/B)_a)$。在共同空间中先扩大两个投影，再扩大原环，得到
$$
   \begin{aligned}
    \tau_a&=\sigma_a+\lambda_a+T_a-D\delta\\
           &=\lambda_a+\lambda_{c-a}-ek+n_a .
   \end{aligned}
$$
这独立恢复了 [G5094](../outer-cycles-20261230/charlength81.md)。若两块非空，$\tau_0\ge1$，因为常数必须相等。又由 G5306 可读出
$$
             (2ek-D)\delta\le\lambda_a\le 2ek\delta .
$$
右端只用到 $I^0_{c-a}\subset I_{c-a}$，没有用普通图的判别式。
