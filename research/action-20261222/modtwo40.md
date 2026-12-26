# 四次式约化后的平方关系

## G1317a　读出全部最低项

在 (1315) 中乘 $2^{N-w(N)}$ 后取剩余类，由 G1316 只余 $a+2b=N$ 且相加无进位的项。对每个这样的项，去掉二的幂后，分子分母的奇整数部分在剩余域都为一。因此
$$
     0=\sum_{\substack{a+2b=N\\ w(a)+w(b)=w(N)}}
                 \overline{(A/2)}^{\,a}\overline B^{\,b}
           =\left(\overline{(A/2)}^{\,2}+\overline B\right)^{N/2}.
$$
最后一式由特征二的幂展开得到。把 $N/2$ 的每一个非零二进位分配给 $a/2$ 或 $b$ 即可。于是得到任一整根仿射图上的条件
$$
            \boxed{\quad v(A)\ge1,\qquad
                     \overline{(A/2)}^{\,2}=\overline B .\quad} \tag{1317}
$$

## G1317b　直径为一的图

先把原根 $b_i$ 同时缩放到 $\min_i v(b_i)=0$。若有两个根之差为单位，直接取 $x_i=b_i,\ G=F$。否则所有根都约化到同一个非零值。取 $v(\delta)=\min_{i\ne j}v(b_i-b_j)>0$，置 $b_i=b_1+\delta x_i$，$G=\prod(T-x_i)$。两种图上 $x_i$ 皆整，至少有两个不同剩余类，且 (1317) 均成立。

因 $\overline G'=\overline C$，只有两种可能。若 $C$ 为单位，四个剩余类互异。否则 $\overline G$ 为平方，恰有两对不同的二重根。两图上都由 (1314) 有
$$
           (G'(x_i)/G'(x_j))^k=(b_j/b_i)^s .                 \tag{1317a}
$$
