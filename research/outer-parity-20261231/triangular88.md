# 系数的依赖次序

## G5654a　写成四条递推

因 $F=F_t Q^{2h}$，$\theta=2h F\,d/dF$。置 $c_*=2hF_t$。在模 $x^{J_*+1}$ 下，G5652、G5653 化为
$$
\begin{aligned}
 (\theta+3h) C_0 &= c_*\bigl(C_2-2x^d C_1/\mathcal L\bigr),\\
 (\theta+2h) C_1 &= c_*\bigl(3C_3/2-3x^{2d} C_1/\mathcal L^2\bigr),\\
 (\theta+h) C_2 &= -2 c_*x^{3d} C_1/\mathcal L^3,\\
 \theta C_3 &= -c_*x^{4d} C_1/(2\mathcal L^4).
\end{aligned}
$$
例如 $F b_1/L^3$ 在 $Q$ 上的次数为 $4h-3s=h-3d$，故第三行除以 $Q^h$ 后出现 $x^{3d}$。第四行的二次根号已包括在 $\Lambda$ 中。

## G5654b　积分常数没有落在比较区间内

在第 $r$ 阶 $1\le r\le J_*$，从下向上先读 $C_3,C_2$，再读 $C_1,C_0$。左侧分别乘 $-r,h-r,2h-r,3h-r$，均非零。右边涉及 $C_1$ 的项都降低所读的阶数。在同阶只须先有 $C_3$ 以确定 $C_1$，以及 $C_2$ 以确定 $C_0$。

故无须猜测积分常数。$C_3$ 的常数已经给出，其余三条可能出现的零因子在阶 $h,2h,3h$，均超过 $J_*$。
