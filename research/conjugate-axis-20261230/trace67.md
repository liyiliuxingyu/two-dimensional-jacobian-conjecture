# 高次坐标的迹给出一个正则函数

## G3990a　迹与对数形式

回到 [G3930](../volume-form-20261230/product66.md) 的原商面，改记为
$$
           \mathcal Y=\{W W'=P(V)\},\qquad W=h-c_* .
$$
$W'$ 在这里表示另一正则坐标。$\Omega=dV\wedge dW/W$ 的拉回为 $K\omega$。令
$$
         S=U+U^\iota,\qquad \Theta=W\left.\partial_W S\right|_V .
$$
$S$ 是 $Z$ 的不变正则函数，属于 $\mathbb C[\mathcal Y]$。固定 $V$ 的 Euler 导子将 $W,V,W'$ 分别送到 $W,0,-W'$，故 $\Theta$ 也在此环。直接取外积得
$$
          \omega+\iota^*\omega=dV\wedge dS=\Theta\Omega,
                  \qquad 1+H=K\Theta .                      \tag{3990}
$$

## G3990b　为什么次数严格为正

由 [G3952](../volume-form-20261230/signed66.md)，$H$ 不是常数，所以 $\Theta\ne0$。将 $S$ 写在 $\mathbb C[V,W,W^{-1}]$ 中，Euler 导数的 $W^0$ 项必为零，故 $\Theta$ 不可能是非零常数。任意在 $Z$ 正则且只依赖 $t$ 的函数都是常数，因为 $t:Z\to\mathbb P^1$ 满。于是
$$
       j_\Theta=\deg_y\Theta=s-I+1>0,\qquad s\ge I\ge2 .
$$
这里 $I=1+\deg_y K$，末项用 [G3944](../volume-form-20261230/variation66.md)。必须使用原低次目标的迹公式，降次后的新坐标未必仍与 $U$ 给出同一外积。
