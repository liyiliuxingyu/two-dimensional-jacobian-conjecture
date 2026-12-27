# 保留第一条边损失的改进

## G501a　极根的速度强于分母界

在高重根 $\xi$ 写 $\Delta=A_\xi-B>0$，$C=\deg_y U(\xi,y)/q\ge1$。若有极根，实际上
$$
                    \frac1{d_\nu}<1+\frac{\Delta}{C} .
                                                               \tag{501}
$$
按 [G414](../packets-20261220/defect23.md) 取 $E=E_U/q=E_V/p$，采用本卷分量顺序。设 $d=d_\nu$，在 $d$ 右边第一小段上的斜率为 $-\mu$。在常数中心 $\xi$ 对应的首式中，指定非零首根的重数为 $q\mu$。若 $d=K/R$ 既约，该根旋转出 $R$ 个同重根，跨度至少 $q\mu R$。首面上 $x-\xi$ 的指数跨度乘 $K/R$ 等于 $y$ 的指数跨度，而 $y$ 指数从 $qC$ 到 $qB$ 之间，故 $K\mu\le B-C$。特别 $\mu\ge1$。

由凸性和首顶点，
$$
  B-A_\xi d \ \le E(d)
       \le \lambda+\mu(d_*-d)
       \le (B-C)(1-d)-\big((p+q)(B-C)-1\big)\lambda .
$$
末项严格扣去正数。这给 $C<(\Delta+C)d$。把 $E(d)\ge C$ 也代入，得 $B>2C$，与 G414b 一致。以上只给极根的改进，不将其用于有限根。

## G501b　替换极阶表

对高重根和 $0\le j\le k$，令
$$
\begin{aligned}
 D^{\rm fin}_{h,\xi}&=\max(0,(h-1)A_\xi),\\
 D^{\rm pole}_{h,j,\xi}
   &=\max\left(0,h-1+
             \left\lceil (h+\theta_j)\Delta/C\right\rceil\right).
\end{aligned}
$$
若该处没有极根，把第二项设为零。则 G499c、G500b 中的高重根上界可以换成
$$
               \widehat d_{h,j,\xi}
                 =\max(D^{\rm fin}_{h,\xi},D^{\rm pole}_{h,j,\xi}).
                                                               \tag{501a}
$$
确实极根只在 $h+\theta_j>0$ 时可能贡献，此时 $L<(h+\theta_j)/d-\theta_j<h+(h+\theta_j)\Delta/C$。有限根用 G499b。每项仍随 $j$ 不增。因为 $1+\Delta/C\le A_\xi$，这不放宽原界。

特别在第零行，若对全部有极根的 $\xi$ 都有
$$
                 \big(p-(j+1)q\big)\Delta\le (p+q)C ,
$$
则 $M_{0,j}=0$，从而 $\deg_y F_j<b$。第一行也没有有限根干扰，允许的极阶至多 $\lceil(1+\theta_j)\Delta/C\rceil$。在更低的行不能只取极根公式。
