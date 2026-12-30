# 若两个底函数已经生成函数域

## G3996a　两个倒数坐标

暂设 $N_T=1$。于是 $1=r=\ell=J$，$a=0$，$m=s$。在一般 $t$ 上，$T-\beta$ 是一次分式且 $y=\infty$ 是其单零。因此
$$
     T-\beta=\frac{C(t)}{y-b(t)},\qquad
                  C(t)=c_9(t-\beta)^{-s-2}.
$$
令 $x=1/(t-\beta),\ z=1/(T-\beta)$，则 $y=b(t)+c_9 x^{s+2} z$，可得
$$
       \omega=-c_9 x^s dx\wedge dz,\qquad
                   H=-(z/x)^s .                              \tag{3996}
$$
$x,z$ 给出整个函数域的有理坐标，对合交换二者。

## G3996b　一个实在的开平面

任取 $F\in\mathcal O(Z)$，在一般 $t$ 直线上为 $y$ 的多项式，故属于 $\mathbb C(x)[z]$。对 $F^\iota$ 做同样计算再交换两个坐标，得 $F\in\mathbb C(z)[x]$。两个环在 $\mathbb C(x,z)$ 中的交为 $\mathbb C[x,z]$，因为互素分母必须同时只依赖 $x$ 和只依赖 $z$。

从而有态射 $j:\mathbb A^2_{x,z}\to Z$。两函数 $x,z$ 都是 $Z$ 到 $\mathbb P^1$ 的态射，与 $j$ 的复合在稠密开集上是原坐标，故处处相同。对 $x,z$ 同时有限的开集作反向复合也同理。因此 $j$ 是到这个开集的同构，不能把开集之外的曲线遗漏。
