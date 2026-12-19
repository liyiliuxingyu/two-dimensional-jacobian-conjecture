# 最后三个参数的唯一性

## G272a　直接利用截断

沿用 [G271d](layers19.md)，证明 $s=3,4,5$ 时均有 $\Delta=0$。结论是同一行、同首项且所有前层相同的条件下，新的 $\gamma,\beta,\alpha$ 各至多有一个取值。证明不预设 (261a) 的系数关系。

当 $s=3$，$N=8$，第一行 $d=8r+2=2q$，故 $\widehat B^{d/q}$ 次数八。第二行 $d=p$，故 $\widehat B^{d/q}$ 模 $k^{11}$ 是八次多项式 $A/A(0)$。当 $s=4$ 且在第一行，$N=7$，此时 $d=p$，同理 $\widehat B^{d/q}$ 模 $k^{11}$ 为七次多项式。三种情形均有 $H_{N+1}=0$，由 $u_1\ne0$ 和 (271b) 得 $\Delta=0$。

当 $s=5$ 且在第二行，$D=0$，$\deg C\le3$，$p-j=q$。因此 $q(B C'-B'C)$ 的五次项为零，(271a) 直接给出 $\Delta=0$。

## G272b　另两项化为较小的首项方程

剩下两种情况都有 $D=0$。反设 $\Delta\ne0$。记 $\nu=p-j>0$，则
$$
            q B C'-\nu B'C=2\epsilon\Delta k^{N-1}.          \tag{272}
$$
由零点递推，$C(0)\ne0$，否则 $k^N\mid C$，而 $N>a-s$。因此
$$
               C/C(0)\equiv\widehat B^{\nu/q}\pmod{k^N}.
$$
两边的一次系数均非零，允许在各情形另选 $k$ 的比例。以下用 $f_i(T;B_*)$ 表示归一多项式 $B_*$ 的 $i$ 次系数测试，即用 $i![k^i]B_*^T$ 去掉长度 $\lceil i/b_*\rceil$ 的下降阶乘，$b_*$ 是写下的次数上界。所有测试的指数区间均保证所去的因子不为零。

**第一行，$s=5$。** 此时 $\nu=2r+1,\ N=6$。取 $\lambda=q/\nu\in[5/3,2)$，有 $p/q=(3\lambda+1)/(2\lambda)$。改换比例后 $C/C(0)=1+k+v k^2=:C_*$，所以 $\widehat B$ 是 $C_*^\lambda$ 的四次截断，且第五次项为零。取
$$
   A_*=f_5(\lambda;C_*),\qquad
   B_i=f_i((3\lambda+1)/(2\lambda);\widehat B),\quad i=8,9.
$$
三者必须同时为零。后两式清除分母，分母只含 $\lambda$ 的幂与非零常数。计算 $\operatorname{Res}_v(A_*,B_i)$ 的两式公因子，除去有理常数恰为
$$
                         \lambda^4(\lambda-3)^2 .
$$
在本段区间内不为零，矛盾。

**第二行，$s=4$。** 此时 $\nu=4r+1,\ N=7$。取 $\lambda=\nu/q\in[9/7,4/3)$，故 $p/q=2\lambda$。设 $\widehat B=1+k+vk^2+wk^3$。因 $\deg C\le4$，要求
$$
    A_*=f_5(\lambda;\widehat B)=0,\qquad
    B_*=f_6(\lambda;\widehat B)=0,\qquad
    G_i=f_i(2\lambda;\widehat B)=0,\quad i=9,10 .
$$
令 $J=\operatorname{Res}_w(A_*,B_*)$，$K_i=\operatorname{Res}_w(A_*,G_i)$。于是 $\operatorname{Res}_v(J,K_i)$ 均须为零。它们的公因子除去非零常数为
$$
 \begin{aligned}
   &(\lambda-4)(\lambda-3)^3(\lambda-2)^{14}(2\lambda-3)^6\\
   &\qquad\cdot (3\lambda-4)^{11}(3\lambda-2)^2(3\lambda-1).
 \end{aligned}
$$
仍无区间内的根。这里用了两个公因子测试，不能只验其中一项，例如第二行的 $i=10$ 单独会留下 $7\lambda-9$。精确推导见 [late19.py](late19.py) 和[输出](late.log)。

两步都只使用结式消失的必要性。没有把复合结式的每一个根认作真实多项式解。
