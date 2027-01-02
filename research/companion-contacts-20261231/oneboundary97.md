# 唯一极曲线与典范除子

## G6380a　纵向无穷在系数曲面上不收缩

沿 $v=v_{y=\infty}$，全部 $a_i$ 整，且 [G6303](../conjugate-traces-20261231/firstnonconstant96.md) 的首个变化系数在剩余域中非常数。故 $v|_F$ 在 $T$ 的中心为一条素曲线，记作 $D_\infty$。因 $T$ 正规，$w_\infty=\operatorname{ord}_{D_\infty}$ 正是此限制，[G6299](../conjugate-traces-20261231/verticalfield96.md) 已给分歧指数一。于是
$$
        w_\infty(U)=-pB,\qquad w_\infty(V)=-qB,\qquad
           \operatorname{ord}_{D_\infty}(dU\wedge dV)=-2 .
$$
最后一式由 $dx\wedge dy$ 在 $y=\infty$ 的阶及 [G6292](../conjugate-traces-20261231/jacorder96.md) 的二形式拉回公式。

## G6380b　所有其他素曲线

任一不同素曲线由 G6379 选到非竖直的仿射提升。$U,V$ 均无极。若所选延拓的分歧指数为 $e'$，则
$$
         0=e'\operatorname{ord}_B(dU\wedge dV)+e'-1 .
$$
故 $e'=1$ 且底阶为零。合并得到在正规射影曲面上的 Weil 除子等式
$$
       \boxed{\quad
       (U)_\infty=pB D_\infty,\qquad
       (V)_\infty=qB D_\infty,\qquad
        \operatorname{div}(dU\wedge dV)=-2D_\infty .
       \quad}
$$
前两式中 $B$ 为矩形的短边整数。这里每条曲线只须选到一个合适的延拓。没有说所有延拓都来自仿射源，也未将 $D_\infty$ 先当作 Cartier 除子。
