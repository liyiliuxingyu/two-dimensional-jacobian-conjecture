# 不要求存在旋转的中间域

## G6908a　从任意平面 Keller 对开始

设 $F,G\in\mathbb C[x,y]$，$dF\wedge dG=c\,dx\wedge dy,\ c\in\mathbb C^\times$，且
$$
                 N=\deg_y F>0,\qquad M=\deg_y G>0 .
$$
暂不作矩形化。令 $K=\mathbb C(x),\ L=K(y)$，任取
$$
                  K(F)\subseteq E\subsetneq L,\qquad
                               r=[L:E]>1 .
$$
由 G6903，$E=K(T)$，其中 $T\in K[y]$ 首一且次数 $r$，有 $F=A(x,T)$，$A\in K[Z]$。不要求 $T$ 在原平面无极，也不要求这个一元扩张正规。

## G6908b　要排除的次数

本节证明如下命题。若 $N\nmid M$，则任一上述中间域均满足
$$
                                r\nmid M .
$$
虽然 $r\mid N$ 自动成立，不能只从 $N\nmid M$ 的初等算术推出结论。关键约束是伴随坐标在所有 $T$ 共轭上的平均。它可用 [G6692](../quadratic-bases-20261231/centertrace101.md) 的插值计算，但现在固定的目标为 $F$，并不假定 $T$ 自己有多项式伴随。
