# 在临界尺度上得到显式二项式

## G2863a　取缩放极限

令 $w=s^\delta y$。在 $A(t,s^\delta y),\ s^{-\delta} B(t,s^\delta y)$ 中取 $s^0$ 的系数，记为 $a(y),b(y)$。次数界保证它们是形式幂级数。由初值有 $a(0)=1,\ b(y)=y+\cdots$。由于 $\delta<\lambda$，原 $U,V$ 在这套权下都只有一项独占。比较 $U$ 得 $a^P b^N=y^N$，即 $b=y a^{-\theta}$。

由两个目标不变及非零外积，有 $s_*^{E-1}ds_*\wedge dw_*=s^{E-1}ds\wedge dw$。在 $(s,y)$ 坐标下 $s_*\sim\alpha s a(y),\ w_*\sim s^\delta b(y)$，且 $\alpha^E=1$。取等号项得到
$$
           a^E\left(b'-\delta b a'/a\right)=1 .
$$
这些比较也可先把 $y$ 的次数固定。正层上的等号项相对 $a(0)$ 或 $y$ 次数严格增加，故每个系数都只涉及有限项。

## G2863b　求解

置 $Z=a^{E-\theta}$，$e=r-1=(E-\theta)/(\theta+\delta)$，有
$$
                  Z-yZ'/e=1 .
$$
故 $Z=1+C y^e$。由 (2862)，全式为
$$
 \begin{gathered}
   C=-\frac{E-\theta}{\chi}(1-\alpha^{-j_*})I_{j_*}\ne0,\\
   a(y)=(1+C y^e)^{1/(E-\theta)},\qquad
   b(y)=y(1+C y^e)^{-1/(R-1)} .                              \tag{2863}
 \end{gathered}
$$
这给沿同像对应的第一处非平凡缩放。$b$ 在每个 $1+C y^e$ 的根处有分数极阶，因 $R=N+M\ge5$ 于平面情形。
