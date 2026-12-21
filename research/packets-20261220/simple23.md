# 二重极轴不必有共同像

## G419a　极阶和像的次数同时分层

假设 G416 的 $t=\infty$ 各轴全部有 $e_i=2$，未限制 $t=0$ 上的惯性。由 [G369c](../orbits-20261220/primitive21.md)，每个 $f_i=1$，轴上曲面光滑。由 [G366](../orbits-20261220/group21.md)，在 $t=\rho^{-R_i}$ 时开根图为
$$
                w=a_i\rho+\rho^2 v .
$$
稳定子阶为一，$R_i>1$ 时 $a_i\ne0$。对固定一般 $U=u$，此轴给 $R_i$ 个末组，各有 $pK_i$ 个根，旋转后的首项都纳入。不同轴同极阶的首系数在计入旋转后不能重合。若重合，两张整个开根平面图相同，零线就属于同一轴。两个不同末组的差阶按 $1/t$ 计恰为两极阶倒数的较小者。仅 $R_i=1$ 时容许零系数，规则仍成立。

对 $U-u$ 的全部一次因子，在第 $i$ 张图的一般 $v$ 处计阶，得
$$
              \Delta=\frac{K_i}{R_i}
                   +\sum_j\frac{R_j K_j}{\max(R_i,R_j)}.       \tag{419}
$$
这里 $j$ 遍历轴。首系数的极阶为 $p\Delta$，所在一个末组的各因子有阶 $2/R_i$，多于其余同极阶末组的 $1/R_i$，故多出首项 $K_i/R_i$。这个公式把 [G393b](../ramification-20261220/single22.md) 的比较推广到不同的本原参数次数。

按互异极阶 $r_1<\cdots<r_a$ 分层。由 (419)，同层 $K_i$ 相同，记为 $L_j$，本层有 $k_j$ 条轴。置
$$
      \phi=\Delta-\sum_j k_j L_j=L_1/r_1>0 .
$$
$\phi$ 是整数。记 $P_0=1,\ Q_0=0$，递推
$$
 \boxed{\begin{aligned}
       D_j&=r_j P_{j-1}-Q_{j-1},\\
       P_j&=P_{j-1}+k_jD_j,\qquad
       Q_j=Q_{j-1}+k_j r_j D_j .
 \end{aligned}}                                               \tag{419a}
$$
则
$$
       L_j=\phi D_j,\quad D_1=r_1,\quad
       D_{j+1}-D_j=(r_{j+1}-r_j)P_j>0,\quad
       \Delta=\phi P_a,\qquad B=\phi Q_a .
$$
事实上将 (419) 乘以 $r_j$，移去所有层计入的 $r_j\sum k_i L_i$，得到 $L_j=r_j\phi+\sum_{i<j} k_i(r_j-r_i)L_i$。这就给出递推及各恒等式。故同像必在同层，属同一层并不保证同像。只有一条像时 $a=1$，$P_a=1+k_1r_1,\ Q_a=k_1r_1^2$。

## G419b　递推保持互素

从 $(P_{j-1},Q_{j-1})$ 到 $(P_j,Q_j)$ 的矩阵为
$$
          \begin{pmatrix}
             1+k_j r_j & -k_j\\
             k_j r_j^2 & 1-k_j r_j
          \end{pmatrix} .
$$
行列式一。因此 $(P_j,Q_j)=1$，这里圆括号指最大公因数。由 G416–418，
$$
      \boxed{\quad
       \phi=\gcd(\Delta,B),\quad g=\phi/b,\qquad
       m=gP_a,\quad h=gQ_a,\quad n_i=gD_j\quad(R_i=r_j).
             \quad}                                           \tag{419b}
$$
特别 $g$ 是正整数。这一点也可由 (418a) 直接看出，因为 $m-\sum_i n_i=\phi/b$ 为整数。由 G416b 又有 $gQ_a\mid l$、$H^->H$。在原平面上 $B_{c_0}<B/l\le b$，故 $b\ge2$。

## G419c　圆盘性

G418 的 $S_a$ 以细截断为下标，为避免和本章层数 $a$ 混淆，以下改记 $S_\psi$。其边界圈数为 $g$。由 (418a) 与 (419b)，
$$
                   \chi(S_\psi)=m-\sum_i n_i=g .
$$
若有 $c$ 个连通部分，总亏格为 $u$，则 $\chi=2c-2u-g$，且 $c\le g$。所以 $c=g,\ u=0$。每部分恰有一圈边界，都是闭圆盘。G418b 截出的每个圆盘对目标小盘均为 $P_a$ 次分歧覆盖。原来的每个圆盘对 $t$ 外盘均为 $Q_a$ 次覆盖。未把两个不同的边界同时作为两个投影的等模线。
