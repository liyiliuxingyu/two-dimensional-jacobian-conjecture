# 从三次分支回到一般临界点

## G4208a　核对的范围

[G4188](../mixed-cubic-20261230/cubicclaim69.md) 的结论以 [G3927](../volume-form-20261230/statement66.md) 的中间层和 [G3906](../volume-form-20261230/shape66.md) 的体积系数为前提，排除一次判别式下的 $q=3$。此处先独立复算其混合型中 $h\equiv2\bmod3$ 的几处计算。沿用 [G4159](../mixed-cubic-20261230/remainder69.md)，有
$$
 \begin{gathered}
 a,h\ge1,\quad w=ah,\quad p=3w+h,\quad n=2w+h+1,\\
 H=1-4b,\quad \alpha=p/3,\quad T=-3H/h,\qquad bH\gamma\ne0,\\
 t=X/Y,\qquad V=Y^3(1+t+bt^2)+Y^2(d+et)+Y(c+\gamma t).
 \end{gathered}
$$
$D(f)$ 是体积表达式中次数为 $a$ 的首一多项式。下文涉及幂级数的二次式将另记为 $A+Bt+bt^2$。

## G4208b　两个方向的展开

把按 [G4162](../mixed-cubic-20261230/matchfive69.md) 归一化后的 $U$ 写成 $\sum_i Y^{p-i}P_i(t)$。以 $z$ 记录总次数的下降，对 $V^{(p-j)/3}$ 在 $t=z=0$ 作形式展开，配常数并移位 $z^j$，得到齐次系统解 $\sum J_i(t)z^i$。选常数使 $E_i=P_i-J_i$ 在 $t=0$ 为零。记 $J_{i,k}=[t^{n-k}]J_i$。

首先从原坐标单项式重建误差的行列式。其次仅用二次式的仿射变换求导重建 $J_{i,k}$。最后另核对两类消元矩阵。各次复算共享的输入会逐一标出。
