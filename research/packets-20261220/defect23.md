# 降重时精确失去的宽度

## G414a　逐端的余项

沿用 G413，以 $r=-\operatorname{ord} y,\ k=\operatorname{ord}(x-c),\ \beta=-\operatorname{ord} V$ 记该端的整数阶。写
$$
   \theta=\beta/q,\qquad Z_*=r-k-S\theta=r(d_*-d_0)>0,\qquad
   E=E_U/p=E_V/q \quad (0\le d\le d_*).
$$
令 $W=rE(d_0)$，设 $-\mu$ 为 $E$ 在 $d_0$ 的右斜率。若内部斜率在 $d_j$ 从 $-m_j^-$ 变成 $-m_j^+$，定义
$$
        L_*=\sum_{d_0<d_j<d_*}(m_j^--m_j^+)r(d_*-d_j).
$$
则
$$
       \boxed{\quad W=\theta+\mu Z_*-L_*,\qquad
          W\ge\max(Cr,Br-A_c k),\qquad 0<\mu\le B-C.\quad}      \tag{414}
$$
首式将连续折线逐段求和，再用 $r E(d_*)=\theta$。上包络凸，故每次真正降重均使 $L_*$ 严格增加一项。下界在 $c$ 中心用直线及首顶点两项即可，$d=d_0$ 处常数平移不影响最高阶。

为证重数界，以 $(K,R)$ 写 $d_0=K/R$ 最简。按 $x-c,y$ 的指数，$U$ 的该首面由一单项式乘 $(x-c)^R y^K$ 的多项式组成。改用 $x-c$ 的非零首根或 $y$ 的非零首根，二者在相应点均无分歧，所得重数相同。G413 的右斜率给这个重数为 $p\mu$，而 $y$ 的最高次数至多 $pB$，最低次数至少 $pC$。计入 $K$ 个非零旋转根后，得到更细的 $K\mu\le B-C$。末段斜率为 $-m_0<0$，所以 $\mu>0$。

## G414b　两项开销同时保留

设 $\Delta_c=A_c-B$，记
$$
   D_*=(B-C-\mu)Z_*+L_*\ge0 .
$$
由 (414) 得
$$
 \begin{aligned}
     (B-2C)Z_* &\ge Ck+(SC-1)\theta+D_*,\\
      \Delta_c k &\ge (SB-1)\theta+CZ_*+D_*.
 \end{aligned}                                                 \tag{414a}
$$
第一式说明 $B>2C$。消去 $Z_*$ 得到
$$
  \big(\Delta_c(B-2C)-C^2\big)k
     \ \ge\ (B-C)\big((S(B-C)-1)\theta+D_*\big).              \tag{414b}
$$
所以 [G250b](../rulings-20261219/cost18.md) 中的三条不等式可以直接从一般纤维得到。按根求和仍可保留 $\sum D_*$，对 $M_c$ 给出
$$
   (S(B-C)-1) M_c
     \le \frac{pq\big(\Delta_c(B-2C)-C^2\big)(B-T_c)}{B-C}
         -q\sum_*D_* .
$$
这里用 $\sum k=p(B-T_c)$ 与 $\sum q\theta=M_c$，下章重新核对。此处的星号遍历端，并非终点共轭类。

## G414c　何时余项为零

一个端若 $D_*=0$，则 $\mu=B-C$，没有任何内部降重，且 $K=1$。按 [G251](../rulings-20261219/edges18.md) 记该边的首多项式为 $H$，首尾高度为 $D,L$。因 $\mu\le D-L\le B-C$，有 $D=B,\ L=C$，且仅有一个非零根。尾顶点的第一坐标 $a'$ 满足 $RC-a'\ge RC$，故为零。于是
$$
     A_c=R(B-C),\qquad
     l=\frac{B(R-1)}{RC},\qquad R\mid B .
$$
最后一个整除来自 $l$ 整及 $(R,R-1)=1$。由下章的一个终点贡献公式，单是这一个共轭类便占用 $B-C$ 单位的 $B-T_c$。因 $T_c\ge C$，必有 $T_c=C$，该处没有补轴，也没有其他终点。这个极端情形尚须另查，不能在一般上界中一律扣掉严格正数。
