# 对最高次初式的二阶导数限制

## G3371a　不必假定三角形面

在 G3367 的满维、首尾唯一、$J\ne0$、全体 $R_i$ 为多项式条件下，令
$$
 \begin{gathered}
       M=\max_i\deg Z_i,\quad L=M-\deg J,\quad
       A=\sum_i a_i Z_i,\quad B=\sum_i b_i Z_i,\quad
       J_2=\sum_i k_i^2 Z_i .
 \end{gathered}
$$
由 G3370，$2L\ge p+q$，尤其 $L>0$。设 $\overline F$ 为对权 $(p,q,\deg w)$ 取最大值的面多项式。把 $P,Q,w$ 的首项代入，它满足 $\overline F=W\overline F_W=0$。这是原式和 $\deg J<M$ 的直接结果。

若首项代入点光滑，则 $\deg A=M$ 或 $\deg B=M$。若同时对 $W$ 恰是二重根，则 $\deg J_2=M$，因为 $(W\partial_W)^2\overline F=W^2\overline F_{WW}+W\overline F_W$。取 $\deg A=M$ 的情形，另一种交换导子即可。由 G3364 的对数微分公式，
$$
     \frac{P\partial_P J}{J}
         =\sum_i a_i k_i R_i-(J_2/J)(A/J) .
$$
第一项次数至多 $L$，第二项恰有 $2L$，故 $2L\le p+q-2$。这与 G3370 矛盾。

## G3371b　剩余障碍

因此该首项解必为面多项式的奇点，或同时满足
$$
             \overline F=W\overline F_W=W^2\overline F_{WW}=0 .
                                                               \tag{3371}
$$
后一选项包括把前两坐标固定后，关于 $W$ 的面多项式恒为零的情形。若要断言是有限重数至少三的根，还必须排除这个恒零特例。这里仅声称三个导数条件，未对任意模型假定初式一般。
