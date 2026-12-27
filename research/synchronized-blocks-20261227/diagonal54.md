# 所有块的同步位移至少有多大

## G2581a　公共循环群

把 G2580 的生成元逐块用于 G2572 的联合像。令
$$
       L=\operatorname{lcm}_j\delta_j,\qquad
       D_\Delta=\{(b\bmod\delta_j)_j:b\in\mathbb Z/L\}\subseteq D .
$$
这个群是 $L$ 阶循环群。每条经线的圈和都是 $(t^{-1}\bmod \delta_j)_j$，恰生成 $D_\Delta$，所以
$$
                          D_\Delta\subseteq W\subseteq D .
$$
若自然标号的补齐亏格为零，G2573 已给出 $W=D_\Delta$。若各个 $\delta_j$ 两两互素，即使亏格正也有 $D_\Delta=D$。

## G2581b　所需的额外结论

要证明一般实际同核块也有 $W=D_\Delta$，由广义中国剩余定理，只需每对块都满足
$$
           w_j\equiv w_k\pmod{\gcd(\delta_j,\delta_k)}
                              \qquad(w\in W).                 \tag{2581}
$$
为说明该判据，将模数按素数幂分开。对每个素数取指数最大的一个模数，按该坐标给出剩余类。两两相容保证各较小素数幂的条件自动成立，最后对互素的素数幂作合并。

下文将 (2581) 化为覆盖之间的同构，并用真分裂点的几何数据逐层提升。不能由 G2580 一步断言该式，因为 G2579 中两套例子的各个圈和也满足同样的约束。
