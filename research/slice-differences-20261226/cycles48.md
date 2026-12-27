# 每个轨道的整数支数和总分歧

## G1985a　还原整个旋转轨道

在 $u$ 的 $jD$ 次单位根群作用下，$\omega$ 将 $(u,v)$ 变为 $(\omega u,\omega^{-De}v)$。它保持 $U,V$，故置换所有第一坐标的根以及由它们组成的层。节点 $C$ 的稳定子阶为 $Dg_C$。确实节点由宽度 $q$ 和公共截断确定，稳定等价于 $\omega^{D(e+\lambda)}=1$ 对截断中的每一项都成立。因此节点轨道大小为 $j/g_C$。

同一轨道内 $B_C,\sigma,g_C$ 不变。由 G1982b，整个轨道的开根解数是 $(j/g_C)(S d_i/r)B_C$。每个商解有 $jD$ 个开根解，每条商支有 $K_C$ 个共轭。因此每个轨道给出的支数正好是
$$
            M_C=\frac{d_i B_C}{A_C}\in\mathbb Z_{\ge0}.
                                                               \tag{1985}
$$
以 $\mathcal O$ 表示全部层中这样的轨道，每轨选一个代表。设 $\mu$ 仍为光滑图的局部次数。本局部部分在商图中给出的自身普通支满足
$$
 \begin{aligned}
       (\mu-em)/j&=\sum_{C\in\mathcal O} M_C K_C,\\
       \mathcal R&=\sum_{C\in\mathcal O} M_C(K_C-1),\\
       (2m\delta_{\rm br}-m+1)/j
                  &=\sum_{C\in\mathcal O} M_C K_C\alpha_C .
 \end{aligned}                                                \tag{1985a}
$$
第一式按一般片数，删去光滑图上 $em$ 个临界片。第二式是实际有限分歧。第三式是逐支交数。这里 $\mu$ 不是一般 Keller 映射的总次数。

## G1985b　节点数公式没有负项

$B_C=(h_i-1)H+1-h_i b_C$ 实际严格为正。因为 $K>2$，$H=NK\ge2N+1$，$h_i\ge2$，$b_C\le N$，故
$$
                 B_C\ge(h_i-2)N+h_i\ge2 .
$$
所以每个轨道都出现。完全不分歧的充要条件是每个 $\alpha_C g_C$ 都是整数。此处所有数据只用第一坐标的根和像支特征指数，加上 $e,j$。它们给出局部单值的轮换长度，尚未指定沿全局路径如何识别标号。
