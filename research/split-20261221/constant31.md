# 一条不依赖二次关系的极组引理

## G660a　切换到任意中间域

本章暂时撤去 $H$ 及投影次数条件。取 [G492](../remainders-20261220/growth26.md)、[G504](../remainders-20261220/groups26.md) 的归约 Keller 对，$p>q>1$ 互素，$S=p+q$。原源坐标写成 $x_0,y_0$。对任意
$$
     \mathbb C(U,V)\subset F\subset K=\mathbb C(x_0,y_0),
     \quad h=[K:F],\quad n=[F:\mathbb C(U,V)]>1
$$
在相应中间正规化上按 G655a 取 $t$，只要求 (244) 及 $\mathcal D=\partial_y$ 对正则函数的局部幂零性。$t$ 拉回是原源多项式，因为原仿射源映入删去真轴的开集。$y$ 是一般 $t$ 纤维坐标，与 $y_0$ 区分。

置 $\theta=1/y_0$。在任一极组写
$$
  x_0=X(\theta)+\theta^e z,\qquad e=1-S\lambda,\qquad
       U\sim\theta^{-q\lambda}\Phi(z),\quad
       V\sim\theta^{-p\lambda}\Psi(z),\qquad \lambda>0 .
$$
$z$ 是独立变量。$dx_0\wedge dy_0$ 正比于 $\theta^{-1-S\lambda}d\theta\wedge dz$。由 (243a–b)，$t$ 必趋向有限常数 $\gamma$，因为 $\rho(U)/(c-1)=q/S<\deg_y U$。这些计算可在原源开根域内作，不需假设指标为一。

## G660b　首项完全不含终式参数

有某个正有理数 $\sigma$ 和非零常数 $C$，使
$$
                 t-\gamma\sim C\theta^\sigma .                \tag{660}
$$
确实原源上的多项式性先给 $t-\gamma\sim\theta^\sigma T(z)$，$T$ 为非零多项式。若有根 $z_0$，取 $\nu=\operatorname{ord}_{z_0}T>0$。由 $\Phi,\Psi$ 无公根，取 $U$ 或 $V$ 中首式在 $z_0$ 非零的一个，记其极阶为 $d\lambda$，其中 $d=q$ 或 $p$。

反复用 $\mathcal D$，经过 $a$ 步未消去后，预期 $\theta$ 阶为 $-d\lambda+a(\sigma+S\lambda)$，首系数在 $z_0$ 的阶为 $a(\nu-1)$。下一步乘子为
$$
                  d\lambda\nu-a(\sigma+S\lambda\nu).
$$
它从正数直接变负，不会为零，因为 $d<S$。这逐步保证预期首项都存在，与局部幂零矛盾。于是 $T$ 为常数。这一结论允许不同极组有不同的 $\gamma,\sigma$。

## G660c　一个直接的不等式

按 G244d 以及真像在目标上的次数比，写 $\deg_y U=qB_t,\ \deg_y V=pB_t$。这里 $B_t$ 也为正整数，因为真轴的两次数分别是 $q,p$ 乘同一正整数。由 G245a，两个首系数可写为同一 $P(t)$ 的 $q,p$ 次幂乘常数。记 $a_\gamma=\operatorname{ord}_\gamma P$。从 (243b) 得
$$
              (a_\gamma-B_t)\sigma
                      \ \ge\ (S B_t-1)\lambda .              \tag{660a}
$$
特别各组所得 $\gamma$ 都是高重根。这里不用 $F$ 由三个特定函数生成。
