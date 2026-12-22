# 一族有理函数的一次负幂

## G1162a　整数总权

设 $\lambda,\nu$ 为有理数，允许有负数，要求
$$
                         m=q\lambda+p\nu\in\mathbb Z_{\ge1}.
$$
在 $z=\infty$ 将 $\Phi,\Psi$ 按首一展开作有理次幂，取
$$
     R=\Phi^\lambda\Psi^\nu,\quad I=[z^{-1}]R,\quad
                       T=F^{-cm} R=U^\lambda V^\nu .
$$
右边最后一个写法规定了两种开根的相容选择。$R$ 的最高次数为 $mB$，每降低 $j$ 次，系数都是 $t$ 的多项式，次数至多 $hj$。这是因为二项式展开中各因子的降次之和为 $j$，每个系数只涉及有限项。于是
$$
                  I\in\mathbb C[t],\qquad \deg I\le (mB+1)h .
                                                               \tag{1162}
$$

## G1162b　一定有有理原函数

若 $\lambda\ne-1$，取
$$
           A(t)=[z^{-1}]\frac{UT}{\lambda+1} V_z .
$$
若 $\lambda=-1$ 则 $\nu\ne-1$，改取
$$
           A(t)=-[z^{-1}]\frac{VT}{\nu+1} U_z .
$$
两式都是有理函数，有限极点只能在 $\Gamma$。有
$$
                   A'(t)=\kappa F^{-c(m+1)} I .              \tag{1162a}
$$
例如第一式在 $t$ 上求导，减去 $z$ 导数 $\partial_z(UT V_t/(\lambda+1))$ 的负一次系数。后者恒为零。乘积求导后剩下的正是 $T$ 乘 (1161) 的行列式。第二式对调两列并改号。论证只在整数幂 Laurent 级数环中取负一次系数。
