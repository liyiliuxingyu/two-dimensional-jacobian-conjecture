# 每个底域的最大正规上层都在原域内

## G6473a　取根无须扩大原域

固定 $I$。记 $b_I=|\pi_1(W_I^\circ)|$。若 $b_I>1$，按 G6471 取仿射底 $t$，其零纤维各重数都被 $b_I$ 整除。拉回原平面得非常数多项式 $T=t(x,y)$。任一零曲线的重数仍被 $b_I$ 整除，因原平面到 $W_I^\circ$ 局部同构。由 $\mathbb C[x,y]$ 唯一分解及常数可开根，
$$
                         T=P^{b_I},\qquad P\in\mathbb C[x,y].
$$
于是 $J_I=I(P)$ 已在 $L$ 内，次数为 $b_I$。若 $b_I=1$ 则置 $J_I=I$。

## G6473b　最大性与唯一性

对任意 $I\subseteq J\subseteq L$ 且 $J/I$ 正规，合成 $J J_I/I$ 仍正规。由 G6472，其次数整除 $b_I$，故只能 $J\subseteq J_I$。因此
$$
       \{J\subseteq L:J/I\text{ 正规}\}
             =\{J:I\subseteq J\subseteq J_I\}.
$$
所有这些域由次数唯一决定，每个 $n\mid b_I$ 恰有一个次数 $n$ 的域。特别 $b_I\mid [L:I]$，且
$$
         H_I/\langle \sigma H\sigma^{-1}:\sigma\in H_I\rangle
                         \simeq\mathbb Z/b_I\mathbb Z .
$$
因为分母正是 $H_I$ 中包含原片稳定子 $H$ 的最小正规子群。
