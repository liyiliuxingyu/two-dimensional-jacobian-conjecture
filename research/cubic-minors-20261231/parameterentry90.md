# 多项式参数给出更小的乘数

## G5823a　直接使用最小方程

现在另加 $m>3,\ 3\nmid m$，设有多项式 $X(u),Y(u)$，$X$ 非常数且
$$
               t(u)=Y^3-3P(X)Y-Q(X)
$$
次数为三。由 [G5693](../outer-parity-20261231/cubicgraph88.md)，有 $X=R(t)$，$\deg R=d,\ 3\nmid d$，且 $\mathbb C(t,Y)=\mathbb C(u)$。特别
$$
      \Psi(V,T)=V^3-3P(R(T))V-Q(R(T))-T
$$
是 $Y$ 在 $T=t$ 上的首一最小方程。此处 $X,Y,t$ 均表示参数函数，$x,z,T$ 仍为 G5815 中的环元。

## G5823b　连同幂零元一起取商

设 $h(x,z)$ 满足
$$
             t'(u)\mid h(X(u),Y(u))\,Y'(u)^2 .
$$
对 $T=t$、另一坐标 $Y$ 应用 G5810b。在 $\mathbb C[T,V]/(\Psi,\Psi_V)$ 中有 $h(R,V)\Psi_T^2=0$。此环同构于 $B/(R(T)-x)$。确实同时加入 $x=R(T)$，$\Psi_V=0$ 等价于 $V^2=P(x)$，再由 $\Psi=0$ 得 $T=-Q(x)-2P(x)V$。因此 $V=z$，$\Psi_T=-1-R'U$。

所以 G5816b 可直接取 $Z=h(x,z)$。这一转移不经 [G5696](../outer-parity-20261231/branchlength88.md) 的局部长度，也不必额外乘 $P$，是参数条件比简单零点条件更强的地方。
