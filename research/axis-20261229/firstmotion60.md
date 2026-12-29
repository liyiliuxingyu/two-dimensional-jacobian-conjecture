# 第一次破坏对称的系数

## G3410a　两目标必须在同一处首次变化

设 G3408 的旋转存在，定义 $\Delta f=f(\zeta u)-f(u)$，保持 $H$ 或 $v$ 不动。写
$$
       F=c_U H^{3p}\sum_i f_i v^i,\qquad
       G=c_V H^{3q}\sum_i g_i v^i,\qquad f_0=N^p,\quad g_0=N^q .
$$
[G3112](../projection-gap-20261228/onecenter57.md) 给出 $G$ 的 $H^1$ 项为非零常数乘 $Hu^{R-1}$。因 $k\mid2R-1$ 且 $k>1$，有 $k\nmid R-1$。故取两列中首次有变化的下标 $j$，必有 $1\le j\le3q-1$。

由 [G3141](../projection-gap-20261228/firstaxisphase57.md)，在反解 $F=c_U z^{3p}$ 后，$G$ 的全部正次系数为常数。因而按 $v=1/H$ 展开
$$
        G=c_V (F/c_U)^{q/p}
              +\sum_{0<i<3q} c_i(F/c_U)^{i/(3p)}+O(1).
$$
所有首根在 $u=0$ 取值一的分支，旋转后仍一致。取 $H^{3q-j}$ 的变化，右侧只有首项出现变化，因为后面的项只用到小于 $j$ 的下标。于是
$$
         \frac{\Delta f_j}{pN^p}
           =\frac{\Delta g_j}{qN^q}
           =\frac{\Delta B_j}{N}\ne0 .                       \tag{3410}
$$
由 G3408，$j\ge3$。

## G3410b　按负标记盘计算最低重数

写 $j=3a_0+s,\ 0\le s\le2$。断言 $N^{q-a_0}\mid\Delta g_j$。确实，在 $v=0$ 的任一标记盘中，$v^{3q}\Delta G$ 被 $v^{3q}$ 整除。代入 G3408b 的自由参数 $y$。若 $\Delta g_j$ 在 $\lambda$ 处的零阶为 $d_0$，则 $[y^{d_0}]$ 在 $v^{j+3d_0}$ 次恰有来自该项的非零贡献。更高下标不可能贡献，故 $j+3d_0\ge3q$。逐根取整即得断言。
