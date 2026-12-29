# 两条标记强制终式的一次系数

## G3274a　只取同一条权边

先在未伸缩的 $u=1/g$ 下计算，记 $N_2=[u^2]N\ne0$。终式代入 $s=T^p,\ g=T^{-2}\xi$。令 $H_*(\xi),K_*(\xi)$ 为 $U,V$ 在 $T^p,T^q$ 上的系数。由 [G3053](../local-fibres-20261227/baseglobal56.md) 有
$$
                 p H_* K_*'-q H_*' K_*=-p .
$$
由旋转及准确次数，写
$$
 \begin{aligned}
 H_*&=c_U N_2^p\,\xi^{pm}\mathcal D(\xi^{-p}),\\
 K_*&=c_V N_2^q\,\xi^{qm}\mathcal C(\xi^{-p}) .
 \end{aligned}
$$
两式中的 $\mathcal D,\mathcal C$ 常数项为一，次数分别为 $m,d$。首系数来自 [G3140](../projection-gap-20261228/rootcover57.md)，两次数由 $H_*(0)K_*'(0)=-1$ 及 $qm=pd+1$ 得到。此处没有要求开根多项式的终式只有一项。

对 $s^j g^a$，权等于 $pj-2a$。因此 $H_*$ 中的 $\xi^{pm-p}$ 只能来自 $j=3p-2$。按 G3272 的开根式，$[H^{3p-2}]F$ 为
$$
           c_U\big(pN^{p-1}D+\tbinom p2 N^{p-2}C^2\big).
$$
要取 $u^{2p-1}$ 项，第二个加数的次数至多 $2p-2$。因此 $\mathcal D'(0)=p D_1/N_2$。

## G3274b　两个终式必须同时满足

对上节首式作 [G3089](../projection-gap-20261228/endgap57.md) 的直接求导，得非零常数 $\gamma$ 使得
$$
      p\mathcal D\mathcal C'-q\mathcal D'\mathcal C
                        =\gamma z^{m+d-1},\qquad z=\xi^{-p}.
$$
在零处取值，并用 G3273 中伸缩不改变一次系数是否为零，得到
$$
       \boxed{\quad
         \mathcal C'(0)/q=\mathcal D'(0)/p=D_1/N_2\ne0 .
                      \quad}                                \tag{3274}
$$
此处最右端仍指未伸缩的系数。若 $u_{\rm old}=\rho u$，新系数为 $D_{1,\rm new}=\rho D_1$，且 $\rho^2 N_2=1$。联立时须连同这个比例恢复原式。单独对终式作 $z$ 的伸缩可以改变非零一次项，故非零性本身没有排除此族。
