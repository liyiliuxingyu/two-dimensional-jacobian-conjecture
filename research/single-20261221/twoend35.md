# 新的二次式有一个指定的极点

## G926a　分别读两个端点

在 G925 中，$P,R$ 分别是终点首式代 $\sqrt W$ 后乘 $W^{-1},W^{-p/2}$，由两首式的次数 $2k,pk$ 得
$$
 \begin{array}{c|rr}
                &P&R\\\hline
       \operatorname{ord}_0&-1&-(c-3)\\
       \deg_\infty &2c-2&p(c-1)
 \end{array}                                                   \tag{926}
$$
这里 $\deg_\infty$ 表示最高幂指数。对固定一般 $Q$，$W\to0$ 给 $X=O(t)$，故
$$
      U=\lambda (Q^2-a^2)W^{-1}+O(1),\quad \lambda\ne0,\qquad
                         V=O(W^{3-c}).
$$
后一式用了终点至多给 $p/2$ 阶极点，而固定 $Q$ 后只含整幂。特别 $B$ 在零点正则，$h=-B/(2P)=O(W)$，$G=C-P h^2$ 在零点有单极点。

## G926b　普通图在另一端

像 G898，在普通线上取 $U=v$ 的两根，$X_i=-\Theta-\beta+t^c y_i(t)$。两支用
$$
                    1/W=t/(X_i^2-a^2 t^2)
$$
反解，所得 $t_i$ 之差为 $O(W^{-c-1})$。因此 $Q_i=X_i/t_i$ 的首项为 $-W/\beta$，相差 $O(W^{1-c})$。由 (926)
$$
                 h\sim-W/\beta,\qquad G(\infty)\ne\infty .
$$
这时行列式沿 $Q=\pm a$ 分开消失。即使 $\deg_Q U,\deg_Q V$ 符合 G878，也不能把 (925) 中的右边换成单个 $Q^{p+1}$。
