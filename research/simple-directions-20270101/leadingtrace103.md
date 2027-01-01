# 平均迹的最高纵次不能相消

## G6910a　平均迹是第一目标的多项式

记 $H=r^{-1}\operatorname{Tr}_{L/E}G$。各共轭根 $y_i$ 均对 $K[y]$ 整，故 $H\in K[y]$。由 G6909 又有 $H\in\mathbb C(F)$。若既约表达式有非恒定分母，取一个有限根，再在 $\overline K$ 上解出对应的 $F$ 值，分子不同时消失，与 $H$ 是多项式矛盾。故 $H\in\mathbb C[F]$。

## G6910b　先在一般底上看无穷根

在 $y=\infty$ 对 $T(x,Y)=T(x,y)$ 代 $Y=yZ$，除以 $y^r$，得到剩余式 $Z^r-1$。故每个 $r$ 次单位根 $\eta$ 恰有一个提升 $y_\eta=\eta y+O(1)$。若 $r\mid M$，对全部提升，
$$
                  G(x,y_\eta)=g_M(x)y^M+O(y^{M-1}) .
$$
所以 $H$ 的纵次数为 $M$。由 G6910a，$N\mid M$，矛盾。因此
$$
      \boxed{\quad N\nmid M\ \Longrightarrow\
        [L:E]\nmid M\quad\text{对每个 }K(F)\subseteq E\subsetneq L .\quad}
$$
证明不把 $T$ 的不同共轭当作全体自同构。对任意可分非正规中间域均成立。
