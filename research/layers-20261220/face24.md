# 在每一层求首差多项式

## G436a　同一极阶的一组轴

从 G435 开始只加条件 $t=\infty$ 上全部 $e_i=2$。允许不同像，$t=0$ 的惯性不限。由 [G369c](../orbits-20261220/primitive21.md)，$f_i=1$ 且轴上环境光滑。按 [G419](../packets-20261220/simple23.md) 取互异极阶
$$
       r_1<\cdots<r_s,\qquad k_j=\#\{i:R_i=r_j\}.
$$
记
$$
 \begin{aligned}
  (P_0,Q_0)&=(1,0),\qquad D_j=r_j P_{j-1}-Q_{j-1},\\
  P_j&=P_{j-1}+k_jD_j,\qquad Q_j=Q_{j-1}+k_jr_jD_j,\\
  \phi&=\gcd(B,\Delta)=gb,\quad B=\phi Q_s,\quad\Delta=\phi P_s .
 \end{aligned}
$$
本层每轴有 $K_i=\phi D_j$。$P_j,Q_j$ 互素，$D_1=r_1$，$D_{j+1}-D_j=(r_{j+1}-r_j)P_j>0$。同一像只能在同一层。

固定第 $j$ 层。以下暂记
$$
 R=r_j,\quad D=D_j,\quad P=P_{j-1},\quad Q=Q_{j-1},
       \quad K=\phi D,\quad n=pK,\quad n'=qK.
$$
于是 $Q+D=RP$，$(P,D)=1$。取
$$
    t=\rho^{-R},\quad w=\rho z,\qquad
         dU\wedge dV=-R\,d\rho\wedge dz .
$$
本层每轴图为 $z=a_i+\rho v$，用 $b_i=a_i^R$ 并令 $H(z)=\prod_{R_i=R}(z^R-b_i)$。各 $b_i$ 互异，零只可能在 $R=1$。$H$ 没有重根。若 $Q>0$，则 $R>1$，所有 $b_i$ 非零。

## G436b　较小极阶留下的重根

关于 $\rho=0$ 的 Laurent 展开有
$$
 \begin{aligned}
      U&=c\,\rho^{-n} z^{p\phi Q} H(z)^n+\cdots,\\
      V&=c'\rho^{-n'}z^{q\phi Q} H(z)^{n'}+\cdots,
                           \qquad cc'\ne0 .                    \tag{436}
 \end{aligned}
$$
证明可对一般 $U-u$ 的全部一次因子计数。较小极阶的组在 $z$ 中趋零，共计 $p\phi Q$ 个。较大极阶的组给非零常数首系数，因为 $w$ 的根在 $\rho$ 中首阶为 $R/R_i<1$，低于自由项 $\rho z$。本层各旋转给 $H^n$。关于 $\rho$ 的总极阶除以 $p$ 为
$$
   R\Delta-\phi Q_j-R\phi\sum_{\ell>j} k_\ell D_\ell
         =\phi (R P_j-Q_j)=\phi D.
$$
对另一目标用相同轴的参数次数 $qK_i$ 及 $w$ 首系数，得到第二式。

对 $U$ 的任一负幂 $\rho^{-a}$，其系数在每个 $H$ 根处至少消失 $a$ 阶。确实换成 $z=a_i+\rho v$ 后必须正则，固定 $v$ 次数时不同 Laurent 次数不相消。旋转后也成立。故负幂部分是 $H/\rho$ 的多项式，系数为 $z$ 的多项式。$V$ 同理。对较小极阶形成的 $z=0$ 重根，此处没有断言同样的整除。

## G436c　在非零点及本层的单根上反演

置 $U=\xi^{-n}$，$z=y^D$。这里 $y$ 只是开根参数。选定 $\gamma^n=c$，则有唯一解
$$
          \rho=\xi\,y^Q H(y^D) E(\xi,y),\qquad E(0,y)=\gamma .
                                                               \tag{436a}
$$
当 $Q>0$ 时先限于 $y\ne0$，$Q=0$ 时允许全平面。把上式代入 $U$ 后乘 $\xi^n$。上节的整除使每项都正则，常项为 $c E^{-n}$。因此解由隐函数定理给出，任一固定紧集上对足够小的 $|\xi|$ 一致成立。可由以 $\gamma$ 为中心的同一小根圆选出该根。代入 $V$ 也逐项可消去 $H$ 的分母，得到
$$
        V=\sum_{a\ge -n'} A_a(y)\xi^a,\qquad
        \left.\partial_y V\right|_\xi=
            \frac{RD}{n}\,y^{D-1}\xi^{n+1}\partial_\xi\rho .
                                                               \tag{436b}
$$
导数式先在 $H\ne0$ 处用外积，再由解析延拓得到。$H$ 的根上，$v=(z-a_i)/\rho$ 中公共因子消去，余项在固定非零小 $\xi$ 时正则。$Q=0$ 且 $a_i=0$ 时 $R=D=1$，也能直接消去。因此这些值确实是极轴上的点。

## G436d　精确的幂次

由 (436b)，当 $a\le n$ 时 $A_a$ 为常数。令 $\zeta=y^R$。在 $a=n+1$ 处，$A_{n+1}(y)=I_j(\zeta)$，其中
$$
     \boxed{\quad
       I_j'(\zeta)=\frac{D\gamma}{n}\,
              \zeta^{P-1}\prod_{R_i=R}(\zeta^D-b_i),
              \qquad \deg I_j=P_j .\quad}                     \tag{436c}
$$
因为 $Q+D=RP$，对 $y$ 积分的各非恒定指数均为 $R(P+aD)$。即使 $Q>0$ 时反演尚未在零点延拓，首差系数已是多项式。

令 $\epsilon^{RD}=1$。同时作
$$
     y\longmapsto\epsilon y,\qquad
     \xi\longmapsto\epsilon^{-RP}\xi,\qquad
     \rho\longmapsto\epsilon^{-D}\rho .
$$
$t,w,U$ 不变，(436a) 的首根相符，由唯一性，$V$ 也相同。因而
$$
        I_j(\epsilon^R\zeta)=\epsilon^{RP} I_j(\zeta).
$$
当 $D>1$ 时，$I_j(0)=0$，因为 $(P,D)=1$。特别 $j>1$ 时中央重根的临界值必为零。$D=1$ 时不去掉任意常数。若 $P=1$，导数中没有强制的中央重根，$R=1$ 时零点仍可能来自一个 $b_i=0$。
