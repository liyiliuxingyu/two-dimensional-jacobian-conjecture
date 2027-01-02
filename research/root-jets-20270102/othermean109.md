# 以第二目标为固定值重算局部资料

## G7329a　原线与正中心

令 $m=vB$，取一般常数 $\lambda$，写出 $G(x,y)=\lambda$ 的全部纵根 $y_i$。令
$$
   \overline y=m^{-1}\sum_i y_i,\qquad
   S_0=-h^3\overline y,\qquad t=h^3 y+S_0,\qquad t_i=h^3 y_i+S_0 .
$$
此处均值单独对 $G$ 定义。由 [G6919](../simple-directions-20270101/verticalends103.md)、[G7303](../local-quotients-20270102/modulusthree108.md)，任一根 $c$ 处恰有原线的 $v$ 条有界根及正中心的 $v\mu$ 条根。置 $\tau=x-c$。它们在 $t$ 中分别满足
$$
     t_i=S_0(x)+O(\tau^3),\qquad
     t_i=\lambda_c+O(\tau^\beta),\qquad
                 \beta=1-v/u=\frac{1+3a_0}{k+a_0\mu}.
$$
其中 $0<\beta<1$。两组极限不同，因为正中心首幂三且系数非零。由 $\sum t_i=0$，有 $S_0(c)=-\mu\lambda_c$，特别 $\lambda_c\ne0$。若某个正中心根的余式在此尺度取零，仍满足上述包含估计。

## G7329b　无穷估计

由 [G7305](../local-quotients-20270102/perorbit108.md) 的范数因子论证，或由 [G246](../rulings-20261219/norm18.md) 的唯一轴与一次投影，在无穷处只有一个共同前缀，尺度为 $-A/B=D-3R$。同 [G7309](../local-quotients-20270102/meanpowers108.md)，得 $t_i=O(x^D)$ 且 $S_0$ 是多项式。按 [G247](../rulings-20261219/rectangle18.md) 取使 $x$ 有极时 $y$ 趋零的纵坐标，便有 $\deg S_0<3R$。平移横向固定点不改变这个估计。没有低重根，故各个对称幂和 $p_j=\sum_i t_i^j$ 都是次数至多 $jD$ 的多项式。
