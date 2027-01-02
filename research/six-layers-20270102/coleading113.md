# 将雅可比方程写成系数和

## G7670a　微分二形式确定唯一非零层

由 [G7667](nextlow113.md)，
$$
  dX\wedge ds=4w^6\,dw\wedge dp,\qquad
  dF\wedge dG=4\lambda w^{17}p\,dw\wedge dp .
$$
$F_j$ 的一项 $w^{11-j}p^h$ 与 $G_{i-j}$ 的一项 $w^{7-i+j}p^m$ 相乘，在雅可比中产生的幂为 $w^{17-i}p^{h+m-1}$。若 $1\le i\le6$，这些层的右端都是零。

## G7670b　逐项写出系数

记 $F_{j,h}=[p^h]F_j$，同样记 $G_{j,m}$。定义
$$
 J_{i,r}=\sum_{j=0}^i\ \sum_{h+m=1+r}
     \big((11-j)m-(7-i+j)h\big)F_{j,h}G_{i-j,m}.
$$
则全部 $J_{i,r}$ 应当为零。括号是对 $w,p$ 求两次一阶偏导后的系数差。同一笔计算从 $X,s$ 出发时，利用 [G7668](linearstart113.md) 的两个整数等式，正好得到此括号的四分之一。
