# 在每一阶取代数原函数

## G949a　局部输入

以下是独立于 G930 的另一条路线。把 [G735](../trees-20261221/paths32.md) 的首项论证推进到所有阶。设 $s,z$ 是局部坐标，允许 $s$ 的有限开根。假定
$$
   U=s^{-a}P(s,z),\qquad dU\wedge dV=\kappa s^{b-1} ds\wedge dz,
        \qquad a>0,\quad\kappa\ne0 ,
$$
其中 $a,b$ 有理，$P$ 对 $s$ 正则，$P(0,z)\ne0$，$P,V$ 的 Puiseux 展开系数属于 $\mathbb C(z)$，$V$ 允许有限负次项。则每个非负有理数 $j$ 都满足
$$
    \boxed{\quad [s^j]P(s,z)^{(b+j)/a}\,dz
                         \ \text{有代数原函数。}\quad}        \tag{949}
$$
分数幂在一致开根后取，常数倍选择不影响结论。

## G949b　留数换元

令 $T=sP^{-1/a}$，反解 $s=s(T,z)$，其首系数为单位。固定 $T$ 有
$$
         \partial_z(UV)=-\frac{\kappa}a s^{b-1}T\partial_T s .
$$
对两侧取 $[T^{b+j}]$。右侧除去常数因子，恰为
$$
  \operatorname{Res}_T s^{b-1} T^{-b-j} (\partial_T s)dT
     =\operatorname{Res}_s s^{-1-j}P^{(b+j)/a}\,ds .
$$
这里留数是负一次的系数。指数不为负一时单项式微分有幂原函数，负一次的对数微分因首阶为一保持该系数，故换元成立。左侧是代数函数的导数，因为逐项反解只需有限代数扩张。这一取法也包括 $b+j=0$。
