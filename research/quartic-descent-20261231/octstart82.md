# 转向八次首系数

## G5227a　选择唯一的无穷比值

下面取 $j=4$，即 $A=wC,\ h=wH,\ \deg C=7,\ \deg H=11$。按 G5206 先令 $C(0)=H(0)=1$。记 $\rho$ 为 $H^2/(w C^3)$ 在无穷处的非零极限。按 [G4792](../adjacent-coefficients-20261230/shortrem77.md) 取 $\eta=1/\rho$ 及 $\eta r^2=1$，替换 $(w,X)$ 为 $(\eta w,rX)$ 后将 $U$ 另乘 $\eta r$。这使 $C,H$ 分别变为 $C(\eta w),H(\eta w)$，且 $c$ 变为 $\eta c$。故可令 $\rho=1$。

这里 $r$ 仅在本次缩放中是常数。$B=D/A$ 的无穷次数 $z$ 不变。允许扩至代数闭包，因此不会失去原域中潜在的输入。

## G5227b　只留下四个低次参数

由
$$
       \left(\frac{H^2}{wC^3}\right)'=-\frac{H}{w^2 C^4}
$$
知此导数的无穷次数为 $-19$，故比值减一恰从 $w^{-18}$ 开始。于是
$$
 \begin{aligned}
       E&=H^2-w C^3=1+d_1w+d_2w^2+d_3w^3+d_4w^4,\quad d_4\ne0,\\
       H&=(C+3wC')E-wC E'.
 \end{aligned}
$$
末式由第一式及 $CH+3wC'H-2wCH'=1$ 直接展开。此处 $E$ 暂作四次余式，不再表示 G5205 的二次项右端。
