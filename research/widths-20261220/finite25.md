# 首系数每个低重根处的局部限制

## G464a　只取一组趋向有限横坐标的根

取 [G247](../rulings-20261219/rectangle18.md) 的原矩形。设 $[y^{pB}]U$ 在 $x=c$ 的零阶为 $p A_c$，其中 $0<A_c<B$。由两首系数成比例幂，$[y^{qB}]V$ 的相应阶为 $q A_c$。不取商，写
$$
      t=y,\qquad w=-(x-c)y,\qquad
                dU\wedge dV=dt/t\wedge dw .
$$
记 $J_c$ 为 $y$ 有极点、$x\to c$ 的边界轴集合。写
$$
  s_i=-\operatorname{ord}_{D_i}y,\quad
  r_i=\operatorname{ord}_{D_i}(x-c),\quad L_i=f_i K_i .
$$
沿用 [G248c–d](../rulings-20261219/orders18.md) 及 G364 的一般轴图有
$$
   A_c=\sum_{i\in J_c} s_i L_i,\qquad
    1\le r_i-s_i\le e_i-1,\qquad
         t=\rho_i^{-s_i},\quad
         w=P_i(\rho_i)+\rho_i^{e_i}v_i .
$$
其中 $P_i$ 有非零项，最低次为 $r_i-s_i$。特别 $e_i\ge2$。这些图在 $t$ 外端给定 $U$ 的 $p A_c$ 个实际根。它们只占总根数的一部分。

固定有界的 $w$，令 $t\to\infty$。由 G248c 所用的第一次权变化检验，在权 $(x-c,y)=(-1,1)$ 时，极阶为 $p(B-A_c)$。若此尺度有新的项，首式对 $w$ 的次数仍为 $p A_c$，最高项的系数非零。上述 $p A_c$ 个根都趋于零，故首式只能是该单项。也可在小圆上直接用辐角原理，确认没有其他根进入。对 $V$ 同理。于是
$$
       U\sim c_1 t^{p(B-A_c)}w^{pA_c},\qquad
       V\sim c_2 t^{q(B-A_c)}w^{qA_c}
                                                               \tag{464}
$$
对固定非零 $w$ 成立。未将次数 $p A_c$ 当作 $U$ 对 $w$ 的全局次数。

## G464b　逐段应用分裂条件

在 (464) 的零根内估计各后继。跟随该组在更细尺度取 $w$ 时，组外的根都不趋零，对各因子的阶贡献与任选固定非零 $w$ 时相同。由 (464) 及每个末组的一般根数，G446 的证明给初始
$$
                        (m,J)=(A_c,B-A_c)
$$
的同类树。两目标对 $w$ 的实际次数很大，不影响后续直接代换得到的首式、外积和 G450 的反演。末端仍由 $G_i=\gcd(s_i,\operatorname{supp}P_i)$ 取稳定子，$m_i=G_i L_i,\ J_i=e_i L_i$，$G_i$ 与 $e_i$ 互素。故 G463b 和 $e_i\ge2$ 给出
$$
                    \boxed{\qquad B-A_c\nmid B .\qquad}      \tag{464a}
$$
这里包括 $A_c=B-1$，以及 $A_c=B(1-1/h)$ 为整数的所有 $h\ge2$。不对 $A_c>B$ 使用反号的式子。若 $B-A_c>A_c$，整除本就不可能，(464a) 没有增加限制。

## G464c　对根的乘积公式的再核对

在 $x=c$ 的原仿射直线上，记两个限制次数为 $p B_c,q B_c$。由 G248d，$T_c=B_c+\sum r_i L_i=B$，从而
$$
              B-A_c=B_c+\sum_{i\in J_c}(r_i-s_i)L_i .
$$
同一个数可从 (464) 向 $w=0$ 移动得到。每个轴的 $s_i/G_i$ 个截断中心在此多给 $(r_i-s_i)/s_i$ 阶，每个末组有 $p G_i L_i$ 个根。总阶由 $p(B-A_c)$ 降到 $p B_c$。这一核对使用 $r_i-s_i<e_i$，若允许截断恒零，计算必须改用末端自由变量的实际值。
