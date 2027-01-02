# 直接选三个极点作反向检验

## G5989a　构造三个插值函数

复核 G5981 的秩矛盾。设 $l\ge3$ 且有三个不同的实际极点 $\alpha_1,\alpha_2,\alpha_3$。取 G5978 的 $b$，对每个 $j$ 选使 $r_{\alpha_j}$ 非零的多项式，调成值一，再乘
$$
           \prod_{\beta\in P,\ \beta\ne\alpha_j}
                       \frac{b-\beta}{\alpha_j-\beta}.
$$
这给 $f_j$，满足在指定极点处取一，在其他所有极点处取零，这里取值指作用相应泛函。故在整个有限代数上用前三个幂矩作用于 $f_j$ 得
$$
       \det\begin{pmatrix}
         1&1&1\\
         \alpha_1&\alpha_2&\alpha_3\\
         \alpha_1^2&\alpha_2^2&\alpha_3^2
       \end{pmatrix}
          =\prod_{i<j}(\alpha_j-\alpha_i)\ne0 .
$$

## G5989b　满射时不需要一般秩公式

若 G5979 的低权空间满射，在其中给 $f_j$ 各取一个代表 $g_j$。G5978 保证替换不改变上述矩阵。G5980 又给第 $i$ 行恰为
$$
             a_i\big(A(g_j)\big)_j+b_i\big(B(g_j)\big)_j .
$$
三行属于同一个至多二维的空间，行列式为零。此处只需要三个极点，其他极点由第一步乘数消去。这也避免把 $r_\alpha$ 在所有坐标上的非零值错误理解为某个预先选定坐标上的非零值。
