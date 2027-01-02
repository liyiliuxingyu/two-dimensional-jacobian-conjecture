# 用同一个纵根均值定义幂和

## G7309a　全局变换

取一般常数 $\lambda$，记 $F(x,y)-\lambda$ 的全部纵根为 $y_1,\ldots,y_{uB}$，设
$$
      \overline y=\frac1{uB}\sum_i y_i,\qquad
                  t=h^3(y-\overline y),\qquad
                  t_i=h^3(y_i-\overline y).
$$
均值为 $x$ 的有理函数，与 $\lambda$ 无关。低重根处由 [G248](../rulings-20261219/orders18.md)，每个纵根的极指数小于一，所以均值在此正则。高重根处所有纵根的极指数至多三，故 $h^3\overline y$ 在有限处为多项式函数。

在无穷处，全部 $y_i$ 与共同前缀之差都是 $O(x^{-\ell_\infty})$。均值满足同一条件，于是 $t_i=O(x^D)$。因此任何次数至多 $D$ 的多项式 $t_*$ 代入 $y=\overline y+h^{-3}t_*$ 都留在该无穷盘内。$D<0$ 时仅零多项式满足此次数限制。

## G7309b　有限处的首项数值

在 $c\in I$，原线占 $u$ 根，正中心占 $u\mu$ 根。G7303 知中心分母一、最高幂次三。故各 $t_i$ 在 $c$ 处有极限，分成两个不同值。由 $\sum t_i=0$，正中心的值记作 $\lambda_c\ne0$，原线的值必为 $-\mu\lambda_c$。这两个数依赖中心和 $h$，不用指定 $y_i$ 的排列。$\lambda_c$ 是正中心在新坐标中的值，与一般目标常数 $\lambda$ 不同。
