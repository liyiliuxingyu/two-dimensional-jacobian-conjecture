# 不依赖有限枚举的另一条结论

## G1825a　量词

下文证明
$$
 \boxed{\ \text{对所有充分大的 }c,\quad
    \eta=1,\ C=2\ \Longrightarrow\ r_0\text{ 只有有限种可能}.\ } \tag{1825}
$$
这个结论逐个固定 $c$。它既不给出所有 $c$ 共有的宽度上界，也没有给出“充分大”的显式起点。因而不能将 (1824)、(1825) 拼成对每个 $c$ 的结论。

只要证明对所有充分大的 $c$，每个 G1823 的待验四元组都有至少两个满足 (1822) 的素数即可。反设有一列失败四元组，$c\to\infty$。下文不断取子列，仍记作原来的字母。目标是在某个子列上得到数目趋于无穷的适用素数。

## G1825b　取极限前的精确关系

设
$$
       t_c=k/g,\quad \alpha_c=\nu/g,\quad
       \frac hg=\frac{t_c^2}2-\frac{2k+1}{2g^2}.
$$
故 $g,h$ 同趋于无穷，$1/2<t_c<1$，且 $g=O(h)$。有两种可能，可取子列固定其中一种。
$$
   \begin{array}{ll}
     2\nu\le R:&0<\alpha_c\le t_c-1/2,\\
     \nu=R:&\alpha_c=2t_c-1,\qquad R\mid h .
   \end{array}
$$
后一行因为 $R\mid D$ 且 $\gcd(R,g)=\gcd(2k,g)=1$，这里 $D$ 奇且 $2D\equiv-1\pmod k$。取 $t_c\to t,\ \alpha_c\to\alpha$。第二种有 $2t-1\le t^2/2$，所以 $t\le2-\sqrt2$。总之
$$
         0\le\alpha\le1/2,\qquad t\ge1/2+\alpha/2 .          \tag{1825a}
$$
