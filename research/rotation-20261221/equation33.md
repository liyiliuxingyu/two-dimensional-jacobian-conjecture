# 四次参数必满足单变量恒等式

## G762a　不用余式投影次数

(761) 给 $dw\wedge dQ=t\,dt\wedge dz$，而 $dx\wedge dy=-s\,dt\wedge dz$，故新雅可比与 $-s/t$ 成正比。由 (761a) 比较 $Q^4$ 的系数恰为 $w$。因此
$$
                  U_wV_Q-U_QV_w=wQ^4-bQ^3-Q^2+bQ-1.
$$
这证明了[第二十八卷 G560](../vertical-20261220/cubic28.md) 的输入，暂时将 $\deg B=m+1$ 改为不等号。为便于独立核验，再列出消元。由 $Q^3,Q^2$ 两项
$$
     A-\theta A=B-3\theta B-b/2,\qquad
           C_1+4AB'+3wF'-2wC_1'-2BA'=-1 ,
$$
其中 $\theta=w\,d/dw$。取第一式常数项及一次项，再取第二式常数项。令 $D=3B^2-2AB+wC_1,\ G=F-B^2/w$，得
$$
      B(0)=-b/2,\quad B'(0)=0,\quad
                           D(0)=-b^2/4,\quad D'(0)=-1 .       \tag{762}
$$
在 $L=Q+B/w$ 变量下，$U=wL^2+G$，$V$ 的奇次部分为 $wL^3+(D/w)L$。取行列式的二次项、常数项，
$$
 \begin{aligned}
    3w^2G' &=6B^2+3bB-w+(2\theta-3)D,\\
    w^2G'D &= B^4+bB^3-wB^2-bw^2B-w^3 .
 \end{aligned}
$$
于是
$$
 \boxed{
 \begin{aligned}
    0={}&(3-\theta)D^2-(6B^2+3bB-w)D\\
        &\quad+3(B^4+bB^3-wB^2-bw^2B-w^3).
 \end{aligned}}                                               \tag{762a}
$$

## G762b　两个次数都须取满

置 $N_0=m+1=(q+1)/2\ge2$。已知 $\deg D\le2N_0$。若 $\deg B<N_0$，则 $3w^2 G'$ 的次数为 $\deg F+1=2N_0$，故 $\deg D=2N_0$。但 (762a) 在 $4N_0$ 次只留 $(3-4N_0)([w^{2N_0}]D)^2$，矛盾。于是 $\deg B=N_0$。此时若 $\deg D<2N_0$，同一次数只剩 $3B^4$ 的最高项，仍然矛盾。

因此对 G660、G716 条件下的**每一个** $B_t=4$，均得到 (762) 与 (762a)，且次数为 $N_0,2N_0$。这一推论没有先设 $[F_{\rm field}:\mathbb C(U,H)]=2$。
