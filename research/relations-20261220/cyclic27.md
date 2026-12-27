# 唯一根情形的循环参数

## G521a　参数可以显式给出

设 G520b 的结论成立。令 $\epsilon=1$ 表示 $W$ 唯一根 $z_0$ 也是 $\Phi$ 根，$\epsilon=0$ 表示它是 $\Psi$ 根。取 $r=1/(z-z_0)$。则 $X,Y$ 在 $r$ 中都是多项式，次数为
$$
                    \delta a=qm-\epsilon,\qquad
                    \delta b=pm-(1-\epsilon).
                                                               \tag{521}
$$
两个多项式在 $r=0$ 都有非零常数项，有限根都单纯且互不相交。$\pi$ 在 $r=0$ 全分歧，见 G520a。在 $r=\infty$，因为 $X$ 的极点只有这一点，$\pi$ 也全分歧。$C$ 是有理曲线，因为被射影直线有限覆盖，由 Riemann–Hurwitz 得到。取其参数使这两个像点为零、无穷。拉回得到只在零、无穷有零极的有理函数，阶数都是 $\delta$，故相差常数后即为
$$
                               w=r^\delta .
$$
于是
$$
        X=X(0)P_0(w),\qquad Y=Y(0)Q_0(w),\qquad
        P_0(0)=Q_0(0)=1,\qquad \mathbb C(P_0,Q_0)=\mathbb C(w).
$$
这里 $X(0),Y(0)$ 指 $r=0$ 的值。$P_0,Q_0$ 是次数为 $a,b$ 的多项式。由 (519b)，
$$
 \begin{aligned}
   Q_0^q/P_0^p &=1+c_0 w^{a+b}+\cdots,\qquad c_0\ne0,\\
            q P_0 Q_0'-pP_0' Q_0&=c_1 w^{a+b-1},\qquad c_1\ne0 .
 \end{aligned}                                                  \tag{521a}
$$
因为 $\delta(a+b)=Sm-1$，对数导数给出的消失阶已达行列式的次数上界。故 $Q_0$ 必等于 $P_0^{p/q}$ 在零点按 $w$ 截到 $b$ 次的多项式，且从 $b+1$ 到 $b+a-1$ 的系数全为零。

## G521b　整除条件

若 $\epsilon=1$，则 $\delta\mid qm-1,\ \delta\mid p$，并有
$$
             qb-pa=p/\delta>0,\qquad m\mid b .
$$
若 $\epsilon=0$，则 $\delta\mid pm-1,\ \delta\mid q$，并有
$$
             pa-qb=q/\delta>0,\qquad m\mid a .
$$
这些式子由 (521) 和 $\gcd(m,\delta)=1$ 直接得到。任一公共次数 $a,b$ 必须是局部终式曲线在两坐标方向的实际投影次数，不能把一个可进一步降参的多项式对当作原始的 $P_0,Q_0$。

## G521c　对未干扰的局部商还有一个缺项

若本组连常数项也满足 G507b，例如是最高增长组，则
$$
              W=[\Psi^N/\Phi^M]_{\ge0,z},\qquad Np-Mq=1 .
$$
由 (519b)，在 $z=\infty$ 适当选取 $\Phi^{1/q}$ 的首系数后，$\Psi^N/\Phi^M$ 与常数倍的 $\Phi^{1/q}$ 相差 $O(z^{m-(Sm-1)})$，只有负幂。故 $\Phi$ 与相应常数倍 $W^q$ 的差次数至多 $(q-1)m-1$，$\Psi$ 同理。于是
$$
              P_0(r^\delta)-1=O(r^{m+1}),\qquad
              Q_0(r^\delta)-1=O(r^{m+1}).                      \tag{521b}
$$
特别若 $a=1$，则 $\delta>m$。$a=2$ 时也如此，见下章。不能在只知道常数项有界时直接消去该项。
