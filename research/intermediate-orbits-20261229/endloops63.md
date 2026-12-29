# 从两个坐标的外圈恢复底圈

## G3649a　不预设单值置换的阶

在大 $|V|$ 的水平线上令 $U$ 正向绕过全部删点一圈，记置换为 $T_U$。在大 $|U|$ 的竖直线上类似取 $T_V$。接入路分别经大 $|a|$ 和小 $|a|$ 侧。由非固有值曲线的多项式参数，有
$$
           |U|\le C(1+|V|^{p/q}),\qquad
           |V|\le C(1+|U|^{q/p})
$$
在这些曲线上同时成立。于是在大 $|a|$ 边界，$U,V$ 的模都充分大，任一沿模不变的环路可收缩其 $V$ 方向而始终避开删点。具体地固定 $U$ 的环路，$V$ 在以零为心、半径为原模的盘中活动。小 $|a|$ 边界交换两者。

## G3649b　符号与底圈次数

绕零时 $V=a^\beta b^q$ 走 $\beta$ 圈，绕无穷时 $U=a^\alpha b^p$ 走 $-\alpha$ 圈。固定 $a$ 的底圈可以沿盘外路径送到任一端。因此用上述相容接入路有
$$
           Z=T_V^\beta,\quad P=T_U^{-\alpha},\qquad
           T_V^q=T_U^p=B .
$$
由 $q\alpha-p\beta=1$，
$$
         Z^q=B^\beta,\quad P^p=B^{-\alpha},\quad
         Z^{-pq}P^{-pq}=B,\qquad
         T_V=Z^{-p}B^\alpha,\quad T_U=P^{-q}B^{-\beta}.
$$
故 $B$ 属于 $H$ 的中心，$G=\langle H,K\rangle$。这给出 [G3497](../terminal-covers-20261229/redundant61.md) 的另一证明。[G3414](../axis-20261229/slices60.md) 使用了特定分支的轮换表，不能据此把一般 $B$ 设为恒等。
