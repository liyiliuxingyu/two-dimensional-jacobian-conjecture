# 两条特殊分量时的除子类群

## G551a　把雅可比因子看成有理截面

在整个 $\mathcal Z$ 的函数域上用 $\omega$ 定义括号。置
$$
     T=\frac{\{U,w\}}Z,\qquad
     J=\det\frac{\partial(U,V)}{\partial(w,Y)} .
$$
由 $L U=wY^2-2\zeta Y-F_1(\beta+w)$ 有
$$
             T=-2/(LJ),\qquad \{Y,w\}=LT/2 .
$$
$w\ne0$ 时 $J$ 是体积形式在光滑坐标中的系数，所以 $T$ 在那里仅有真轴上的极点。对收缩线按一般点计算。以 $U-c$ 作横参数，$w$ 是其 $k_c$ 次幂乘一项在线上非常值的单位，见 G546 的显式图。故 $\{U,w\}$ 有阶 $k_c$。$Z$ 的阶在混合、偶重、奇重三种图中分别是 $0,k_c/2,(k_c+1)/2$。$E_0$ 上用 $w,U$ 作局部坐标，这里 $Z$ 非零。得
$$
     \operatorname{div}_{\mathcal Z}T
       =\sum_c l_c E_c-\sum_i\lambda_i D_i,\qquad
     l_c=\begin{cases}
            k_c,&\zeta\ne0,\\
            \lfloor k_c/2\rfloor,&\zeta=0 .
          \end{cases}                                         \tag{551}
$$
第一和只取收缩线。特别 $T$ 在 $X^\circ$ 上正则。这也说明 (532) 向中间面的使用范围，无须假定原平面的所有多项式都下降为 $X^\circ$ 的正则函数。

设只有两条特殊分量，记为 $E,E'$，其中 $E$ 在混合情形是收缩线，在奇重情形取偶重线。此时真轴只有一条，记为 $D_1$。混合时 $\operatorname{div}w=aE+E'$，故类群以 $[E]$ 为整基，$\lambda_1\mid a$。在节点图由 (548) 得 $\lambda_1\ge a$。所以 $\lambda_1=a$ 且 $[D_1]=[E]$。但 $\lambda_1\mid b+1=(2a+1)r+1$，还须 $a\mid r+1$。

奇重情形先不设 $k_*=1$。写 $k_E=2l,\ k_*=2u+1$，则
$$
          l[E]+u[E']=\lambda_1[D_1],\qquad
                       2l[E]+(2u+1)[E']=0 .
$$
故 $[E']=-2\lambda_1[D_1]$，取自由商并令 $g=\gcd(l,2u+1)$，得 $\lambda_1\mid l/g$。确实该商上 $[E],[E']$ 可分别取 $(2u+1)/g,-2l/g$。节点图又给 $\lambda_1\ge l$，故 $g=1,\ \lambda_1=l$，类群无挠且由 $[D_1]$ 生成。若 $u>0$，另须满足 (549)。

## G551b　删轴后是平面

上述两种情形的 $X^\circ$ 均有平凡除子类群。它是光滑仿射面，被原平面支配，$\omega=d(U\,dV)$ 处处无零。应用 [G241a](../rulings-20261219/ruling18.md) 取得仿射直线纤维化 $t:X^\circ\to\mathbb A^1$。每根纤维都不可约且约化。事实上任取一条分量，用平凡类群取正则函数使其除子恰为该分量，重数一。此函数在一般纤维上是单位，故在 $\mathbb C(t)$ 中，由满射性是 $t$ 的多项式。看它在该底值的零阶便得断言。由 [G238a](../rulings-20261219/fibers18.md) 得仿射直线丛，在仿射直线上平凡。故
$$
                             X^\circ\simeq\mathbb A^2 .
$$
这里使用的全局输入包括 G238a 所引 [Miyanishi–Sugie 定理的适用范围](https://arxiv.org/pdf/1408.1328#page=1)，以及从完备底转到仿射底的 G239–241。仅仅 Euler 数为一还不足够。

特别 $m=3$ 时两种情形都有 $l_E=1,l_{E'}=0$，因此对**任意** $r$，
$$
     e_1=2,\qquad K_1=3r+1,\qquad
                  \operatorname{div}T=E-D_1 .                 \tag{551a}
$$
奇重情形中 G550b 的另一个算术可能 $\lambda_1=2$ 已被类群排除。下文只取 $m=3$。
