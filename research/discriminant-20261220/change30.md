# 从一条柱面换到另一条

## G615a　同时补回全部极轴

在 (614a) 中取
$$
    z=x^2y,\qquad D(z)=\prod_i(z-\alpha_i)^{l_i},\qquad
                     S=xD(z) .                              \tag{615}
$$
$z,S$ 在 $\mathcal Z$ 上均正则，因为 $z-\alpha_i$ 在第 $i$ 张图为 $\xi v$，恰好抵消 $x$ 的极点。$D(0)\ne0$。记 $C_0$ 为 $x=0$ 的平面直线，在 $\mathcal Z$ 中已闭。取 $u=1/x$，则
$$
          \mathcal Z\setminus C_0\simeq
             \operatorname{Spec}\mathbb C[u,S,z]/(uS-D(z)).   \tag{615a}
$$
三个函数正则，满足关系，倒置 $u$ 后给同构。$u=0$ 时每条轴有不同的 $\alpha_i$，各自的 $S$ 非常值，故像为整条直线。右边为不可约超曲面，只有有限个可能奇点，故正规。上述态射满、拟有限且双有理，Zariski 主定理给同构。特别 $S$ 在每条轴上是一次坐标。

因 $S$ 在 $C_0$ 上为零，倒置 $S$ 得 $\mathbb C[S,S^{-1},z]$。$S=0$ 的其他分量为 $x^2y=\alpha_i$ 的闭包，每条在 (615a) 中补上一点，成为重数 $l_i$ 的仿射直线。$C_0$ 的重数为一。在函数域中
$$
               \omega=dx\wedge dy=\frac{D(z)}{S^2}dS\wedge dz .
$$

## G615b　用一条极轴恢复一条节点线

记 $F_i(w,Y)$ 为 $D_i$ 在 $w\ne0$ 上的首一方程，关于 $Y$ 次数为 $g$。有
$$
      P_i=\frac{1}{w^r F_i(w,Y)},\qquad
                \operatorname{div}_{\mathcal Z}P_i=E_i-D_i .  \tag{615b}
$$
倒置 $w$ 后已知。沿 $E'$ 一般点，混合型中 $F_i$ 有 $r$ 个根以 $2\zeta/w$ 起始，其余有界。奇重型中有 $2r$ 个根以非零常数乘 $w^{-1/2}$ 起始，其余有界。故 $F_i$ 在该处的阶为 $-r$。

沿 $E_c$ 用 [G597](../reconstruction-20261220/individual29.md) 的一般测试支。混合型的 $w$ 阶为 $-(g-r)+t_{ic}/l_c$，奇重型为 $-g/2+t_{ic}/(2l_c)$，因同号中心有 $t_{ic}$ 个根。分别乘 $k_c$，再加 $w^r$ 的阶，用 $g=2r+n_0,\ t_{ic}=l_c n_0-\mathbf1_{i=c}$，均得 $-\mathbf1_{i=c}$。这证明了 (615b)。

删轴后，$P_i$ 是平面上的不可约多项式。确实在该平面上没有极点，零除子为一条重一曲线。下文允许给 $P_i$ 乘非零常数。由 [G551a](../vertical-20261220/plane28.md)，$T\propto\prod_i P_i^{l_i}$。平面上 $w$ 分解为 $T^\nu$ 乘 $E'$ 的重一方程，略去常数。
