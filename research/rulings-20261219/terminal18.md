# 沿一张外片直到首个变系数

## G252a　以源坐标为局部无穷参数

采用 G249a 的穿孔图，仍记 $S=p+q,\ \theta=\beta/q$。令 $Y=1/y$，$\lambda=\theta/r$。由于 $Y$ 是 $w^{qLr/\beta}$ 乘单位，在小盘内取单位的根，将 $w$ 换成 $Y$ 的分数幂。在固定 $Y$ 而改变 $z$ 时有
$$
 \begin{aligned}
       U&=z\,Y^{-p\lambda} b^p,\qquad
       V=Y^{-q\lambda} b^q,\\
       \det\frac{\partial(U,V)}{\partial(z,Y)}
        &=q\,Y^{-S\lambda-1} b^{S-1}(Y\partial_Y b-\lambda b).
 \end{aligned}                                               \tag{252}
$$
$b$ 是以某个 $Y^{1/n}$ 和 $z$ 为变量的解析单位，首项在小盘上非零。另一方面上式行列式为 $-Y^{-2}\partial_z x$。于是
$$
    x=c+\sum_{d_0\le\nu<d_*} a_\nu Y^\nu
                      +a_*(z)Y^{d_*}+\cdots,\qquad
    d_0=k/r,\quad d_*=1-S\lambda,\quad 0<d_0<d_*<1 .        \tag{252a}
$$
最后的严格次序来自 G250a。$a_{d_0}\ne0$，$d_*$ 之前全部系数是常数，$a_*'(z)$ 为单位。这里和下文仅涉及有限截断。没有假定 $b$ 的首项也在移动。

## G252b　权的连续性和首次相等

令 $P_d$ 为 (252a) 中严格低于 $d$ 的截断，包括常数 $c$。对 $d_0\le d\le d_*$，代入
$$
                     x=P_d(Y)+Z Y^d,\quad y=Y^{-1} .
$$
将所得 $U,V$ 的 $Y$ 极阶记为 $E_U(d),E_V(d)$，首系数记作 $\Phi_d(Z),\Psi_d(Z)$。对无理参数只用有限支撑上的最大值。极阶函数连续、分段仿射。事实上在一个截断不变的区间它是有限个仿射函数的最大值。加入位于端点的项 $a_dY^d$ 在该点只使首多项式平移，最高次项不消失。右侧斜率为负的最低非零幂指数，即平移后最低出现的指数取负。左侧斜率是首多项式次数的相反数。

代回实际级数给
$$
 E_U\ge p\lambda,\quad E_V\ge q\lambda,\qquad
 E_U(d_*)=p\lambda,\quad E_V(d_*)=q\lambda.
$$
最后两式因 $a_*$ 非常值，任何非零复系数首多项式不能在其上恒为零。在有理参数处，$dx\wedge dy$ 的相应极阶给 $E_U+E_V\ge 1-d$，且有
$$
 E_U\Phi_d\Psi_d'-E_V\Psi_d\Phi_d'
    =\begin{cases}
       0 & (E_U+E_V>1-d),\\
       -1 & (E_U+E_V=1-d).
     \end{cases}                                             \tag{252b}
$$
用 $dZ\wedge dY$ 的系数可核对符号。首次达到相等的参数 $d_1$ 必为有理数。在 $d_0$ 时 $E_U+E_V>1-d_0$，因为首面 $W/R\ge C$。与 G248a 的斜率比较相同，在首次相等之前有
$$
 E_U/p=E_V/q=E,\qquad
        \Phi_d=u_d H_d^p,\qquad \Psi_d=v_d H_d^q             \tag{252c}
$$
其中 $u_d,v_d$ 是非零常数。两极阶的比值保持到 $d_1$。若 $d_1<d_*$，则 $E(d_1)=(1-d_1)/S>\lambda$，两个首多项式都须在实际的常数系数处消失，包括该系数为零的情形。这与 (252b) 的第二行矛盾。故 $d_1=d_*$。

## G252c　终点恒等式

在 $d_*$ 左侧的最后一个开区间，$E$ 的斜率为 $-m_0$，$m_0$ 为正整数。这里 $m_0$ 与函数域次数 $m$ 无关。事实上 (252c) 和左斜率表明终点两多项式的次数为 $pm_0,qm_0$，若 $m_0=0$ 则 (252b) 左侧为零。由此终点满足
$$
 \begin{gathered}
       \deg\Phi=pm_0,\quad\deg\Psi=qm_0,\qquad
       \lambda(p\Phi\Psi'-q\Psi\Phi')=-1 .                  \tag{252d}
 \end{gathered}
$$
特别两个多项式无公共根，各自无重根。一般地在严格段的每个换斜率或换截断的点，令 $m_-$ 和 $m_+$ 分别为两侧归一化的斜率绝对值，则 $\deg H_d=m_-$，选定的系数是 $H_d$ 的 $m_+$ 重根。确实在严格段 $E(d)>(1-d)/S>\lambda$，故必有首项消失。每次都有 $1\le m_+\le m_-$。这些结论也适用于只有单项式、系数为零且不换斜率的中间步。
