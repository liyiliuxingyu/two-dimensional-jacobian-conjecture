# 在分离图上作一次消元

## G1006a　尚未到达指定阶时

取 $Y=A^{1/N}$，在结点上允许系数属于 $\mathbb C(z)$ 的有限代数扩张。对任一多项式 $H$，令 $R=AB-H(Y)$。取 $b=\operatorname{ord}_s R$ 和首系数 $r_0(z)$。有
$$
  d\log A\wedge dR=s^{e+\rho}K(s,v)\,(ds/s)\wedge dz,\qquad
               b\le e+\rho .
$$
确实在 $ds/s,dz$ 下对 $R$ 求导不降低阶，且 $d\log A$ 的两系数均无负阶。比较 $s^b$ 的项，
$$
     a r_0'-b(F'/F) r_0=
       \begin{cases}
       0 & b<e+\rho,\\
       K(0,0)&b=e+\rho .
       \end{cases}                                            \tag{1006}
$$
第一种情况 $r_0$ 是 $F^{b/a}$ 的非零常数倍，因代数函数的导数为零只可能是常数。

## G1006b　等号处的有理首项

记 $\theta=(e+\rho)/a>1$。若 $b=e+\rho$ 且 $r_0$ 有理，则 $L=a r_0/K(0,0)$ 满足
$$
               L'-\theta(F'/F)L=1 .
$$
在 $F$ 的根处若 $L$ 首阶 $h\le0$，左侧有非零的 $h-1$ 阶项。其余有限点也不可能有极点。故 $L$ 是多项式，在 $F$ 各根上都消失，且由常数项可知均为单零。次数至少二，在无穷处比较最高项给
$$
                        \deg L=n\theta\in\mathbb Z .          \tag{1006a}
$$
若 $\theta k_i$ 全是整数，则 $L/F^\theta$ 是有理函数，其导数为 $1/F^\theta$。在无穷处它与极限之差恰有 $n\theta-1$ 阶，有限极阶总和却为 $n\theta-r$，矛盾。因此至少有一个 $\theta k_i$ 非整数。尤其 $\theta$ 非整数，且上述有理解唯一。
