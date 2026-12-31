# 用目标自身的坐标补入一张图

## G6406a　带一个固定幂根的平面图

仍取 $F=K$。用 [G6299](../conjugate-traces-20261231/verticalfield96.md)、[G6319](../conjugate-traces-20261231/finestdisk96.md) 的 $N=pB,\ e=B/b$ 与截断 $\mathcal B$。在新变量 $\xi,z$ 上取
$$
           U=\xi^{-N},\qquad
           UV=\mathcal B(\xi^{-e})+c_* z/\xi ,
$$
$c_*\ne0$ 使 G6381 的剩余域坐标改为 $Z_0=z^e$。用 [G6300](../conjugate-traces-20261231/verticalresidue96.md) 的归一，$R$ 非一次时 $Z_0(\infty)=1$，一次时平移归一为 $Z_0=(x-c)^{-\lambda}$。图在 $\xi\ne0$ 映入 $T^o$，且
$$
              dU\wedge dV=-N c_*\,\xi^{-2}d\xi\wedge dz .
$$
沿 $\xi=0$ 的限制赋值为 $w_\infty$，由 [G6300](../conjugate-traces-20261231/verticalresidue96.md) 的单项式判别，剩余域包含为 $\mathbb C(z^e)\subseteq\mathbb C(z)$。

## G6406b　先取原范数的齐次系数

对 [G246](../rulings-20261219/norm18.md) 的首一范数，清去横变量的分母，再齐次化至横坐标的次数 $[L:K]$。在一般目标，得到的射影点就是 $\nu$ 的全部系数，因为横坐标生成 $L/K$，一般纤维的横坐标互异。

在上述图按 $\xi$ 取最低次，乘适当统一幂后的约化式到非零常数为
$$
                     D_*(Z)(z^e-Z_0(Z))
$$
的齐次化，其中 $D_*$ 为 [G246](../rulings-20261219/norm18.md) 的消分母因子。此处 $Z$ 是横变量。对所有有限 $z$，这都不是零多项式，因 $Z_0$ 非常数。故图上整个 $\xi=0$ 的每一点均有一个系数为单位。
