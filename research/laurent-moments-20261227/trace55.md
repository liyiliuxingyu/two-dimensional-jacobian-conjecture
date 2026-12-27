# 全阶原函数条件的逆命题

## G2735a　重新提取系数

在 G2734 只需 $F\in\mathbb C(z)[[X]]$。取 $b^A=F_0$，令 $D=F/F_0$，取
$$
       \xi=X b^{-1}D^{-1/A},\qquad U=\xi^{-A},\qquad
           M_r=[X^{r-d}]D^{r/A}\quad(r\ge d).
$$
在 $K=\mathbb C(z,b)$ 中反演得到 $X=b\xi+O(\xi^2)$。固定 $\xi$ 对 $z$ 求导，有
$$
                 \partial_z\widetilde V
                   =-\frac{\gamma}{A}\xi^{A+1}X^{d-1}X_\xi .
$$
所以低于 $A+d$ 的系数都是常数。余下各项利用 G949 的留数换元得到
$$
 \begin{aligned}
   ([\xi^{A+r}]\widetilde V)'&=-\frac{\gamma}{A}
       \operatorname{Res}_{X=0}\xi^{-r} X^{d-1}\,dX\\
                     &=-\frac{\gamma}{A} b^r M_r .
 \end{aligned}                                                 \tag{2735}
$$

## G2735b　每一项只需一个有理解

若 $b^r M_r$ 在任意有限代数扩张有原函数，除以 $b^r$ 再取到 $\mathbb C(z)$ 的归一化迹，得到
$$
             R_r'+\frac rA\frac{F_0'}{F_0}R_r=M_r,
                    \qquad R_r\in\mathbb C(z).                 \tag{2735a}
$$
反过来 $b^r R_r$ 就是原函数。迹与导数交换，因为特征零代数扩张中微分唯一延拓。以上逐阶成立，无须预先给所有原函数找到同一个扩张。
