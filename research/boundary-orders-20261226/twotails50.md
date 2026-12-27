# 对合给出的两套首项

## G2198a　可能不整的一个系数

$d=1$ 时令 $\delta=1,\ \theta=0$。$d=2$ 时选 $\delta\ne0,\theta=\delta h$，使 $\min(v(\delta),v(\theta))=0$。置
$$
      Q=(t-a)(t+b)+c,\quad G=x^2-c,\qquad
      P=\begin{cases}1,&d=1,\\ \delta Q+\theta x,&d=2.\end{cases}
$$
于是由 G2196b，
$$
                 \mathcal H(t)=G P Q^m/x^N
                                =\delta(F(t)-F(t')).        \tag{2198}
$$
$G,Q,P,x$ 都是整系数本原多项式，此处本原表示至少一个系数是单位。若 $\delta$ 不是单位，模极大理想后 $P$ 仍有一次项。由于 $x$ 首一，$\mathcal H$ 在无穷点的展开系数都整。

保留 $\delta F(t)$ 的最高 $d+1$ 项，写作 $t^m R_1(t)$，其中 $R_1$ 次数 $d$。由 (2198)，$R_1$ 的系数整。它也是本原的，因为首项系数为 $\delta$，且在 $d=2$ 时次项系数为
$$
                 \delta\big((N-1)b-a\big)+\theta .
$$

## G2198b　每个较低项都含一个 $c$

在 $Y=\infty$ 取 $x'=c/x$ 的小解，则 $x'=c/(Y-B-x')$。逐次比较 $Y^{-1}$ 的系数，得 $x'\in cY^{-1}\mathcal O[[Y^{-1}]]$，其中 $\mathcal O$ 是赋值环。由 (2196) 在 $t'=a+x'$ 处的式子，
$$
     \delta F_<(Y/\rho)=\delta F(a+x')-\delta U(a+x')Y^m .
$$
右边第一项无正幂，第二项的所有系数都在 $c\mathcal O$ 中，因 $\delta D=\delta B+\theta$ 在需要时整。故对 $1\le i<m$，
$$
            v([t^i]\delta F(t))\ge L_c+iw .                 \tag{2198a}
$$
结合 (2198)，这也是 $\mathcal H$ 在同样正幂上的系数下界。保留 $L_c$ 很重要，因为还未知 $c$ 可以有多小。
