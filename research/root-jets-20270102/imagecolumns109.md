# 低次带权导数的全部像

## G7351a　原像次数的两种可能

写 $\mathcal V_j$ 为所有次数至多 $j$ 且可写成 $\mathcal L_{b_j}(U)$ 的多项式，$b_j=2+(j-1)/3$。令 $T_j=[h^{b_j}]_{\ge0}$。由 [G7318](../local-quotients-20270102/primitivedegree108.md) 或直接比较最高次，
$$
  \mathcal V_j=\operatorname{span}
    \{\mathcal L_{b_j}(T_j),\mathcal L_{b_j}(x^i)\ (0\le i\le j-2)\}
                       \qquad(2\le j\le5).
$$
确实第一项次数至多一。若 $\deg U=3b_j$，先减去 $T_j$ 的适当倍数。剩余非零原像次数 $n\ne3b_j$ 时，像的次数为 $n+2$，故 $n\le j-2$。反过来所列各项都在要求的次数范围内。

## G7351b　逐列计算

令 $W_j=\mathcal L_{b_j}(T_j)$。用 [G7348](threevalues109.md) 的 $h$ 得
$$
 \begin{aligned}
 W_2&=(56x-70)/243,&W_3&=(-80x-40)/243,\\
 W_4&=0,&W_5&=(-770x-1120)/6561 .
 \end{aligned}
$$
这里 $T_4=h^3$。其余每个单项式产生
$$
      (i-3b_j)x^{i+2}+(i-b_j)x^i+(i/3)x^{i-1},
$$
$i=0$ 时末项省去。按次数互异可见四个空间的维数分别为 $2,3,3,5$。这还没有给出在三个根处的取值秩。
