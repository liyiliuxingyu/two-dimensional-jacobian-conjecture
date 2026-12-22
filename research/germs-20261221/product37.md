# 用一个有限乘积跨越两个尺度

## G1009a　同一系数两次读取

令
$$
          \mathcal P=\prod_{\zeta\in\mathcal C}
                                      (AB-H(\zeta Y)).
$$
乘积对全部 $N$ 次旋转不变，是 $A,B$ 的多项式，代入后为正则形式级数。在母图中由 (1008) 得其阶为 $e+\rho+aT$。因为各个非恒等因子对应的差阶为 $a j_\zeta/N<e+\rho$，没有因子恒零。

在子图中置 $b=\operatorname{ord}_s\mathcal P$，首式对新纵坐标的次数为 $D$。两图都先从 $v$ 减去子图的共同截断，这在母图中仅给正则平移。对平移后的 $\mathcal P$ 读取纵坐标的第 $D$ 次项。它在两图的阶相差 $D\delta$，得
$$
                    b-D\delta\ge e+\rho+aT .                  \tag{1009}
$$
两图都有正的代入阶，因此形式级数仍逐阶有限。

## G1009b　取最接近的一支

在子图上重选 $Y$，使 $AB-H(Y)$ 的阶在各个旋转中最大。记各因子阶为 $b_\zeta$。按 G1006 有 $b_1\le e+\rho'$。非恒等旋转的两项差阶为 $a'j_\zeta/N$，由最大性得 $b_\zeta\le a'j_\zeta/N$。所以
$$
                b\le e+\rho'+a'T,\qquad D\le 1+kT .          \tag{1009a}
$$
后式用 (1009) 以及 $a'-a=k\delta$。若 $b_1<e+\rho'$，则每个首式都按 (1006) 第一行计算，在子图的无穷点有次数 $kb_\zeta/a'$。此时 $D=kb/a'$。代入**下界** (1009) 得 $D\ge k\theta+kT$，矛盾。故 $b_1=e+\rho'$。
