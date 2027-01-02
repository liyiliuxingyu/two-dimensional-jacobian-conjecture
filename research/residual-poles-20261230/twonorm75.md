# 双分母的范数公式

## G4634a　比较两组根的乘积

记 $R-vE$ 的根为 $Y$，$T$ 的根为 $\xi$，下面的 $\sim$ 表示只差与 $z,v$ 都无关的非零常数。由首项和在 $0,1$ 的值
$$
 \begin{split}
      \prod_Y Y&\sim h_0/v,\qquad \prod_Y(Y-1)\sim h_1/v,\\
      \prod_Y E(Y)&\sim h_0^p h_1^Q/v^d,\qquad
      \prod_\xi E(\xi)\sim h_0^p h_1^Q .
 \end{split}
$$
将 $\prod_{Y,\xi}(Y-\xi)$ 交换次序，利用两个多项式的首项 $-v,-ph$，有
$$
       \prod_Y T(Y)\sim v^{-(Q+1)}
              \prod_\xi E(\xi)\prod_\xi(v-L(\xi,z)).
$$

## G4634b　准确的指数区间

置 $w=r+s-2$。由 G4633 得
$$
 \begin{split}
  N(z,v)&=\prod_Y J_1(Y,z)\\
        &\sim h_0^{r-1}h_1^{s-1}v^{d-Q-1-w}
                \prod_\xi(v-L(\xi,z)).
 \end{split}
$$
即使 $d-Q-1-w<0$，该式也是 $\mathbb C(z)$ 上的 Laurent 多项式。将各 $v$ 次数记作 $d-J$，则 $w\le J\le w+Q+1$，并且 $J=w$ 的系数正比于 $h_0^{r-1}h_1^{s-1}$。这里 $J$ 是整数指标，与外积系数 $J_1$ 分开使用。
