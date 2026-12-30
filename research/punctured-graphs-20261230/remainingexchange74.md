# 倒数交换留下的首项约束

## G4552a　负幂与恒值

由 G4544、G4546 和 G4551，在 $M_{12}<0$ 的非正行中只剩 $a=0,\ p\le0,\ Q=d>0$。$k\ge0$ 且 $k\le p$，所以 $p=k=0$。写
$$
        y=1/A,\qquad L(A,z)=\sum_{i=0}^d a_i(z)y^i,
        \quad a_0(0)=\nu\ne0,\quad a_i(0)=0\ (i>0).
$$
这里 $a_d=h_{-Q}$。记 $t=\operatorname{ord}_0 a_d>0,\ e=e_f=e_g$。G4548 得 $\gcd(d,t)=1$。G4549 得
$$
         N(z',v')\sim C_9 v^{-(r-1)t}(\lambda/z-\nu)^{d-r+1}.
$$

## G4552b　有理函数恒等式

比较 G4536 的 $v$ 幂和 $z$ 系数，有
$$
 \begin{split}
                (r-1)t&=d(1+e)+r-1,\\
           a_d(z)^{r-1}&=C_{10}\,z^{d(2+e)}
                                     (\lambda/z-\nu)^{d-r+1}.
 \end{split}
$$
而 $a_d$ 被 $(z-p_0)^{\lceil d/r\rceil}$ 整除。故 $d-r+1>0,\ \lambda/\nu=p_0$，并有
$$
        a_d(z)=\beta z^t(z-p_0)^u,\qquad
        d=(r-1)(u+1),\qquad t=1+(e+1)(u+1).
$$
$u$ 为正整数。此处没有使用 G4533 的特殊值等式。恰在这一路径，特殊值可以同时有平面外的原像。
