# 有限处无极点定理的逆向检验

## G1084a　始终用同一套矩

取首一中心化的纵多项式及有限 Laurent 多项式
$$
   U=v^n+\sum_{i=0}^{n-2}u_i v^i,\qquad
   H(T)=\sum_{l\ge 2-n} h_l T^l,\qquad n\ge2 .
$$
在 $v=\infty$ 选首项为 $v$ 的 $Y=U^{1/n}$。记
$$
   V=[H(Y)]_{\ge0},\quad M_i=[v^{-1-i}]H(Y),\qquad
   d=\gcd(n,\{l:h_l\ne0\}) .
$$
沿用 [G1056](../germs-20261221/curve37.md) 的曲线问题
$$
   \mathcal X_H:\quad M_i=0\ (0\le i<n-2),\qquad
                                  \tau=M_{n-2}.               \tag{1084}
$$
$\tau$ 是函数。称它非常值的不可约分量为运动分量。因 [G1057](../germs-20261221/escape37.md)，这样的分量维数一。记 $J_{s,v}(U,V)=U_sV_v-U_v V_s$。沿形式解
$$
                           J_{s,v}(U,V)=n\tau'(s).
$$
直接对 $H(Y)-V=\tau v^{1-n}+O(v^{-n})$ 取外积，保留多项式部分即得。

## G1084b　要检验的边界

若在运动分量的光滑射影模型上，$\tau$ 有限而某系数有极点，称这里有有限逃逸。此时令 $s$ 是局部参数，$e=\operatorname{ord}_s(\tau-\tau_0)$，置
$$
           \rho=\max_{0\le i\le n-2} \frac{-\operatorname{ord}_s u_i}{n-i} .
$$
这是 $U$ 的根的最大极阶。由 [G1058](../germs-20261221/time37.md) 和 [G1064](../germs-20261221/ramification37.md)，$\tau_0=0,\ d>1$，且 $\rho$ 的既约分子严格小于 $e$。这里重查当 $e>1$ 时结论能否加强。
