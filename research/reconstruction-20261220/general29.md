# 不要求右端是完全幂的反向构造

## G608a　独立假设

下面给出 G573–575 的另一种证明，并把它推广到任意多个不同的根。它不使用 G593–607 的任何分类结论。重新取字母
$$
    D\in\mathbb C[z],\qquad P\in\mathbb C[s],\quad
    D(0)\ne0,\quad P(0)=0,\quad
           \deg D,\deg P\ge1,\quad b=-D(0)P'(0).
$$
对两个独立变量 $w,Q$ 置
$$
        f=wQ^2-bQ,\qquad S=QD(f),\qquad
        J_D(w,Q)=\frac{D(f-P(S))}{D(f)} .                    \tag{608}
$$
$P(S)$ 含因子 $D(f)$，所以 $J_D$ 为多项式。设在 $w,Q$ 上有两个多项式 $U,V$ 满足
$$
                        U_w V_Q-U_Q V_w=J_D .
$$
下面先给出不用限定 $U$ 次数的附加检验，随后证明对二次首坐标这个检验自动成立。

## G608b　换成两个有理坐标

在原平面作下列代入
$$
 \begin{gathered}
      z=x^2y,\qquad S=xD(z),\qquad f=z+P(S),\\
      T=D(f)/D(z),\qquad Q=x/T,\qquad w=(f+bQ)/Q^2 .
 \end{gathered}                                                \tag{608a}
$$
$T$ 是多项式，且模 $x$ 等于一。$f\equiv -bx\bmod x^2$，所以 $w=T(fT+bx)/x^2$ 也是多项式。变换有有理逆，由 (608) 得 $S,f$，再得 $z=f-P(S),\ x=S/D(z),\ y=z/x^2$。微分给
$$
     dx\wedge dy=\frac{D(z)}{S^2}dS\wedge dz,\qquad
     dw\wedge dQ=-\frac{D(f)}{S^2}dS\wedge dz .
$$
所以 $dU\wedge d(-V)=dx\wedge dy$ 在函数域成立。

对任意 $H\in\mathbb C[w,Q]$ 计算有限展开
$$
         H((f+bQ)/Q^2,Q)=\sum_j h_j(f)Q^j .
$$
代入 (608a) 后为平面多项式，当且仅当
$$
                      D(f)^j\mid h_j(f)\qquad(j>0).            \tag{608b}
$$
充分性是因为此条件给出 $H\in\mathbb C[f,S,S^{-1}]$，而在原平面上，$H$ 的分母只可能来自 $T$。因 $T\equiv1\bmod x$，且 $T$ 在任意 $D(z)=0$ 分量的一般点为单位，故 $T,S$ 互素。最后一点需要检查。在 $z=c$、$D(c)=0$ 沿线取极限，若为重根则 $P(S)$ 至少二阶，$T$ 剩余为一。若为单根，则 $T$ 剩余为 $1+P'(0)xD'(c)$，并非恒零。

反过来，在 $f=c$、$S$ 超越处有 $z=c-P(S)$，$D(z)$ 非零，故逆代入 $x,y$ 均有限。于是每个 $D$ 的根处都不容有极点。由于 $Q=S/D(f)$，各 $j$ 给不同的 $S$ 幂，得到逐项整除。

## G608c　让 $x$ 趋于无穷

若 $U,V$ 均满足 (608b)，上面已给出平面 Keller 对。任选 $D$ 的根 $c$，令 $z\to c$，固定一般 $S\ne0$，使 $D(c+P(S))\ne0$。则 $|x|\to\infty$，而 $Q$ 趋于非零有限值，$w$ 有限，故 $U,V$ 均有有限极限。这个映射没有多项式逆。所得依然是充分条件，须先找到满足行列式及整除要求的实际多项式。
