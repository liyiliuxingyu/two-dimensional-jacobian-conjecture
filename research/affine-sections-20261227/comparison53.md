# 比较首个有差异的层

## G2445a　有限的未知量

由 [G2328](../far-orbits-20261227/line52.md)，在一次分量上
$$
                  z=x+\sum_{l=1}^{r+1} z_l w^{-l}.
$$
若有有限极点，最后一项 $z_{r+1}=-f_1$，否则为零。证明中把 $z_{r+1}$ 暂当作自由未知量，仅使用更晚各项为零。因原坐标为多项式，第 $l>0$ 层满足
$$
 \begin{aligned}
  \deg A_l&\le\min(a-1,\lfloor(p-l)/r\rfloor),\\
  \deg B_l&\le\min(b-1,\lfloor(q-l)/r\rfloor).
 \end{aligned}                                                \tag{2445}
$$
负次数表示零。若 $l=rs+1$，$1\le s\le N$，且 $r>\max(i,j)$，上界恰为 $a-s,b-s$。所有层和 $f_s$ 都在 $1\le l<p+q$ 内，因为 $N\le K-1$。

## G2445b　一次分量给出的两条方程

把 $X,Y$ 在上述 $z$ 上的限制分别等于其在 $L=0,\ t=(w-b_0)/c$ 的值。若更早正层、$f_s$ 和位移已相同，记本层差为 $C,D,\xi$，在 $l>r+1$ 时取 $\xi=0$。逐项相减得
$$
 \begin{aligned}
       C(x)+\xi A'(x)&=c^l A(x)C(0),\\
       D(x)+\xi B'(x)&=c^l B(x)D(0).                         \tag{2445a}
 \end{aligned}
$$
右侧的平移修正只涉及更早的层，故已消失。该式对逐层求解时的齐次核同样有效，并不需要先有两个全局解。
