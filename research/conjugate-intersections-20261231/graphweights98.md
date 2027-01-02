# 纵次数二的七行整数必要条件

## G6493a　相邻点和饱和指数一起枚举

由 [G6393](../companion-contacts-20261231/threeweights97.md)、[G6404](../companion-contacts-20261231/twosingular97.md)，或只有一块，或有两块且其中一块为 $A_1$。对每个选择记相邻指示列为 $\epsilon$。用 [G6389](../companion-contacts-20261231/polematrix97.md) 计算
$$
             m=2M_F^{-1}\epsilon,\qquad \epsilon^t m=3 .
$$
要求 $m$ 各项为正整数，故 $\eta_F=1/2$。再以 $u_F=7-l$ 和 $2\beta_F^2 c_F=\det M_F$ 使用 G6483。秩二偶格行列式只能是零或三模四，直接算 $4ab-d^2$ 可知。

## G6493b　只按图的同构类型列出

由[枚举脚本](diagram98.py)与[记录](diagram.log)得到
$$
\begin{array}{c|rrr@{\qquad}c|rrr}
  &u_F&\beta_F&c_F&&u_F&\beta_F&c_F\\ \hline
 A_5&2&1&3&A_1+A_3&3&1&4\\
 D_6&1&1&2&A_1+D_4&2&1&4\\
 E_7&0&1&1&A_1+D_5&1&1&4\\
 &&&&A_1+D_6&0&2&1
\end{array}
$$
脚本对每个可能的相邻点逐一计算，不只检查行列式。另有[矩阵复算](polar98.py)和[输出](polar.log)，以及 [PolarGrowth.lean](PolarGrowth.lean) 对七条局部代数推论的[依赖检查](polargrowthlean.log)。下一步用二重平面几何排除两行。
