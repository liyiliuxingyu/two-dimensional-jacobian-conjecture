# 在同一张曲面记录全部嵌入

## G6448a　统一约定

取 [G247](../rulings-20261219/rectangle18.md) 的任意矩形型假想 Keller 反例。记
$$
 L=\mathbb C(x,y),\quad K=\mathbb C(U,V),\quad
 [L:K]=M,\qquad dU\wedge dV=dx\wedge dy .
$$
不假定有真中间域，也不假定辅助多项式 $R$ 非一次。取 $L/K$ 的正规闭包 $\mathcal N$，$G=\operatorname{Gal}(\mathcal N/K)$，$H=\operatorname{Gal}(\mathcal N/L)$，$h=|H|$。嵌入集 $\Omega=G/H$ 有指定原片 $o=H$。记
$$
               x_i=\sigma_i x,\quad y_i=\sigma_i y
                    \quad(i=\sigma_iH).
$$
由 [G6280](../omitted-exponents-20261231/generates95.md)，$L=K(x)$，故 $x_i$ 两两不同。不同的 $x_i$ 仍可能代数依赖。

## G6448b　取公共模型

在 $\mathcal N$ 的光滑射影曲面模型 $X$ 上，同时消去所有 $x_i$ 到射影直线的不定点。只需在一张模型上消去有限多个有理映射。记纤维类为
$$
                    A_i=x_i^*\mathcal O_{\mathbb P^1}(1).
$$
它们数值有效且 $A_i^2=0$。不要求纤维连通。继续点爆破时按拉回取类，交数不变。无需选取群作用在 $X$ 上处处正则的模型，后文只用交数在置换下不变。
