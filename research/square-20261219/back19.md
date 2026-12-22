# 反向构造只用一个初值

## G287a　消去 $R=0$ 的极点

独立假定 (286)–(286a)。用 $L=1/R,\ w=R^2(\theta-\sigma)+R^3/\gamma-\kappa R$，将两式展开成
$$
         X=\sum_{j\ge0} x_j(R)\theta^j,\qquad
         Y=\sum_{j\ge0} y_j(R)\theta^j .
$$
系数是有限 Laurent 多项式。由 $E(0)=\kappa$ 和 $L^2w$ 的表达式，$Y$ 没有 $R$ 负次，且 $y_1=1+O(R),\ y_2=O(R^2)$。在 $X$ 中，求第 $j$ 项相当于对 $w$ 求 $j$ 次导数再乘 $R^{2j}/j!$，所以
$$
       x_1=O(R^{-2}),\qquad x_2=1/R+O(1),\qquad
                           x_j=O(1)\quad(j\ge3).
$$
第一式用了 $[L^5]X=w^2$ 的一次导数在 $\theta=0$ 时为 $O(R)$。由 (286a)
$$
                  X_R Y_\theta-X_\theta Y_R=-h_2(\theta)/R^2 .
$$
记 $\psi=x_1/y_1$，撇号表示对 $R$ 求导。先取常数项，再取 $\theta$ 一次项，得
$$
 \begin{aligned}
     x_0' &=\psi y_0'-\pi/(R^2 y_1),\\
     \psi' y_1^2&=\sigma/R^2+2(x_2-\psi y_2)y_0'
                                +2\pi y_2/(R^2 y_1) .        \tag{287}
 \end{aligned}
$$
于是 $\psi'=\sigma/R^2+O(R^{-1})$，故 $\psi=-\sigma/R+O(1)$，此处只比较负幂的导数。再代回第一式有 $x_0=\pi/R+O(1)$。结合 $x_1=-\sigma/R+O(1)$ 及 $x_2$ 的已知首项，得
$$
                  X-h_2(\theta)/R,\quad Y\in\mathbb C[R,\theta] .
                                                               \tag{287a}
$$
因此无需另对 $X$ 的常数项、线性项指定初值。

## G287b　回到原平面

置 $T=1/x,\ \theta=x^2y-\gamma/x,\ R=x h_2(\theta)$。由 (287a)，$X,Y$ 只可能在 $x=0$ 有极点。G286b 已直接验证此处 $L,w$ 正则，所以代回的 $U,V$ 是 $x,y$ 多项式。外积为 $dT\wedge d\theta=-dx\wedge dy$。在 $T\to0$ 时取 $y=aT^2+tT^3$，$t$ 固定，则 $\theta=a+(t-\gamma)T$，$R$ 有界。由 (287a)，$U,V$ 都有界而 $x$ 无界，得到非固有映射。该检验在 $a=b$ 时同样成立。

最后当 $x\to\infty$ 且 $y$ 一般时，$R$ 的首项 $x^5y^2$，$w$ 的首项 $x^{15}y^6/\gamma$。当 $y\to\infty$ 且 $x$ 一般时，两首项仍相同。因 $L=1/R$，任何带 $L$ 正次的项对这两种次数都严格低于 $X_0,Q$ 的最高项。故两个矩形分别以 $(15p,6p),(15q,6q)$ 为顶点，且顶点均出现。充分方向证毕。此构造仍需一组实际解，尚未得到反例。

## G287c　再核对两个低阶系数

由 (287a) 和同一外积重新得到 (285b)。因此 $[R]Y=0$。令 $E_j=[w^j]E$，按 $R$ 的一次项计算得
$$
      -\kappa Q'(0)+E_1(\theta-\sigma)+E_2\kappa^2+1/\gamma=0 .
$$
故 $E_1=0,\ Q'(0)=\kappa E_2+1/(\gamma\kappa)$。二者是系统的推论，后面作一元消元时可用作独立核对。
