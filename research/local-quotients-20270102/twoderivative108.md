# 沿截面取导数后出现不允许的留数

## G7284a　必须保留截面的全导数

沿 $z=z_*(x)$，$\widetilde G_x+z_*'\widetilde G_z=0$。因而
$$
 \begin{aligned}
   \left(\frac{A_1}{h}\right)'\frac{B_1}{h}
       &=(\widetilde F_x+z_*'\widetilde F_z)\widetilde G_z\\
       &=\widetilde F_x\widetilde G_z-\widetilde F_z\widetilde G_x
        = c_* h^{-3} ,
 \end{aligned}
$$
其中 $c_*\ne0$ 为原雅可比常数。最后一项来自 $dx\wedge dy=h^{-3}dx\wedge dz$。若只将 $\widetilde G_x$ 直接置零，第一行的 $z_*'$ 一项不会正确抵消。

## G7284b　矛盾与前人成果的范围

故 $(A_1'h-A_1h')B_1=c_*$，两因子都是非零常数。于是 $(A_1/h)'=C/h^2$，$C\ne0$。在任一单根 $c_i$ 处右端留数为
$$
                    -C h''(c_i)/h'(c_i)^3\ne0
$$
因为 $h$ 首一二次且根不同。有理导数的留数为零，矛盾。

这复核了 [G296](../square-20261219/centers19.md) 在恰有两个十五重根且均为五重行时的排除。该处还处理了需要先求低次数插值的更多底值。本章只用两个值，不取其他情形的插值为已知。
