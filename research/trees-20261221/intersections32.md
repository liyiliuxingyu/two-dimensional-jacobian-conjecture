# 首次分离的禁区

## G736a　直接用 U 的全部根

取 G718 的 $f,W$ 和固定一般 $u$。把 $U-u$ 沿 $f=0$ 的全部 $N$ 个 Puiseux 根记为 $W_j$，允许开根。若至少两根，置
$$
            \sigma=\min_{i\ne j}\operatorname{ord}_f(W_i-W_j).
$$
在本章 $N>1$，一般 $u$ 各根不同。所有严格低于 $\sigma$ 的项都相同，故只含整数幂。减去这部分，以 $W=f^\sigma z$ 表示新坐标。取
$$
                      A=N(D_b-\sigma).
$$
只要 $\sigma<D_b$，就能用 (735)。事实上 $U-u$ 对 $W$ 的首系数阶是 $-ND_b$。$P$ 是非零常数乘全部 $z-\xi_j$ 的积，$\xi_j$ 为各根在 $\sigma$ 处的系数，故恰有 $N$ 次且至少两个不同根。若先取某个一般复数 $u$，这些计算只是简单的复 Puiseux 开根，$P$ 由 $U$ 的首项唯一确定。

## G736b　正、负两种分离

当 $D_b>0$，不可能 $\sigma<0$，否则 $-1<c N=\sigma/(D_b-\sigma)<0$，(735b) 强迫一次多项式有至少两个零点。若 $0<\sigma<D_b$，则
$$
     \boxed{\quad \sigma>D_b/2,\qquad
           \exists\, m<N:\quad \frac{\sigma m}{N(D_b-\sigma)}
                                    \in\mathbb Z_{>0} .\quad} \tag{736}
$$
其中 $m$ 是某个根重数。因为 $L$ 若无极点只能是一次式，仍与两个零点矛盾。因此有 (735b) 的至少一处极点，得证。若 $\sigma\ge D_b$，当然也有 $\sigma>D_b/2$，但不能再断言所示整数存在。

当 $D_b<0$ 且 $\sigma<D_b$ 时，$c<0$，(735b) 给出
$$
      l=-\frac{\sigma}{D_b-\sigma}\in\mathbb Z_{\ge2},
          \qquad
      \sigma=\frac{lD_b}{l-1},\qquad
      l\,m\ne N\ \text{对每个根重数 }m.                      \tag{736a}
$$
而且根的不同数目不超过 $l$。这些是一般代数条件，尚未用到同一位置的极组配对。
