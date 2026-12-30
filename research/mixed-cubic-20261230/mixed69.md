# 混合型的归一化参数

## G4134a　两个不同的常数

恢复 G4128 的几何假设，取末端 $\beta\ne0$，称混合型。在 [G3908](../volume-form-20261230/same66.md) 的平移后图内，$f=WQ^2-\beta Q$。减去低次目标常数项，再如 [G4108](../punctured-chart-20261230/branchcase68.md) 缩放，有
$$
 \begin{aligned}
      t&=X/Y,\quad F=1+t+bt^2,\quad G=d+et,\\
      V&=Y^3 F(t)+Y^2 G(t)+Y(c+\gamma t),\\
      f&\sim bYX^2+\gamma X,\qquad b(4b-1)\gamma\ne0 .
 \end{aligned}
$$
此处 $\sim$ 仅指相差一个非零常数。用该倍数相应缩放首一 $D$，故可按等号计算。$\beta$ 来自原来环的标记，$\gamma$ 来自坐标缩放。因系数域为复数，取 $\lambda^2=\gamma$，将 $X,Y$ 同乘 $\lambda$，$V$ 除以 $\lambda^3$，可令 $\gamma=1$。

## G4134b　体积系数

写 $f=bYX^2+X,\ S=XD(f)$。缩放只改变常数，[G3906](../volume-form-20261230/shape66.md) 仍给
$$
       \operatorname{Jac}_{Y,X}(V,U)
              =\sum_{i,j\ge0} B_{ij} S^{h+1-i-\ell j}f^j/D(f),
                 \qquad B_{00}B_{01}\ne0 .
$$
只取有限和。$D$ 首一，次数 $a$。$S$ 的指数允许为负，但整个右端是多项式。最高层来自 $(0,0)$，正比于 $Y^w X^n$，总次数 $p+1$。[G4109](../punctured-chart-20261230/fall68.md) 的首次下降表仍成立，次项须另外计算。
