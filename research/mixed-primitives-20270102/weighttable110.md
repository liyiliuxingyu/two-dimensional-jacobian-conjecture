# 按每个纵次分别估计横次

## G7463a　最优的出发横次

在第二张图令 $F_j=[q^j]F,\ G_j=[q^j]G$。取 $j\ge1$。第一张图的一个单项式 $X^i s^m$ 只有 $i\ge j$ 才能贡献，给出的横次是 $kj+L(i-j)-m$。对 $F$ 由 $m\ge u(i-1)/n$，
$$
 kj+L(i-j)-m\le kj-u(j-1)/n+(i-j)(L-u/n) .
$$
因 $L<u/n$，实数上界在 $i=j$ 达到最大。即使相应格点不存在，也有这个上界。对 $G$ 的右端再减一。

## G7463b　可直接用于消元的形状

代入 $kn-u=a_0$ 并向下取整，
$$
 \begin{aligned}
       \deg F_j&\le k+\left\lfloor a_0(j-1)/n\right\rfloor,\\
       \deg G_j&\le k-1+\left\lfloor a_0(j-1)/n\right\rfloor .
 \end{aligned}
$$
这里零多项式满足任意次数上界。$j=0$ 应使用 [G7459](qsection110.md) 的精确次数。因 $3a_0<n$，$j=1,2,3,4$ 时两个上界都是 $k,k-1$。$a_0=0$ 时对全部 $j\ge1$ 都是同一组数。
