# 降到一阶的消去

## G1609a　去掉最高两阶导数

定义
$$
  W=4v_2+a_1 v-2vv',\qquad
  M=3v L_3-v^2\partial L_2-W L_2 .
$$
$\partial L_2$ 表示先作用 $L_2$ 再求导。三阶项完全相消，二阶项剩余为
$$
  3v(vv_2+a_1 v^2/2)-v^2(vv'+v_2+a_1v)-Wv^2/2=0 .
$$
因此 $M=R\partial+S$，由 G1606b 得 $\deg R\le6,\ \deg S\le5,\ \deg W\le3$。为判断次数是否下降，取 $w^x$ 在 $M$ 下的 $w^{x+5}$ 项。由 $[w]a_1=-Nd$，
$$
            [w^3]W=4e-(N+4)d^2=d^2(N-2-2c).
$$
于是 (1608a) 给
$$
 \begin{aligned}
   x[w^6]R+[w^5]S
     &=3dP_3(x)-d^2(x+N-2c)P_2(x)\\
     &=\tfrac12 d^4\delta(x-N).
 \end{aligned}                                                \tag{1609}
$$
特别 $\deg R=6$。这里不必对 $P_2$ 的第二个根做除法。

## G1609b　对数导数

对 $Y$ 用 (1607)，有
$$
      MY=O(w^{h+3-N}),\qquad
      \eta=Y'/Y,\quad \chi=-S/R,\qquad
      \eta-\chi=O(w^{h-2N-3}).
$$
确实 $3vL_3Y$ 至多为 $h+1-N$ 次，另两项至多为 $h+3-N$ 次。除以 $RY$ 得末式。特别 $\chi=N/w+O(w^{-2})$。下一步只用 $\chi$ 的分母次数和无穷展开，无须分类有限点的极点阶数或留数。
