# 同像计数允许多条互相平移的曲线

## G5334a　两曲线的交叉项

令 $\eta_{ij}$ 为 $i<j$ 时全部保留分量的 $\eta$ 之和。由 G5331 和 G5333，
$$
 \begin{aligned}
  \sum_p M_{i,p}M_{j,p}
       ={}&n_i n_j-n_j P_i-n_i P_j
                       +\sum_x A_i(x)A_j(x)\\
          &+E_{ij}+\eta_{ij}
                          +\mathbf1_{\{i,j\}\in\mathcal T}B_i .
 \end{aligned}
$$
在互相平移的情形，两个对应参数点的高度不同，故左边没有这部分贡献。$E_{ij}$ 也不取该对位置，不能把一条与自身重合的解析支当成有限交数。

## G5334b　全体求和

置 $E=\sum_{i\le j}E_{ij},\ \eta=\sum_{i\le j}\eta_{ij}$。由 G5332b 得
$$
 \boxed{\begin{aligned}
 \sum_p\binom{M_p}2
       ={}&\binom N2-(N-1)P+\sum_x\binom{A(x)}2\\
           &+E+\eta+\sum_{\{i,j\}\in\mathcal T}B_i .
 \end{aligned}}
$$
其中 $E,\eta$ 均非负，$B_i$ 可为负。所有曲线都有本原多项式参数且无非零平移关系时，代入 $P=N-r-\sum K_i$，即得 [G5115](../outer-cycles-20261230/unionheight81.md)。原式在其假设下通过此次复核。

每个平移类有 $u$ 条曲线时最后一项含 $\binom u2$ 份相同整数。无须按三条以上曲线的共同交点作容斥，因为左边统计的是带重数的无序对。
