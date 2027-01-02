# 先固定三个次数参数

## G7488a　从前卷中保留的假设

本卷先取 [G7448](../mixed-primitives-20270102/singlechart110.md) 的一高一低情形，且 $k=3,a_0=0$，于是 $u=3,v=2,\mu=8$。用 [G7487](../mixed-primitives-20270102/conjectureexit110.md) 令 $c=1$。原拟议多项式在第二张图属于 $\mathbb C[z,q]$，在第三张图属于 $\mathbb C[P,t]$，这里把前卷的 $t_0$ 简记为 $t$。图间变换是
$$
         t=1/q,\qquad P=(1-z)q^3-dq^2+B_* q .
$$
现阶段只要求 $d,B_*$ 为常数。下文消元即使放宽二者的原有关系也能进行。原行列式记为 $C\ne0$。

## G7488b　不依赖其他局部计数的输入

由 [G7454](../mixed-primitives-20270102/uniqueinvert110.md)、[G7456](../mixed-primitives-20270102/qshape110.md)，第二张图的行列式是
$$
              F_z G_q-F_q G_z=-C(q z^4+b_2 z^3-z).
$$
[G7457](../mixed-primitives-20270102/qdegree110.md) 的横次为 $3,2$。[G7472](../mixed-primitives-20270102/targetpoly110.md) 至 [G7475](../mixed-primitives-20270102/thirdedge110.md) 另给第三张图的双次数 $(3,8)$ 和 $(2,5)$。本卷将从最高横次推到下一、再下一横次，不先假定其余未知项可以任意延拓。

这个起点未涵盖 $a_0>0$ 的同一短边族，后者关于 $P$ 的次数会增大。更未假定所有二维 Keller 反例都满足这些特定次数。
