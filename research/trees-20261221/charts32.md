# 两类余项共用一个有理底坐标

## G694a　每个变化提升只消耗一个单极点

从本章起撤去 G686 的附加假设，回到 G650 的全部情形 II。由 (678)、(693c)，剩下 $ed=1$ 或 $ed=2$ 且截断不同。定义
$$
      a_0'=ed,\qquad h=h_0/a_0',\qquad g=B_t/h,\qquad
                          s=h\nu .
$$
以下 $h$ 不再代表原源到中间面的次数，$s$ 与 $g$ 也不是 G686 的次数与多项式。则
$$
 \begin{gathered}
    c(t)^h=\rho+\frac{c_*}{t-\gamma},\qquad c_*\ne0,\qquad
       h=h_\lambda,\quad s\in\mathbb Z_{>0},\quad Is\equiv1\pmod h,\\
                 \tau(z)=\gamma+c_* /(z^h-\rho).
 \end{gathered}                                                \tag{694}
$$
当 $ed=1$，第一式就是 G678a。$h_\lambda\mid h_0$，而由 (678c)，$\nu$ 的分母是 $h_0$，故 $h_\lambda=h_0$。当 $ed=2$，用 G680b 的平方判据或取 $(d,e)=(2,1)$，即得。两种情形的同余式都由 (678c) 消去 $ed$ 得到。因此 $\gcd(h,I)=\gcd(h,s)=1$。

在 (667) 取 $Y^N=U$、$H=\psi$。由于 $\operatorname{in}_\psi D$ 为常数，两份 $Z$ 的开方系数、进而两份 $V$ 的系数都在 $\mathbb C[z]$。这由 G680b、G681b 得到。写 $z_*=D_\psi/2$，它是整数，因为在实际一般 $t$ 上等于 $\deg_y Z$。每份 $Z$ 的首项为 $\pm C Y^{z_*}$，常数 $C\ne0$。

## G694b　带符号的旋转

固定一张与 (667) 相容的图，将它称为变化图。其 $t$ 的首值为 $\tau(z)$，由 $z=c(t)+O(Y^{-1})$ 及超越性确定。$N$ 次单位根旋转产生 $N/h_0$ 个不同的 $\phi$。稳定该 $\phi$ 的旋转作用在两份开根之上。对 $\epsilon^{h_0}=1$，在同一 $H$ 处取
$$
                   (Y,z)\mapsto(\epsilon Y,\epsilon^{-I}z).
$$
若 $ed=1$，它保持变化图。因为 $\tau(\epsilon^{-I}z)=\tau(z)$，另一图首值恒为 $\gamma$。若 $ed=2$，恰有一半的旋转保持该图。确实 $h=h_\lambda$ 且 $\chi$ 只含 $h$ 的倍数次幂。若所有 $h_0$ 次旋转都保持图，则每个这样的旋转都保持 $\chi$，与 (693c) 矛盾。旋转对两份符号的作用由 $\epsilon^{z_*}$ 决定，故
$$
    z_*\equiv
      \begin{cases}0\pmod{h_0},&ed=1,\\
                  h\pmod{2h},&ed=2 .
      \end{cases}                                             \tag{694a}
$$
因此把 $\phi$ 和 $Z$ 的首项符号一起计入，共有一个由 $N/h=qg$ 张图组成的变化轨道。另一轨道仅在 $ed=1$ 时存在。对于 $ed=2$ 的 $(2,1)$，两图有相同 $\tau$，仍由不同的符号区分。
