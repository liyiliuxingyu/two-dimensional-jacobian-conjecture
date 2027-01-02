# 交换两次取阶固定一个极阶

## G4630a　对应点唯一

记 $o=C_g\cap B_f,\ o'=\iota o=C_f\cap B_g$，将单点集与该点等同。由 G4626，$C_f$ 在 $z=0$ 上恰有 $o'$ 一点使 $A=0$。因此
$$
                p-m_0=\operatorname{ord}_{o'}(z|_{C_f}).
$$
一方面按 G4629 计趋零根，另一方面在 $o'$ 取局部参数，$z$ 的零阶就是邻近一般纤维在此聚集的点数。此处并未假定 $A$ 在 $o'$ 有简单零。

## G4630b　局部长度中的公因子

在 $o$ 附近 $\operatorname{div}(1/f)=a B_f$，同时 $\operatorname{div}(g')=a C_g$，其中 $g'=g\circ\iota$。第二式从 $o'$ 附近的 $\operatorname{div}(g)=a B_g$ 拉回。两函数均正则。由 [G4519](../digit-edges-20261230/localdegree73.md) 的同一长度分别等于
$$
           a\operatorname{ord}_o((1/f)|_{C_g})
                      =a\operatorname{ord}_o(g'|_{B_f}).
$$
约去 $a$ 得 $\operatorname{ord}_{o'}(z|_{C_f})=m_1$，因而
$$
                     p=m_0+m_1,\qquad \deg_A R=Q .
$$
这一步也可与 [G4521](../digit-edges-20261230/pairedhole73.md) 对照。只用两条曲线各自光滑，未假定相交横截。
