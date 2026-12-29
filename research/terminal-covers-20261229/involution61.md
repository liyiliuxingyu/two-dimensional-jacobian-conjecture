# 五列检测公式

## G3492a　对换两对列

固定 $g\in\mathcal S$，记它逐点固定的三个原始列为 $a,b,c$。给定任意两列 $x,y$ 都在这三列之外，允许 $x=y$。置 $v_i=g(x_i)$，则各 $v_i$ 互异，且不在 $a,b,c$ 三列。它们甚至可在整个阵列之外。作
$$
  P=\prod_i(a_i\,v_i)(b_i\,c_i),\qquad
  C=P[y\,b\,c]P^{-1}.
$$
$P$ 是把纯双对换用 $g$ 共轭的结果，故在 $G$ 内。$C$ 为 $(P(y_j)\ c_j\ b_j)$ 的乘积。这里 $P(y_j)$ 要么是 $y_j$，要么等于唯一一个满足 $v_i=y_j$ 的 $a_i$。

## G3492b　保留一列

记命中的对应为 $\mathcal P=\{(i,j):v_i=y_j\}$，两投影均单射。取第五列 $d$，只须不同于 $a,b,c,y$，允许等于 $x$。于是
$$
 C(c_i)=b_i,\qquad C(d_i)=d_i,\qquad
 C(a_i)=
 \begin{cases}
 c_j &(i,j)\in\mathcal P,\\
 a_i &i\notin\operatorname{pr}_1\mathcal P.
 \end{cases}
$$
后一式尤其排除了把未命中的 $a_i$ 搬到另一行的可能。取
$$
        T=C[a\,c\,d]C^{-1}[a\,b\,d]^{-1}
          =\prod_{(i,j)\in\mathcal P}(a_i\,c_j\,b_i).
$$
确实左侧前半是 $(C(a_i)\ b_i\ d_i)$ 的乘积。未命中的轮换两两抵消，命中者只须逐对相乘。
