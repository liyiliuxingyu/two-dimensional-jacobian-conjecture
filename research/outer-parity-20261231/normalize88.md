# 四个级数的次数归一化

## G5653a　以 $Q$ 作局部坐标

置 $x=Q^{-1}$，$\theta=Q\,d/dQ$。写
$$
     \mathcal L=Q^{-s}L,\qquad
          C_i=Q^{-(3-i)h} b_i\quad (0\le i\le3).
$$
这些都是 $x$ 的幂级数，$\mathcal L(0)\ne0$。依 [G5062](../ramification-traces-20261230/halfpower80.md)，$C_3(0)=R_0\ne0$，
$$
 C_0=O(x^d),\quad C_1(0)=3F_tR_0/2,\qquad C_2=O(x^{3d}).
$$
因为 $\deg e=3s-\mu=3h-d$，$\deg(v_{\rm old}/A)=s-\mu=h-3d$。此处 $v_{\rm old}$ 指原三次式在平移后二次项的系数。

## G5653b　只需一次相对截断

设 $J_*=(m-o)v$，$J_*<h$，并且 $h=t/2\le z$。有
$$
        \frac{A}{wL^2}=O(x^{2z+1}),\qquad
        \frac{A^2}{wL^4}=O(x^{4z+1}) .
$$
所以 G5652 第一式可在 Laurent 域中改写为
$$
                 \Lambda=b_1 L^{-4}(1+O(x^{2z+1})).
$$
代回其余四式，每一处来自右边的误差相对于对应的 $b_1/L^j$ 都至少多 $2z+1$ 阶。以下归一化后只保留到 $x^{J_*}$，将会看到这些相对误差前面的幂次全非负。
