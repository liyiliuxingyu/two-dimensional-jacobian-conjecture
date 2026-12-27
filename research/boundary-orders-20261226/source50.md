# 先从完整模型计算次数

## G2118a　两种边界

记 $I$ 为有 $x$ 极点的轴的下标集，$J_b$ 为沿轴 $x=b$ 的下标集。后者仅可能在 $P(b)=0$ 时非空。记
$$
 \begin{aligned}
     r_i&=-\operatorname{ord}_{D_i}x &&(i\in I),\\
     r_i&=\operatorname{ord}_{D_i}(x-b),\quad
      s_i=-\operatorname{ord}_{D_i}y &&(i\in J_b).
 \end{aligned}
$$
各数均为正整数，$i\in I$ 时 $\operatorname{ord}_{D_i}y>r_i$。记 $\Gamma_i=\pi(D_i)$，$D_i$ 到其正规化的次数为 $f_i$，正规化参数的两个目标次数为 $d_i=p k_i,\ q k_i$。用 G247c、G248d 及 [G244d](../rulings-20261219/axis18.md) 得
$$
                             \sum_{i\in I}r_i f_i d_i=N .    \tag{2118}
$$

## G2118b　只取普通分量

$G$ 在 $X$ 中无重因子，因为 $\pi$ 在原平面局部可逆。把它的不可约因子记为 $g_C$，在 $S$ 中将相应曲线的闭包记为 $C$，令 $n_C=\deg_y g_C$。有限映射下每个 $C$ 都支配 $\Gamma$。在 $C$ 的光滑完备模型上，$x$ 为常数时置次数为零，否则其次数为 $n_C$，由平面方程在 $\mathbb C(x)$ 上的次数可知。记 $I_{iC}$ 为 $C,D_i$ 在 $S$ 内的有理交数，取商点的光滑图时用图上的交数除以群阶。

$t$ 有限处 $x$ 的极点只在 $i\in I$ 上，轴点附近 $1/x$ 的零除子为 $r_iD_i$，故
$$
       n_C=\sum_{i\in I}r_i I_{iC}+\xi_C,\qquad
       \xi_C=\sum_{Q\in C^{\rm nor},\ t(Q)=\infty}
                                     \max(0,-\operatorname{ord}_Q x).
                                                               \tag{2118a}
$$
求和在完备模型上，恒为零的函数没有极点。因为 $S\to\mathbb A^2$ 有限，有限参数的全部点都已包含在 $S$。这里 $C$ 只指一般点在 $X$ 中的分量。
