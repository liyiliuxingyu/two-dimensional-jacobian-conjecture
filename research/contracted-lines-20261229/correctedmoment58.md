# 两条标记的第二位移不必相消

## G3272a　前卷留下的一个例外

本组回到 [G3138](../projection-gap-20261228/quotientchart57.md) 的单前缀条件。这里 $U,V$ 重新表示 Keller 对的两个目标，$p,q$ 是矩形归约中的整数。取公共分母三、$W=3$、两条未分歧标记 $n=2$、$r=p-q=2$。由 $rm=3p-1$ 和 $B=m+2=3R$，得
$$
   p=2R-1,\quad q=2R-3,\quad m=3R-2,\quad d=3R-5,\quad R\ge3 .
$$
末界用 $q>1$。取 [G3140](../projection-gap-20261228/rootcover57.md) 的 $u=1/g,\ H=s g^R,\ v=1/H$，其中 $s=1/x,\ g=x^3y-\beta x-\alpha$。从 [G3150](../projection-gap-20261228/inversejet57.md) 取
$$
 (v^{3p}(F(1/v,u)-u_*)/c_U)^{1/p}
           =N(u)+v C(u)+v^2 D(u)+O(v^3).
$$
同 G3153，伸缩 $u$ 使 $N=1-2tu+u^2$，$t^2\ne1$。伸缩保持 $H$ 不变，连同 $C,D$ 同时换元。由 (3150a)，$C,D$ 次数至多一。置 $D=D_0+D_1u$。

## G3272b　直接比较根的和

设 $N$ 的两根为 $\lambda_i$，$N+v C+v^2 D$ 在其上的根记为 $\lambda_i+A_i v+B_i v^2+O(v^3)$。由 [G3151](../projection-gap-20261228/traceshift57.md)，
$$
 A_i=-C(\lambda_i)/N'(\lambda_i),\qquad
                  B_i=-(R-1)A_i^2/\lambda_i .
$$
这是局部比较，未用 $r>3$。由首一二次方程的根和与根积，得
$$
 \begin{aligned}
 D_1&=(R-1)\sum_i A_i^2/\lambda_i,\\
 D_0&=A_1 A_2-(R-1)\sum_i A_i^2/\lambda_i^2 .              \tag{3272}
 \end{aligned}
$$
根和的二次项为 $-D_1$。因此不能直接采用 [G3153](../projection-gap-20261228/quadraticmark57.md) 中令这个二次项为零的等式。
