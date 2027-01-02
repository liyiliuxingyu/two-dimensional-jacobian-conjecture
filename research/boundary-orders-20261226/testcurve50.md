# 一般 Keller 对与目标参数曲线

## G2117a　固定一套矩形坐标

设复多项式映射 $\pi=(U,V)$ 的雅可比行列式为一，函数域次数 $M>1$。用 [G247](../rulings-20261219/rectangle18.md) 的矩形归约与 [G248](../rulings-20261219/orders18.md) 的平移。记
$$
 \begin{gathered}
     (\deg_x U,\deg_y U)=(pA,pB),\qquad
     (\deg_x V,\deg_y V)=(qA,qB),\\
       A>B>0,\qquad p>q>1,\quad (p,q)=1,\qquad N=pB,\\
       P(x)=[y^N]U=C\prod_b(x-b)^{pA_b},\quad
       \sum_b A_b=A,\quad C\ne0 .
 \end{gathered}
$$
两多项式各有同时达到两个次数的项。$P$ 的根分为高重根 $A_b>B$ 和低重根 $0<A_b<B$，没有等于 $B$ 的情形。$[x^{pA}]U$ 是 $y^{pB}$ 的常数倍。高重根至少一个。

原平面 $X=\mathbb A^2_{x,y}$ 开嵌入目标在源函数域内的有限正规化 $S$，仍记有限映射为 $\pi$。按 [G380](../ramification-20261220/review22.md)，补集是互不相交的仿射直线 $D_i$。按 [G364](../orbits-20261220/uniform21.md)，对每条轴记横截指数 $e_i$、商阶 $j_i$，允许 $e_i=1$，无特殊商点时 $j_i=1$。

## G2117b　所选的曲线

取任意具有多项式正规化参数 $\gamma(t)=(u(t),v(t))$，且 $d=\deg u>0$ 的不可约目标曲线 $\Gamma$。记其既约方程为 $f(u,v)$，对 $v$ 首一，次数 $d$。确实 $t$ 整于 $\mathbb C[u]$，且 $[\mathbb C(t):\mathbb C(u)]=d$。令
$$
            G=f(U,V),\qquad n_\Gamma=\deg_y G .
$$
$\Gamma$ 不必是非固有值集的分量，下文也会用到某些原仿射直线的像。分析的第一个问题是 $n_\Gamma$ 中有多少由原平面边界上的有限交数给出。
