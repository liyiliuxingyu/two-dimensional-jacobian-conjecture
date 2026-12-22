# 无穷轴两导数的结式

## G976a　多个底值的另一种约束

回到 [G905](../single-20261221/many35.md) 的假设。保留 $M=uh>1,\ u>1,\ B=k+1=cu,\ S=p+q$，重根终点使用 [G889](../single-20261221/rotation35.md) 的 $\mu=L/d,\ \delta=(c-\mu)/k$。令
$$
  N=qB,\quad N'=pB,\quad e=kh-1,\qquad
     D=M pq k\mu .
$$
$D$ 是所用中间域在目标域上的次数，因为每个高重底值恰有一个终点，按 G742 求和。$e$ 是唯一无穷轴的横向指数。下面的计算也可直接用这两个数的表达式，不用它们的几何意义。

在 (905a) 的同一坐标 $z$ 上，取
$$
        \Phi=F^{cq}U,\qquad \Psi=F^{cp}V
$$
首一。第二个目标也有 (905a) 的次数界。确实在有限底值的第一张分离图，两者的极阶为 $cq,cp$，各自首式次数已满。在无穷图 $z=t^h v$ 中，对不定 $v$，$U,V$ 均有界。乘入 $F$ 的幂后即得次数界。

## G976b　两张图

令 $s=1/t$，记 $\mathcal U(s,v),\mathcal V(s,v)$ 为 $U,V$ 在无穷图的表达，系数在 $s=0$ 正则，纵首系数均为单位。由 $J_{t,z}(U,V)=\kappa F^{-c}$ 得
$$
 J_{s,v}(\mathcal U,\mathcal V)
   =-\kappa s^{e-1}\big(s^M F(1/s)\big)^{-c}.                \tag{976}
$$
写 $P(v)=\mathcal U(0,v),Q(v)=\mathcal V(0,v)$。欲估计 $\gcd(P',Q')$ 的次数，先在有限底值计算 $\mathcal R(t)=\operatorname{Res}_z(\Phi_z,\Psi_z)$。它在 $F\ne0$ 时无零点，因雅可比非零且两导数首系数为非零常数。
