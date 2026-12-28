# 另一个像给出的行列和

## G2063a　共有远支组成非负整矩阵

每个 $\mathcal B$ 分量 $C$ 与每个 $\mathcal E$ 分量 $C'$ 的 $c(C,C')$ 组成矩阵，行和为 $v_C$，列和为 $v_{C'}$。因为两侧各有一份相同的 $M-(Nn+1)$ 个标号，无重复无遗漏。由 G2059，
$$
           0\le c(C,C')\le
                       \left\lfloor\mathcal Q(C,C')/\beta\right\rfloor .
$$
特别允许多条分量时，不能只看一个上界的总和。对任意一组行 $I$ 和任意一组列 $J$，还必须有
$$
        \sum_{C\in I}v_C-\sum_{C'\in J}v_{C'}
               \ \le\sum_{C\in I,C'\notin J}
                    \left\lfloor\mathcal Q(C,C')/\beta\right\rfloor .
$$
只需将这些行的标号按是否落到指定列内分开。若从有限点局部计算已得每对分量的交长 $I_{C,C'}$，则必须有 $\beta\mid\mathcal Q(C,C')-I_{C,C'}$，且商即为矩阵对应项。

## G2063b　用投影核对

对一条 $\mathcal B$ 分量和一条 $\mathcal E$ 分量分别计算与另一种像的完整拉回的交长，得
$$
 \begin{aligned}
   A_C+\mathcal Q(C,\mathscr C_{\mathcal E})-\beta v_C
                      &=\ell_C S_{\mathcal B,\mathcal E},\\
   (n+1)D_{C'}+\mathcal Q(C',\mathscr C_{\mathcal B})-\beta v_{C'}
                      &=\ell_{C'} S_{\mathcal B,\mathcal E}.
 \end{aligned}                                                 \tag{2063}
$$
这是因将另一像的方程限制到本分量的正规化，可先限制到像参数，再按局部次数拉回。第一行只用于 $\mathcal B$，第二行只用于 $\mathcal E$。这两条式子连同 G2062 涉及相同的 $\mathcal Q$，却来自两种不同的相交。
