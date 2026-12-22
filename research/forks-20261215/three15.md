# 三条水平末线的三阶检验

## G204j　两组截面与有限中心

在 G204h–i 的假设下取 $n=1,b_R=2$。沿用其 $a,b,c,\ldots$ 作展开系数。平移 $Y$ 使 $t_2=0$，因为 $G$ 增加常数倍的 $u^2q$，不改变 $T$ 的一次及二次系数。置 $\theta=(\beta-r)/2$，令 $\sigma$ 为 $0,-1$ 中 $B$ 不与 $A,C$ 同点的底值，$\tau=-1-\sigma$。在 $\tau$ 三者同点。设 $\Delta_+,\Delta_-$ 对应 $B,C$，则
$$
 \begin{aligned}
 h_A&=t^2+\theta t+x,&
 h_B&=t^2+(\theta+\Delta_+)t+y,\\
 h_C&=-t^2+(-\theta+\Delta_-)t+x,&
 y&=x+(1+\sigma)\Delta_+ .
 \end{aligned}
$$
由于 $A$ 在 $T_1$ 上经过 $B$ 方向的两次中心，其一次系数为 $\theta$。$h_A-h_C$ 及 $h_B-h_C$ 的根分别为 $0,-1$ 以及 $\tau,\alpha$，故
$$
 \begin{aligned}
 h_A-h_C&=2t(t+1),& h_B-h_C&=2(t-\alpha)(t-\tau),\\
 \Delta_-&=2\theta-2,& \Delta_+&=-2(\alpha-\sigma).
 \end{aligned}
$$
代两侧的 $p_1(\epsilon)$ 条件，有 $c=\gamma-2\theta+\Delta_+-\Delta_-$，$h=\Delta_++\Delta_-$。

对 $v\in\{0,-1,\alpha\}$，令 $b_1=h_B(v)$，$b_2$ 为同根上另一中心的位置，允许两位置相同。另一中心若无限近则为根与初次例外之交。三根上的两次吹起均产生非极线，故
$$
 \begin{aligned}
 T(v,U)&=(v-\beta)(U-b_1)(U-b_2),\\
 b_1+b_2&=-L/(v-\beta).
 \end{aligned}
$$
在 $v=0,-1$，$P(v,U)$ 同样被这两个一次因子之积整除。在 $v=\alpha$，
$$
 (U-h_A(v))P(v,U)+k_Av^2(v+1)^2
       =(v-\gamma)(U-b_1)^2(U-b_2)^2.                     \tag{204j}
$$
确实，$0,-1$ 处每个水平分式的留数至少有一重零，沿吹起的新线无极。$\alpha$ 处对 $B,C$ 同理，$h_A(\alpha)$ 则避开两个中心。把 $A$ 的分式并入 $P/D_X$ 便得到 (204j) 左侧的分子。消去竖直极阶一、二分别要求在每个中心至少一、二重。若两中心无限近，第二例外对 $t-v,U-b_1$ 的权为 $2,1$，因此限制多项式所需重数加倍。这里并未把一条水平分式视为在其截面上正则，仅用到新线一般点的赋值。

在 $\sigma$ 处 $b_2=h_C(\sigma)$。在 $\alpha$ 处比较 (204j) 的三次系数。依次给出
$$
 \begin{aligned}
 2x&=-L/(\sigma-\beta)-\sigma(\Delta_++\Delta_-)
                                  -(1+\sigma)\Delta_+,\\
 b&=(\alpha-\gamma)(h_A(\alpha)+2L/(\alpha-\beta))-a\alpha .
 \end{aligned}
$$
代回 G204i 的一次临界条件，即 $[u](u^{-4}W(u,u^2a/2))=0$，关于 $L$ 的系数为非零常数，见[精确脚本](three15.py)。故只余 $\theta$。

## G204k　两端二次项与临界值

