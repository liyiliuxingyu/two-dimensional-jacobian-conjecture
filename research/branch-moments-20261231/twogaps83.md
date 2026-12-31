# 同时使用正次和负次幂和

## G5280a　不预设有理不可约性

在 G5252 的窄区间另假设 $j\le2z$。本组将排除任何不含外侧支的分量，无需 $L$ 在有理数域不可约，也没有 $j$ 的绝对上界。此区间的整数满足
$$
 \begin{gathered}
    z\ge3,\quad z+3\le j\le2z,\quad 2z<s\le3z,\quad
                  2z<n<3z,\quad n\ne s,\\
       3n>2s,\qquad 2n<3s,\qquad s+n=5z+2 .
 \end{gathered}
$$
第一行用 $n=4z+2-j$，$s=j+z$。第二行的前两项也可由 $2z<s\le3z$ 和 $2z<n<3z$ 得到。

## G5280b　两端的空缺

若存在这样的分量，G5269 给出非空真多重子集 $J_*$，其中中心只能整取。令
$$
 \begin{aligned}
   D(x)&=n x^{4s} H(1/x)
     =1+c_1x^s+c_2x^{2s}+c_3x^{3s}+c_4x^{4s}+p x^n,\\
   M(x)&=\prod_{\alpha\in J_*}(1-\alpha x),\qquad K(x)=D(x)/M(x).
 \end{aligned}
$$
所有 $c_i$ 和 $p$ 非零。由正次幂和及 $2s>3z$，模 $x^{3z+1}$ 有
$$
        M=1+u x^s,\qquad K=1+(c_1-u)x^s+p x^n .
$$
由 G5279 第一行，$p_{-1},\ldots,p_{1-j}$ 均为零，故 $M$ 从最高次向下的前 $j-1$ 个系数均零。因 $D$ 在此端的首次下降为 $s>j-1$，$K$ 也有相同空缺。
