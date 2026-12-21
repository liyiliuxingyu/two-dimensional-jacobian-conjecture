# 十五与六的二次曲面

## G285a　不需要预先挑选一个中心

在 G284c 情形，平移使十五重根为零，用 $\gamma\ne0$ 表示 $x^3y$ 的五重根。引入有理坐标
$$
     T=1/x,\qquad Z=x^2y,\qquad \theta=Z-\gamma T,\qquad
             R=h_2(\theta)/T .
                                                               \tag{285}
$$
此时 $dx\wedge dy=-dT\wedge d\theta$。$U,V$ 属于 $\mathbb C[T,T^{-1},\theta]$。由首边，按 $T,Z$ 总次取首面，两者分别是
$$
                T^{-3}Z(Z-\gamma T)^5
$$
的 $p,q$ 次幂乘常数。给 $T,\theta$ 权 $p,q$ 后，$U,V$ 的权次数恰为 $p,q$。

**证明权次数。** 在 $T\to\infty$ 时先代 $\theta=T^\rho z$，从 $\rho=1$ 向下。刚离开一时公共归一极阶 $E=5\rho-2$，首式是 $z^5$ 的相应幂乘常数，因为 $Z=\gamma T+\theta$。若此前没有换项，$SE=1+\rho$ 的位置为 $\rho=q/p$，此时 $E=1/p$，用 $5q-2p=1$。若更早换项，在换项点外积仍严格低于两首项的幂次和，首式仍是同一底 $H$ 的 $p,q$ 次幂乘常数，$\deg H=5$。此处必须有另一次数的项。若只有一个不同根，必是非零根，故相邻两次系数都出现，迫使 $\rho$ 为整数，矛盾。

若有多个根，以 $f$ 为 $\rho$ 的分母，令 $T=w^f$。外积系数是非零常数乘 $w^{f(1+\rho)-1}$。按 G247a 的微分方程和 G256a 的旋转平均，
$$
        l=\frac{5(1+\rho)}{5\rho-2}\in\mathbb Z,\qquad
                      f\mid l-1,\qquad 5\nmid l .
$$
最后一条也可直接看出。若五整除 $l$，减去齐次解 $H^{l/5}$ 的倍数就会得到次数小于 $l$ 的多项式解，与至少两个根矛盾。可是 $5(l-1)\rho=2l+5$，左侧为五的倍数，矛盾。因此到达 $q/p$ 之前无换项，权次数由连续性得到。

## G285b　在曲面 $TR=h_2(\theta)$ 上正则

把含负 $T$ 次的项也一起用 $\theta^2=\sigma\theta-\pi+TR$ 反复约去，唯一写成
$$
        A(T,R)+\theta B(T,R),\qquad
              A,B\in\mathbb C[T,T^{-1},R].
$$
唯一性也可由关于 $\theta$ 的最高次数一偶一奇看出。实际上 $U,V$ 的两系数都无 $T$ 的负幂。取一般常数 $R$，在 $T\to0$ 时解 $h_2(\theta)=TR$。

若 $a\ne b$，两根分别为 $a+O(T),b+O(T)$，所以 $y=T^2(\theta+\gamma T)$ 恰落在 G284b 的两个正则圆盘内，$U,V$ 均有界。最低负幂的系数作为 $\theta$ 的一次以下多项式须在两个不同值上消失，故恒零。若 $a=b$，两根为 $a\pm\sqrt{TR}$，$y$ 落在 $aT^2+O(T^{5/2})$ 内。此时 $A+aB$ 的整数幂与 $\sqrt{TR}\,B$ 的半整数幂不能相消，故 $B$ 无负整数幂，$A$ 也无。本证明仅使用曲面方程，没有对重根时的奇点调用光滑坐标。

再将同时含 $T,R$ 的因子换回 $h_2(\theta)$。得到只含 $T^i\theta^j\ (i\ge1)$ 和 $R^k\theta^j\ (k\ge0)$ 的表达式，$j\ge0$。在权 $p,q$ 下 $R$ 首项为 $T^{-1}\theta^2$，权 $2q-p=-r$。各项的首单项式互异。于是
$$
                U=c_1T+P(R,\theta),\qquad V=Q(R,\theta) .    \tag{285a}
$$
每个 $R^k\theta^j$ 的 $qj-rk$ 至多为相应的 $p$ 或 $q$。若 $c_1=0$，两个多项式在 $\theta,R$ 上的行列式将是非零常数乘 $h_2(\theta)/R^2$，不可能。

## G285c　前两层

缩放目标使 $c_1=1$ 且 $dU\wedge dV=dT\wedge d\theta$。因 $dT\wedge d\theta=h_2(\theta)R^{-2}\,d\theta\wedge dR$，有
$$
   h_2' R Q_R +h_2 Q_\theta+
         R^2(P_\theta Q_R-P_R Q_\theta)=h_2 .
                                                               \tag{285b}
$$
故 $Q(0,\theta)=\theta+\text{常数}$，并且 $[R]Q=0$，因为 $h_2\,[R]Q$ 的 $\theta$ 导数为零。这一形式把两种无穷前缀放在同一个恒等式中，仍需强制回原仿射直线的正则性。
