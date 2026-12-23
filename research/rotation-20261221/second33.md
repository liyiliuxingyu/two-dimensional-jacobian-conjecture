# 第二次约化的奇偶方程

## G770a　两种不同的误差上界

在 (769a) 中有
$$
                       \|I\|\le\sqrt M,\qquad \|I_o\|\le M .
                                                               \tag{770}
$$
事实上先假设 $\|I\|>\sqrt M$。取偶次部分，$3I^2$ 的偶次部分范数是 $\|I\|^2$，因为除以达到最大值的系数的平方后其约化是非零平方。$P$ 只有偶次，故 $P\theta I$ 的偶次部分范数至多 $\|I\|/2$。$|C|\le\sqrt M$，其余各项范数也严格小于 $\|I\|^2$，矛盾。已得第一式后，(769a) 给 $\|P\theta I\|\le M$。因 $\bar P=\bar A^2\ne0$，乘法范数性给 $\|\theta I\|\le M$。奇次指数均为二进单位，故得第二式。

## G770b　保留临界项

取 $|\epsilon|=\sqrt M$，以下在剩余域中书写。令
$$
 \begin{gathered}
       T=\overline{I_e/\epsilon},\quad
       W=\overline{I_o/\epsilon^2},\quad c_*=\overline{C/\epsilon},\\
       a=\overline{\alpha/\epsilon^2},\quad
       l=\overline{\lambda/\epsilon^2},\quad
       h=\overline{2/\epsilon^2}.
 \end{gathered}
$$
$T$ 只有偶次，$W$ 只有奇次，$z^2\mid T,\ z^3\mid W$。在下式中 $A,E,O,E_*,O_*$ 都表示相应约化。用 (770) 将 (769a) 除以 $\epsilon^2$，再约化。因 $\|(\theta I)_e\|\le\sqrt M/2<M$，得到
$$
 \begin{aligned}
     A^2 W&=h E O^3+a z O^2+l z^2 O+c_* O T,\\
   T^2+c_* E T
       &=h\{O^4+A^2(E E_*+O O_*)\}+a z E O+l z^2 E .
 \end{aligned}                                                  \tag{770a}
$$
$E_*$ 支撑在 $2\bmod4$，$O_*$ 支撑在 $3\bmod4$。它们是除二后取得的系数，不能在约化以后才作除法。
