# 两个首值的任意固定单项式都有小高度

## G2375a　使用本原整系数极小多项式

对非零代数数 $\alpha$，写其本原极小多项式为 $a\prod_{i=1}^D(Z-\alpha_i)$，$a>0$。令
$$
          h(\alpha)=\frac{\log a+\sum_i\log^+|\alpha_i|}{D},
                        \qquad \log^+s=\max(0,\log s).
$$
由反向多项式，$h(\alpha^{-1})=h(\alpha)$。由 G2336a 及各共轭等重出现，$h(\alpha^l)=l h(\alpha)$ 对正整数 $l$ 成立。若在数域 $F$ 中有 $\alpha=X/Y$，$X,Y$ 是非零代数整数，则
$$
               h(\alpha)\le\frac{1}{[F:\mathbb Q]}
                \sum_\sigma\log\max(|\sigma X|,|\sigma Y|).
$$
确实 $\prod_\sigma(\sigma Y\cdot Z-\sigma X)$ 是整式，等于本原极小多项式的相应次幂乘非零整数。比较最高系数及模超过一的根即得。

## G2375b　不需给负幂另找根界

对 G2366 中两个不同首值 $c_1,c_2$，取固定 $(u,v)\in\mathbb Z^2\setminus\{0\}$，令 $\alpha=c_1^u c_2^v$。由 G2356，$c_j^l=(B_j c_j^l)/B_j$，分子分母都是代数整数，所有共轭绝对值都至多为 $r^{2L}$。按指数正负交换分子分母，再乘起来，得到
$$
                 h(\alpha)\le\frac{2L(|u|+|v|)\log r}{l}
                                      \longrightarrow0 .
$$
而 $\alpha$ 不可能是单位根，因再取幂就违反 G2366。故 $\alpha$ 的次数趋于无穷。否则取有界次数子列，由高度公式知首系数和所有共轭均有界，只有有限多种，某一固定值高度为零。如 G2353a 这将是单位根。