在 $T_1$ 的方向 $\epsilon$ 上，取 $V=\epsilon+uw$，记 $x_\epsilon=\epsilon\theta$，$q_+=y,q_-=x$。沿第二次中心 $w=x_\epsilon+u w'$ 的新线，$u^2X$ 至少二阶。首式在 $x_\epsilon$ 已有重根，故只须看下一式在 $w=x_\epsilon$ 的值，得到
$$
 \begin{aligned}
 0={}&3\epsilon\theta^2+x_\epsilon(c-3\gamma)+a+\epsilon d+k\\
     &+2q_\epsilon-2\Delta_\epsilon(2-3\alpha)
                                  +\epsilon\Delta_{-\epsilon}^2 .
 \end{aligned}
$$
具体地，多项式项为 $F/(up)$。其中除以 $p$ 的一次修正为 $-2\Delta_\epsilon(1-2\alpha)$。本侧水平分式在 $u^2X$ 中为
$$
     \frac{2\Delta_\epsilon^2 q}{w-x_\epsilon-\Delta_\epsilon-u q_\epsilon},
$$
一次项贡献 $2q_\epsilon-2\Delta_\epsilon(1-\alpha)$。对侧贡献 $\epsilon\Delta_{-\epsilon}^2$。对于 $A$ 的极项，即使取正向且 $w=\theta+u w'$，$U-h_A=w'-x$ 在一般点仍为单位，故只贡献二阶以上。两方向相减求 $d$。

记 $S_v=b_1+b_2$，$B_v=b_1b_2$。由 (204j) 和另两处的三次式整除，
$$
 \begin{aligned}
 [U]P(v,U)&=(v-\gamma)B_v-S_v\big(av+b+(v-\gamma)S_v\big)
                             &&(v=0,-1),\\
 [U]P(\alpha,U)&=(\alpha-\gamma)
                 \big((h_A(\alpha)-S_\alpha)^2+2B_\alpha\big).
 \end{aligned}
$$
故由三点插值，$[U]P(t,U)+t^5-ct^4-dt^3$ 的二次项为 $e$，$T(t,0)+t^5-rt^4$ 的二次项为 $m$。这两个被插值式次数都至多二。

写 $u^{-4}W(u,u^2 Z)=\sum J_i(Z)u^i$。至第三层只需上述系数。具体地，取 $F,G,p,q$ 中的单项式 $u^iV^j,u^kV^l,u^r,u^s$，在系数之积外还有因子
$$
 \big((3-i+r)l-(2-k+s)j\big) Z^{5-j-l}
 u^{i+k+r+s+2(5-j-l)-4}.
$$
水平分式在 $pu^3X$ 中属于 $u^2 V^{-1}\mathbb C[[u,V^{-1}]]$，只能从第六层起贡献。记 $\lambda=a/2$，$J_0=2(Z-\lambda)^2$。由 G204b 本案 $\delta=17$。取 $u=\rho^2$，$z$ 的首奇指数三十五，故 $Z=z/u^2$ 的两根之差平方被 $u^{31}$ 整除。除以 $u^4$ 后仍为单位乘两线性因子，临界值至少三十一阶，理由见 G204f。临界点首两项为 $\lambda-uJ_1'(\lambda)/4$，足以计算到三阶。下列两式均在 $\lambda$ 取值，
$$
 \begin{aligned}
    J_2-(J_1')^2/8&=0,\\
    J_3-J_1'J_2'/4+[Z^2]J_1\cdot(J_1')^2/16&=0 .
 \end{aligned}
$$
其中 $J_1$ 为二次以下。程序在 $\mathbb Q(\sqrt{-2},\sqrt{-6})$ 取 $s=\sqrt{-2}/4,\lambda=3\sqrt{-6}/8$。两平方类独立，四种符号由域自同构覆盖。对每个 $\sigma$ 两式左侧为 $\theta$ 的二次与三次式，首一最大公因式均为一。在前述几何条件下排除 $b_R=2$ 的三水平情形。本章不排除 $b_R=3,4$。
