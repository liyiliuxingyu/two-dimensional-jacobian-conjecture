# 与最小根数的排除逐一对照

## G7378a　余下一个等号

[G7365](cubicconclusion109.md) 给 $D\ge2$，而 [G7377](totalderivative109.md) 给 $(k-2)D\le2$。两者合并只余
$$
           k=3,\qquad D=2,\qquad R=6,\qquad
                       B=9,\qquad A_c=24 .
$$
这里 $A=144$，$A/B=16$。次数参数仍允许 $u=3+8a_0^{\rm par},\ v=2+5a_0^{\rm par}$。两种方法在这一步对三次和四次首根各有依赖，分别是 [G7364](overflowcheck109.md) 的整系数矛盾与 [G7345](smallestquartic109.md) 的对称矛盾。对五次和更高的最小配置，[G7377](totalderivative109.md) 已足够。

## G7378b　等号给出的整除形式

由于 $R=2D+2=6$，[G7374](interpolating109.md) 的误差满足
$$
                   T^2-\eta^2 C=\xi h,\qquad\xi\in\mathbb C.
$$
若 $\xi=0$，仍得 [G7375](squarepole109.md) 的截面和 [G7376](wronskian109.md) 的矛盾。因此 $\xi\ne0$。$\eta$ 若有根 $a$，则 $a$ 不是 $h$ 的根，且 $T(a)\ne0$，所以 $T/\eta$ 在这里是真极点。若 $\eta$ 为常数，则 $T$ 必真正达到三次。两种情形都不能沿用上一节的次数降一。
