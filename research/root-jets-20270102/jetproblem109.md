# 三阶以后原线上的未知量

## G7336a　原线上的根并不重合

取 $q\ge3$ 且 $\mathcal E_q$ 成立，固定 $c\in I$，写 $\tau=x-c$。由 [G248](../rulings-20261219/orders18.md) 及 [G7303](../local-quotients-20270102/modulusthree108.md)，$G(c,y)$ 次数为 $v$。一般 $\lambda$ 使 $G(c,y)=\lambda$ 有 $v$ 个不同根，且此条件可对有限个 $c$ 同时满足。简单根提升后给出 $y_1,\ldots,y_v\in\mathbb C[[\tau]]$，它们正是这里的原线根。反射或旋转后的相应根也如此。

由 G7335 已有同一 $S_0$。置
$$
       B_c(x)=S_0(x)-\lambda_c,\qquad
           w_i=(t_i-S_0)/B_c(x),\quad
           w_i^*=(t_i^*-S_0)/B_c(x)
$$
只对上述原线根定义。这里 $B_c(x)$ 是常数项为 $-B\lambda_c$ 的局部单位，勿与原线质量 $B_c=1$ 混同。$w_i,w_i^*$ 均在 $\tau^3\mathbb C[[\tau]]$。把它们全部置零会丢失后续阶数的贡献。

## G7336b　有限环中的独立幂和

以 $A_q=\mathbb C[[\tau]]/(\tau^{q+1})$ 为系数环，写
$$
        z_l=\sum_{i=1}^v\big(w_i^l-(w_i^*)^l\big)
                  \pmod{\tau^{q+1}},\qquad l\ge1 .
$$
设 $N_q=\lfloor q/3\rfloor$。则 $l>N_q$ 时 $z_l=0$。以下不要求其余 $z_l$ 相互独立或可以任意给定，只用它们都在同一个有限维复向量空间内。也无需对原线根配对。
