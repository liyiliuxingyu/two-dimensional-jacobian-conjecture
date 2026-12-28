# 局部临界轴的第二次权比较

## G477a　首面有一个单根时

转到独立的局部问题。沿用 [G458](../layers-20261220/choice24.md) 及 G462。设选中的特征指数为 $n_i$，$i>1$。为本章方便记
$$
     Q=r/d_1,\quad P=n_1/d_1,\quad S=P+Q,\quad
         g=m d_1,\quad \delta=bm(n_i-n_1).
$$
故 $P>Q\ge2,\ (P,Q)=1$，且
$$
       ea+b=b Sg+\delta,\qquad \delta\ge2 .
$$
把 G462 中首一多项式的根写成 $H$，即
$$
 \begin{aligned}
       z=\rho^a,\quad t=\rho^b y,\qquad
        U&=\rho^{bQg}\big(H(y)^Q+O(\rho)\big),\\
        V&=\rho^{bPg}\big(c H(y)^P+O(\rho)\big),\qquad
                       \deg H=g,\quad c\ne0 .
 \end{aligned}                                                \tag{477}
$$
第二式由 G458–459 的第一个非零常系数给出。作过减去 $U$ 的函数的目标变换。若 $H$ 有任一单根 $y_0$，则
$$
       \boxed{\qquad S-1\mid Q\delta
                 \quad\text{或}\quad S-1\mid P\delta .\qquad} \tag{477a}
$$
以下证明不要求 $H$ 的其他根单纯。

在该点附近用 $Y=y-y_0-\chi(\rho)$，$\chi(0)=0$，使 $\rho^{-bQg}U$ 的 $Y^{Q-1}$ 项恒零。这通过对 $Y$ 的 $Q-1$ 阶导数应用隐函数定理得到。轴上的首式在该点有重数恰 $Q$，故下一阶导数是单位。置 $Y=\rho^x Z,\ x>0$。有理权可以开根，阶数按原 $\rho$ 计。在 $x$ 充分小时，两式最低阶分别为
$$
            A=Q(bg+x),\qquad B'=P(bg+x)
$$
且首式分别为非零常数乘 $Z^Q,Z^P$。原行列式为 $z^{e-1}$ 乘单位，所以这里 $d\rho\wedge dZ$ 的系数阶为 $ea+b+x-1$，首项非零常数。比较两最低阶得
$$
       A+B'\le ea+b+x,\qquad
         x_*=\delta/(S-1)
$$
是若两直线继续下去的等点。

## G477b　不能提前改换首式

至 $x_*$ 为止，只需考察两式中 $Z$ 次数分别小于 $Q,P$ 的项。每个次数只需第一个非零 $\rho$ 系数，因此若有更早变化必有有理的首次。此刻两阶仍取原直线值，首式记为 $\Phi,\Psi$，次数恰为 $Q,P$。若在 $x_*$ 之前，比较外积所得
$$
                 Q\Phi\Psi'-P\Psi\Phi'=0
$$
迫使两式为同一个一次式的 $Q,P$ 次幂乘非零常数。由 $\Phi$ 的 $Z^{Q-1}$ 项为零，一次式只能正比于 $Z$。这与出现新项矛盾。

因此在 $x=x_*$，两直线仍给正确阶数。此时外积给
$$
             Q\Phi\Psi'-P\Psi\Phi'\in\mathbb C^\times .
$$
两式没有公共根，特别在零点至少一个有非零常数项。原先按 $\rho,Y$ 展开只有整数次幂，所以 $Q x_*$ 或 $P x_*$ 为整数。这证明 (477a)。在 $(Q,P)=(2,3)$ 时结论是 $\delta$ 偶。还能确定首坐标恰在 $Y=0$ 有
$$
                      \operatorname{ord}_\rho U=2bg+\delta/2 .
$$
因为此时 $\Phi$ 不含一次项，若无常数项就在零有重根，违反外积。这里 $Y=0$ 是移动后的临界点，未强制使用原来固定的 $y=y_0$。
