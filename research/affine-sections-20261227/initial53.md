# 四次两图系统的低次初值

## G2470a　选用未作首式伸缩的坐标

取 G317 的 $N=4$，记
$$
\begin{aligned}
 X&=P(w)+L B(w)+L^2 C(w)+L^3 w,\\
 Y&=Q(w)+L E(w)+L^2 w,\qquad
 \Phi=\eta T+\delta T^2+\beta T^3+\alpha T^4 .
\end{aligned}
$$
本节 $B,C,E$ 是短式系数。以 $X-C'(0)Y$ 代替 $X$，仍用相同字母，于是 $C'(0)=0$。第二图上负次项为零给出
$$
                 E(0)=C(0)=\eta,\qquad B(0)=\delta .
$$
直接比较雅可比中 $L$ 的四个低次项，即 [G147c](../seven-20261215/short10.md)，得到
$$
 \begin{aligned}
 BQ'-EP'&=\alpha,\\
 BE'+2CQ'-2wP'-EB'&=\beta,\\
 B+2CE'+3wQ'-2wB'-EC'&=\delta,\\
 2C+3wE'-2wC'-E&=\eta .
 \end{aligned}                                              \tag{2470}
$$

## G2470b　不能丢掉的非零常数

记下标为相应次的系数，则 $E_1=0,\ C_2=5E_2/2,\ C_3=2E_3$。第三式取二次得 $-3B_2+6Q_2+6\eta E_3-3\eta C_3=0$，故 $B_2=2Q_2$。第二式取一次得 $2\delta E_2+4\eta Q_2-2P_1-2\eta B_2=0$，故 $P_1=\delta E_2$。第一式取常数得到
$$
                       \alpha=\delta(Q_1-\eta E_2)\ne0 .
$$
特别 $\delta\ne0$。这仅用两图系统，不预设有原平面上的反例。
