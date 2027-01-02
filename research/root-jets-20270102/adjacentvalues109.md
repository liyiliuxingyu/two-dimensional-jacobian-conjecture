# 在任意根数下选取相邻的两个指标

## G7368a　重新规定符号

回到 [G7328](hypothesis109.md) 的第一节，不假定对称。$R=kD,\ B=3k,\ \mu=B-1$，纵次 $m=vB$，$H=h'$。每个根 $c$ 有 $\lambda_c\ne0$，原线根有 $v$ 个，其极限是 $-\mu\lambda_c$。正中心根有 $v\mu$ 个，其极限是 $\lambda_c$。由 [G7330](inversechange109.md)，反演第 $j$ 项 $a_j$ 的次数至多 $jD$。$j=0$ 仍以一代表最高项，次数参数另记 $a_0^{\rm par}$。

以 [G7349](inversevalues109.md) 的形式留数计算，只需将九换成 $B$。对 $j\ge2$，
$$
   a_j(c)=\alpha_j\lambda_c^j,\qquad
   \alpha_j=-\frac{B^j}{j-1}\binom{(j-1)/B}{j}.
$$
本段的 $\alpha_j$ 依赖 $B$，与次数参数及 $c$ 均无关。

## G7368b　哪些项必有非零值

对 $j=2,k,k+1$，分数 $(j-1)/B$ 在零和一之间，故 $\alpha_j\ne0$。定义
$$
                          C=a_2/\alpha_2 .
$$
这是次数至多 $2D$ 的多项式，满足 $C(c)=\lambda_c^2$。相邻两项的根值可以相除，但直接相除只得到分子次数至多 $R+D$、分母次数至多 $R$ 的有理函数。以下先把 $a_k,a_{k+1}$ 分别换成带权原像，再相除。
