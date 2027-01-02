# 在新的固定目标侧重证原函数方程

## G7330a　反演系数及其对应

按 $t$ 取首一式
$$
       \mathcal P=h^{3v}(G-\lambda)=\prod_i(t-t_i),
       \qquad Z=\mathcal P^{1/m},\qquad
                     t=Z+\sum_{j\ge2}a_j Z^{1-j}.
$$
$G$ 已代入 $y=h^{-3}(t-S_0)$。对数形式给
$$
             Z=t\exp\left(-\sum_{j\ge1}\frac{p_j}{mj}t^{-j}\right).
$$
逐降幂反演，$a_j=p_j/(mj)$ 加上只涉及 $p_2,\ldots,p_{j-1}$ 的权 $j$ 多项式。给 $p_i$ 权 $i$。这个三角关系在 $j>m$ 时仍成立，等价于先按形式幂级数求对数再比较系数。特别 $\deg a_j\le jD$。

## G7330b　原函数条件

设 $Y=(G-\lambda)^{1/m}$，$Z=h^{1/k}Y$。固定 $Y$ 求 $F$ 对 $x$ 的导数，得非零常数乘 $Y^{1-m}\partial_Y y$，符号与 [G7317](../local-quotients-20270102/exactforms108.md) 相反。最高项以及每个 $a_j$ 项的非零倍数，分别给 $h^{-3+1/k}$ 及 $a_j h^{-3-(j-1)/k}$ 的原函数。按 $h^{1/k}$ 的特征投影并用 [G7318](../local-quotients-20270102/primitivedegree108.md) 的极点比较，令 $a_0^{\rm inv}=1$ 单独表示最高项，则
$$
   a_j=\mathcal L_{b_j}(U_j),\qquad
   b_j=2+(j-1)/k,\qquad
   \mathcal L_b(U)=hU'-b h'U,\quad U_j\in\mathbb C[x]
$$
对 $j=0,2,3,\ldots$ 成立。此式中的 $j=0$ 左边取 $a_0^{\rm inv}$，与 G7328 的次数参数 $a_0$ 无关。
