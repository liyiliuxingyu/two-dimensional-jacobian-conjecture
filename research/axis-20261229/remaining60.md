# 两条标记还留下哪一步

## G3392a　回到同一个局部输入

本卷先接续 [G3272](../contracted-lines-20261229/correctedmoment58.md) 至 [G3281](../contracted-lines-20261229/rankdefect58.md)。假定 [G3069](../projection-gap-20261228/setting57.md) 的公共分母三，$P(x)$ 只有一个不同零点，$x=\infty$ 只有一个有限值末组。称为单前缀条件。先固定 $W=3$，未分歧标记数 $n=2$，且 $r=p-q=2$。按 [G3112](../projection-gap-20261228/onecenter57.md)，正方向唯一。由 $rm=3p-1$ 及 $m+n=3R$，
$$
    p=2R-1,\quad q=2R-3,\quad m=3R-2,\quad d=3R-5,\quad R\ge3 .
$$
令 $l=2R-2$，此处 $l$ 指偶整数，不再用作商图的局部坐标。[G3281](../contracted-lines-20261229/rankdefect58.md) 在光滑轴没有秩零点时留下 $(R,k)=(3,2),(5,1),(5,3)$。复算 $E=qm-2-R(1+k(R-1))$，分别得 $4,64,24$，轴上导数的公共零阶之和 $E/l$ 分别为 $1,8,3$。该筛选本身未给出矛盾。

## G3392b　改取不依赖秩的输入

使用 [G3140](../projection-gap-20261228/rootcover57.md) 的 $g=x^3y-\beta x-\alpha,\ s=1/x,\ H=sg^R,\ u=1/g$。两个目标为多项式 $F(H,u),G(H,u)$，令 $v=1/H$。平移第一目标减去一般常数，从此仍记为 $F$。可再以非零常数伸缩 $u$，保持 $H$ 不变。于是有
$$
 \begin{gathered}
    [F,G]_{H,u}=c H u^l,\quad
    N=1-2tu+u^2,\qquad c\ne0,\quad t^2\ne1,\\
    B(v,u)=(v^{3p}F(1/v,u)/c_U)^{1/p}
          =N+Cv+Dv^2+Ev^3+O(v^4).
 \end{gathered}
$$
此后 $E$ 专指三次系数。根在 $\mathbb C(u)[[v]]$ 中取常数项 $N$。[G3150](../projection-gap-20261228/inversejet57.md) 及 [G3272](../contracted-lines-20261229/correctedmoment58.md) 给出 $C,D$ 为次数至多一的多项式。以下从第三个系数出发，不预设轴上微分的秩或有限重合点的数目。
