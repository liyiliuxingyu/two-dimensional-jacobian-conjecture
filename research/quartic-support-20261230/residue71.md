# 沿单支撑曲线取余数微分

## G4305a　曲线有两个不同的补集

现在只设 $E$ 中有一个指标，记补线为 $B$，$C=\iota B\simeq\mathbb A^1$，在 $\mathcal U$ 中对应 $f(x,u)=0$。由 G4292，
$$
   C\setminus\mathcal U=C\cap B,\qquad
      \bar C\simeq\mathbb P^1,\qquad \bar C\setminus C=\{P_*\}.
$$
前一集合中的点称为有限缺点，后一集合是补线自身的无穷点。两者在 $x$ 投影上都可能映向无穷。

在 $\mathcal U$ 中 $f$ 为不可约方程，$\operatorname{ord}_B f=-1$ 由 $f^\iota=D/f$ 得出。在有限缺点附近，$f$ 的除子恰为 $C-B$，因为没有其他补线经过该点。

## G4305b　取开平面中的除数

在 $C\cap\mathcal U$ 上取一形式
$$
                \theta=\left.\frac{dx}{f_u}\right|_C
                           =-\left.\frac{du}{f_x}\right|_C .
$$
约定 $\eta=\theta\wedge df$ 沿曲线计算，若只给出 $\theta$ 模 $df$，则限制到曲线上没有歧义。这是 $\eta/f$ 的余数微分取一种符号。因平面内曲线光滑，$\theta$ 在此处处正则且无零。视作 $\bar C$ 上有理微分后，只剩有限缺点和 $P_*$ 处的阶需要确定。

这里不能以 $Z$ 正规就断言每个有限缺点光滑。下面利用 $\omega=dV\wedge dU$，把计算移到曲线自己的参数中。
