# 两个光滑仿射开集须分别处理

## G6468a　保留原平面像的开集

对任一 $K\subseteq I\subseteq L$，令 $W_I$ 为目标仿射平面在 $I$ 中的有限正规化，$S=W_L$。从 $W_I$ 删去所有在 $S$ 上没有仿射原像曲线的素曲线，所得开集记为 $W_I^\circ$。由 [G333](../contact-20261220/intermediate20.md)、[G334](../contact-20261220/divisors20.md)、[G343](../contact-20261220/base20.md)，这是光滑连通仿射曲面，有支配态射
$$
              \mathbb A^2_{x,y}\longrightarrow W_I^\circ .
$$
它到目标局部同构，二形式 $dU\wedge dV=d(U\,dV)$ 处处无零。两个端点 $I=L,K$ 时，开集就是源或目标平面。

## G6468b　只保留非竖直提升

若另有 $I\cap\mathbb C(x)=\mathbb C$，则由 [G6383](../companion-contacts-20261231/openinclusion97.md)、[G6391](../companion-contacts-20261231/affineopen97.md) 得另一个光滑仿射开集 $T_I^o\subseteq W_I^\circ$。按 [G6398](../companion-contacts-20261231/ordinaryimage97.md) 有支配态射
$$
       B^\circ\times\mathbb A^1_y\longrightarrow T_I^o,\qquad
       B^\circ=\{x\in\mathbb A^1:P_0(x)\ne0\} .
$$
二形式仍正合且无零。任一从 $T_I^o$ 到曲线的支配态射，复合后在一般 $x=c$ 上非常值。否则曲线的非恒定有理函数给 $I$ 中的 $x$ 一元不变量。本章没有假定该开集也受整个仿射平面支配。
