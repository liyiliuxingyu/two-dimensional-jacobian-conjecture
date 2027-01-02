# 由对数导数得到有限个幂和

## G7629a　所有根的标签

[G7628](compressed112.md) 中 $\delta\ne0$，故两式的根均非零、互不重合且单根。令 $x_1,\ldots,x_m$ 为 $\phi$ 的根，$x_{m+1},\ldots,x_N$ 为 $\psi$ 的根，暂给每个根单独的标签。取权 $c_i=-v$ 当 $i\le m$，$c_i=u$ 当 $i>m$。除以 $T\phi\psi$ 得
$$
          \frac1T+\sum_{i=1}^N\frac{c_i}{T-x_i}
                       =\frac{\delta}{T\phi\psi}.
$$
由于 $1+\sum c_i=0$，左边在无穷远没有 $T^{-1}$ 项。

## G7629b　从有理式到齐次方程组

右端首项是 $\delta T^{-N-1}$。逐项展开左端得
$$
          \sum_{i=1}^N c_i x_i^j=0\quad(1\le j\le N-1),
                \qquad \sum_{i=1}^N c_i x_i^N=\delta .
$$
前 $N-1$ 个等式齐次，在标号根的射影空间中有意义。最后一个等式在固定缩放后才给出常数。以下先看前面的方程，另查从解向原序首式的恢复。
