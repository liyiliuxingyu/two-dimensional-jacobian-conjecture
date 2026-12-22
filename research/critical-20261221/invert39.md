# 两个低次微分恒等式

## G1200a　统一两种分母

由 G1196、G1199，有常数 $\rho\ne0,\beta$，使
$$
 \begin{gathered}
       D^2=EF+L^3 F',\qquad
       \rho F=(E+\beta L^2)D+\alpha L^3 D',\\
       \alpha=\frac{A_0}{C_0}=
                   \frac{2(2B^2-5B+8)}{B(2B^2-8B+5)} .
 \end{gathered}                                                \tag{1200}
$$
$B\ge6$，故 $0<\alpha<1$。后一不等式清分母之差为 $2B^2(B-6)+15B-16>0$。当 $L$ 为常数，$D,E,F$ 次数依次为四、二、六，直接采用这些多项式与算子 $L^3\partial_t$。

## G1200b　把分母的根送到无穷

当 $L$ 一次，平移得 $L=\ell t$。置 $X=1/t$，定义
$$
   D_*=X^4D(1/X),\quad F_*=X^6 F(1/X),\quad
                E_*=X^2 E(1/X)+6\ell^3 .
$$
因 $D(0),F(0),E(0)$ 都非零，其次数仍为四、六、二。直接微分得
$$
 \begin{aligned}
    D_*^2&=E_*F_*-\ell^3 X F_*',\\
    \rho F_*&=(E_*+\beta_*)D_*-\alpha\ell^3 X D_*',\\
    \beta_*&=\beta\ell^2+(4\alpha-6)\ell^3 .
 \end{aligned}
$$
此时 $F_*(0)=1$。所以一次分母情形中，微分算子 $-\ell^3 X\partial_X$ 的系数在一个有限点为零，$F_*$ 在那里非零。
