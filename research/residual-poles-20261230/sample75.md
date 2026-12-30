# 先重算十一进的反检样本

## G4608a　三重整除看不出的差异

续 [G4607](../punctured-graphs-20261230/return74.md)。从 [G4605](../punctured-graphs-20261230/excess74.md) 的 $\pi=11,\ n=71,\ M=35,\ \epsilon=1,\ u=1,\ v=-1,\ \tau=11$ 开始。按 [G4584](../punctured-graphs-20261230/deepedge74.md) 令 $F,G$ 为将两个有限和的变量换成 $\tau Z$ 后所得首一多项式。记 $\theta=Z\,d/dZ,\ T_0=1+\tau Z$，
$$
   W=2T_0((\theta F)G-F(\theta G))+(u-v)ZFG,\quad
                   K=(u-v)Z(2n+1+(u+v+2M\tau)Z).
$$
取权 $\sigma=1/11$，约去单项式并首一化后，用 $y$ 表示步长十一的变量。直接算得
$$
 \begin{gathered}
  \widehat F=(y^2+3)(y+9),\qquad
  \widehat G=(y^2+3)(y+2),\qquad \widehat W=(y^2+3)^3 .
 \end{gathered}
$$
下文的约化式在只比较因子时允许略去非零常数。涉及相加时必须保留各初式的相对系数。

## G4608b　换一个减项

用 [G4585](../punctured-graphs-20261230/source74.md) 的四重整除，选
$$
         L=5Z-Z^2+Z^4,\qquad R=\theta F-LF,\qquad
         V_4=KF^2G-6T_0 W R .
$$
这个 $L$ 来自 $Z$ 变量上 $1+5Z+Z^2$ 的 Euler 对数导数，保留到四次。实际检验不需要相信这个选择的来源，直接以整数多项式相乘和求导即可。这里 $V_4$ 与曲面坐标没有关系。
