# 六个底值的第五个方程

## G1198a　只处理二阶水平开根

现在取 G1194 的 $u=2,\ h=3$，故 $M=6$。令 $J_5,c_5$ 仍由 G1185 的公式定义，因 $B\ge6$，$c_5\ne0$。对 $2\le j\le5$，记 $z_j=(j-1)/B$，置
$$
       P_j=\frac1{c_j}
           \sum_{\substack{\ell=2,3\\\ell\le j}}
                z_j\binom{z_j-1}{j-\ell}(Bx)^{j-\ell}U_\ell .
$$
在模 $F^2$ 时普通组只需一次式，重根组降三次起系数全消失，所以 $R_i\equiv0$ 对 $i\ge4$ 成立。这给
$$
           J_j\equiv x^j+F P_j\pmod{F^2} .                   \tag{1198}
$$
其中 $P_2=a-v,\ P_3=-v x-2(Lx)'/B$。这里 $x=D/L$。

## G1198b　第五项的低次余量

由 G909、G910，$\nu_5=c+1$ 为整数，故除去 $F^{c+1}$ 的常数倍后，$J_5=\mathcal L_{\nu_5}(K)$，其中 $\deg K\le3h+1=10$。和 G1195a 同理，$K+LJ_3/\nu_5$ 被 $F$ 整除，商的次数至多四。于是
$$
     J_5\equiv F'LJ_3-\frac F{\nu_5}(LJ_3)'+FF'm_5
                         \pmod{F^2},\qquad \deg m_5\le4 .    \tag{1198a}
$$
$\nu_5$ 非整数或 $J_3$ 的下标换成二时，这一推导不能原样套用。
