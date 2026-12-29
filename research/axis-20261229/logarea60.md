# 一个不看三项式次数的外积公式

## G3464a　任意一元函数都被消去

给定非零有理函数 $S,X,Y$，它们是 $P,Q,w$ 的 Laurent 单项式乘常数，指数矩阵按行排列为 $D$，$\Delta=\det D\ne0$。第三列为 $\sigma,h,j$，且 $h\ne j$。设
$$
      f(S)+X+Y=0,\qquad J=\sigma S f'(S)+hX+jY\ne0 .
$$
暂准许 $f$ 是一元有理函数，只要求在此有定义。记 $\omega_R=dR/R$。则
$$
 \begin{aligned}
   \omega_S\wedge\omega_Y
       &=-\Delta(X/J)\,\omega_P\wedge\omega_Q,\\
   \omega_S\wedge\omega_J
       &=-(j-h)\Delta(XY/J^2)\,\omega_P\wedge\omega_Q .
 \end{aligned}                                                \tag{3464}
$$
证明第一式时，在三维系数空间将方程微分行、$S$ 行、$Y$ 行按序排列。第一行为 $S f'$ 倍的 $S$ 行加 $X$ 倍的 $X$ 行与 $Y$ 倍的 $Y$ 行，故行列式为 $-X\Delta$。用第一行第三列的 $J$ 消去后两行第三列。余下的二阶行列式就是 $\omega_S\wedge\omega_Y$ 相对 $\omega_P\wedge\omega_Q$ 的系数，乘 $J$ 复原原行列式。此处是在解线性关系，没有在二维源上除以恒零的三形式。

再写 $J=\sigma S f'-h f+(j-h)Y$。对 $J$ 求微分与 $\omega_S$ 外乘后，一元部分自动消失，即得第二式。它保留了 $J$ 的两次分母。

## G3464b　对数微分在源上的总次数

非零有理函数的对数微分，每个系数次数至多负一。因此左侧第二个外积相对 $dx\wedge dy$ 的系数次数至多负二。右侧使用 $[P,Q]$ 为非零常数，得
$$
           \boxed{\deg X+\deg Y-2\deg J\le p+q-2.}           \tag{3464a}
$$
左右的外积都非零。该式既不要求根次数两端唯一，也不要求 $J$ 只在坐标轴上消失。
