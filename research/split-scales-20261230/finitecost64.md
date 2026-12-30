# 删去费用三的两族

## G3751a　末次分裂每条负方向的费用

恢复 $\lambda$。G3741b 的 $a=1$ 及 G3742a 的 $h=3$ 都只有一个实际负后继，重数 $\lambda$，负第二数的绝对值为 $3\lambda$。与 G3748 矛盾。其余情形用 G3750，列于下表。每次列出的普通分量和真轴，两个坐标在该分量上的次数都是 $p\lambda,q\lambda$。前面的分裂仍可能有别的分量。

$$
 \begin{array}{c|c|rr|rr}
     L/\lambda &(a,f)&M/\lambda&J/\lambda&
                          \text{普通}&\text{真轴}\\\hline
     2 &(3,f)&2+3f&6+9f&3&0\\
     1 &(3,1)&5&15&3&0\\
     1 &(2,2)&7&14&1&1\\
     0 &(2,7)&21&14&0&1\\
     0 &(3,5)&20&15&2&0
 \end{array}                                                    \tag{3751}
$$
第一行 $j=3f+1$。表内空零方向不计。第四行自身没有普通分量，需另外寻找 $X$ 上的特殊纤维。

## G3751b　所有真像倍数的下界

每一行都有 $J\ge14$。由[G3718](../intermediate-orbits-20261229/nextintegers63.md)的严格下降、[G3714](../intermediate-orbits-20261229/sumdelta63.md)至[G3715](../intermediate-orbits-20261229/rationaltree63.md)的极轴估计，
$$
          14\le J_0=A_0-B\le A-B\le
                      2\sum_{t(T_i)=\infty}k_i\le2K_* .
$$
由[G3667](../intermediate-orbits-20261229/threeinside63.md)的偶性，$K_*\ge8$。若只有一条真像，表中出现有限真轴的两行与必须另有极轴冲突。后面还可在参数倍数之前直接比较顶部和各节点的有理函数。
