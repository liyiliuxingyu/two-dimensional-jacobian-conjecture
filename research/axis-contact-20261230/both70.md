# 两次换图的首系数逐一核算

## G4222a　根数如何进入乘子

采用 [G3913](../volume-form-20261230/induction66.md)，本章 $n$ 为当前图体积系数的纤维次数，$m=2a+1$。每张图只要求所有真轴在当前底上非常值。由 [G3914](../volume-form-20261230/generic66.md) 及 [G3915](../volume-form-20261230/common66.md)，两个底的局部幂零性给出
$$
                1/s=1+d+(n+1)\nu/R,\qquad
                 s(b+m\nu/R)=(m-s)/(n+1) .
$$
第二式右端是非负整数。$W$ 图 $n>1$ 或 $S$ 图 $n>a$ 时 $n>m$，故 $s=m$。$S$ 图 $n=a$ 时有 $s=m,a$ 两种。两个乘子都没有使用单一真轴的假设。

## G4222b　标准分支的换图

在 [G3916](../volume-form-20261230/tos66.md) 和 [G3920](../volume-form-20261230/backtow66.md) 取得 $r=1/k$，所有体积根都达到这个指数。固定另一底时放大坐标 $Y$ 有界，故 $\mathcal J$ 首指数为 $n'=n/k$。分式的分子根至多同阶，比分母少 $mL$ 个，因而 $x=O(A^{-mL/k})$。

从 $W$ 图到 $S$ 图用 $A\sim f S^{-2/m}$ 和 $\mathcal J=mA^a J_W$，得
$$
     J_S=-D J_W/S^2\sim C S^{-2-2(n'-a)/m} f^{n'} .
$$
反向用 $A\sim W^{a/m}Q$ 和 $\mathcal J=mA^{m+1}J_S$，得 $J_W\sim C' W^{a(n'-1)/m}Q^{n'}$。各轴底次数分别缩到原来的 $1/k$，故仍为正。
