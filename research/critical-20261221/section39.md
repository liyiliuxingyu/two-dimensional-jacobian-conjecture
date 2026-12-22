# 低次多项式截面全部排除

## G1192a　对比两个表达式

用 $H^u=F'L+\sigma F$ 在 (1189a) 和 (1190) 中消去同一项。由 (1191) 可除以 $2/\nu-R$。$u\ge3$ 时直接得到 $LHH'$ 是 $H^2$ 的常数倍，与 G1187b 矛盾。

$u=2$ 时要多保留两项。先用 $H^2=F'L+\sigma F$ 改写 $H^2$，得到对一个至多一次的多项式 $B_3$ 和常数 $\xi$ 有
$$
 \begin{aligned}
       LHH'&=B_3 F'+\xi F,\\
       L^2 HH'&=B_3 H^2+(\xi L-\sigma B_3)F .                 \tag{1192}
 \end{aligned}
$$
由于 $H(b)\ne0$，$H$ 与 $F$ 互素。若 $\deg H\ge2$，第二式给 $H\mid \xi L-\sigma B_3$，后者只得为零。若 $\deg H\le1$，第二式中左侧与 $B_3H^2$ 次数均至多三，而 $M=2h\ge4$，同样得到零。

## G1192b　对数导数的极点

现在 $L^2 H'=B_3H$。若 $H$ 有根，则其每一根都必须是 $L$ 的根，因为对非零多项式在一根处求导恰降一阶。故 $H$ 是常数或一次式 $L$ 的常数倍幂，均使 $LH'$ 为 $H$ 的常数倍，与 G1187b 矛盾。综上
$$
 \boxed{\quad M>2\ \Longrightarrow\
       \nexists H\in\mathbb C[t],\ \deg H\le h,\
                               H(b)=\beta_b\quad(b\in\Gamma) .\quad}
                                                               \tag{1192a}
$$
这里全程采用 G905 的中心化和开根方程，不需要 $A=1$，也没有限制 $r,p,q$。在 $M=2$ 时两点可以一次插值，G1185 的唯一性步骤就已失效。
