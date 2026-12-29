# 旋转条件给出的长轨道数下界

## G3411a　旋转之差的原函数在零点消失

依 G3410 写
$$
    \Delta g_j=q N^{q-a_0}Y,\qquad
    \Delta B_j=N^{1-a_0}Y,\qquad
    1\le\deg Y\le\left\lfloor\frac{j/r-sn}{3}\right\rfloor .
                                                               \tag{3411}
$$
$Y$ 是非零多项式且 $Y(0)=0$。次数上界由 $pj'-ra'\le q$ 对 $G$ 的每一项 $s_{\rm base}^{j'}g^{a'}$ 使用，$s_{\rm base}=1/x$。这给 $\deg g_j\le qn-\lceil j\rho\rceil$，再扣除 $(q-a_0)n$。

用 (3394) 得 $\Delta M_j=(j-2)N^{(s-2)/3}Y/3$。由于 $k\mid e$，将 $u$ 旋转后对原函数求导只多出因子 $\zeta^e=1$。故
$$
                u^{e-1} N^{(s-2)/3}Y
$$
有形如 $N^{(s-2)/3} Z$ 的原函数，$Z$ 有理且 $Z(0)=0$。这里用的是两个反解系数之差，原来的系数在零点正则，旋转后常数项消掉。不能对任意原函数先减常数又假定仍在同一分数幂空间。

## G3411b　按下标模三分类

若 $s=0,1$，则 $Z'+(s-2)N'Z/(3N)=u^{e-1}Y$。极点比较得 $Z$ 为多项式且 $N\mid Z$。在零处由 $Y(0)=Z(0)=0$ 得 $u^{e+1}\mid Z$。无穷处 $3\nmid n$，故 $\deg Z=e+\deg Y$，于是 $\deg Y\ge n+1$。

结合 (3411) 有
$$
 \begin{array}{c|ccc}
 s&0&1&2\\ \hline
 j/r\ \text{下界}&3n+3&4n+3&2n+3
 \end{array}
$$
最后一列只用了 $Y(0)=0$。又 $j\le3q-1=rd$，故
$$
                      d\ge2n+3,\qquad R\ge n+2 .              \tag{3411a}
$$
第二式用 $m=d+3,\ 3R=m+n$。如果 $d<3n+3$，首次变化只能在模三余二处。这里的 $d$ 是每一正方向在一般 $V$ 纤维给出的长轨道数，不是旋转阶。
