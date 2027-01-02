# 射影极点给出的斜率与有限赋值

## G3161a　只余一正一负

将 G3160b 的结论写成
$$
 X=P^a/Q^B,\quad Y=P^c/Q^D,\qquad
 a\ge0,\quad c,B,D>0,\quad N=Bc-aD>0 .
$$
此时 $\pi=g^B/f^D,\ \chi=g^a/f^c$。在各射影极点 $\pi$ 正则，故 $D/B$ 至少为 $g,f$ 对应极阶之比。至少有一处不同于零，故 $D\ge B$，$\infty\in\Lambda$ 时严格大于。进而 $c>a$。由 $\theta$ 处的极阶比，存在正有理数 $M$ 使
$$
      \deg P=DM,\quad \deg Q=cM,\quad
                       \deg X=-NM,\quad \deg Y=0 .           \tag{3161}
$$
$\chi$ 的正则性排除零以外的共同零点。若零为共同零点，令 $K\ge2$ 为 $A$ 在零处的重数，则
$$
                       (K-1)c\le aK .                        \tag{3161a}
$$

## G3161b　考察去分母后的导数

在变量 $\xi,\eta$ 上写
$$
     \Phi=Q^D A(\xi,\eta)
                  +(P^a Q^{D-B}\xi-P^c\eta) B_0(\xi,\eta).
$$
齐次 Euler 等式给出 $U\Phi_\xi(U,V)+V\Phi_\eta(U,V)=0$。由于 $U,V$ 互素，有多项式
$$
   T=\frac{\Phi_\xi(U,V)}{V}
     =-\frac{\Phi_\eta(U,V)}{U}
     =Q^D\gamma\, B_0(U,V)/V .                              \tag{3161b}
$$
最后一式在函数域中用 $w=U/V$ 微分得到。$T$ 非零。沿每条仿射素因子，$U,V$ 至少一个为单位，故 $T$ 的阶就是在这个单位所定的射影坐标内取一元导数的阶。由 G3159a，$T$ 的零因子均来自 $P Q$，包括把 $w=\infty$ 用另一坐标核查的情形。
