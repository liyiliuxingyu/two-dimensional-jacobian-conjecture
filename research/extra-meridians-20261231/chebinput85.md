# 把交数写成高度逼近的误差

## G5441a　不预设覆盖来源

固定奇数 $m\ge3$，$d\ge1$。取任意两个首一多项式 $X(u),Y(u)$，次数分别为 $2d,md$。写
$$
        H=C_m(X)-Y^2,\quad 0<\ell=\deg H<2md,
        \qquad g=\gcd(X',Y'),\quad K=\deg g .
$$
本章至下文的次数下界不要求本原。应用 G5440 时 $K$ 为各有限参数重数减一之和。

在 $u=\infty$ 取平方根 $R=\sqrt{X^2-4}\sim X$，令 $Z=(X+R)/2$，再取 $S=Z^{m/2}\sim u^{md}$。因 $X$ 极阶偶，这些都是整数次 Laurent 级数。由 $Z+Z^{-1}=X$，得
$$
            C_m(X)=S^2+S^{-2},\qquad
                    \frac{S'}S=\frac{m X'}{2R}.
$$

## G5441b　首个不匹配项

分解 $Y^2-S^2=S^{-2}-H$。因 $H$ 非常数，$S^{-2}$ 不影响首项。由 $Y+S\sim 2u^{md}$ 可得
$$
             E=Y-S\sim -\tfrac12\operatorname{lc}(H)\,u^{\ell-md}.
$$
引入算子 $\partial=2R(d/du)/(mX')$，则 $\partial S=S$，且对首项 $a u^k$ 的任意级数，$\partial$ 不增加次数，在同次幂的系数为 $ak/(md)$。$k=0$ 时此系数为零，仍可如此比较。
