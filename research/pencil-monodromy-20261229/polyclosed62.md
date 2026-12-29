# 任意目标多项式都不增加代数常数

## G3578a　相对代数闭包

设 $P,Q$ 为任意复平面 Keller 对，$F=\mathbb C(P,Q)$，$L_0=\mathbb C(x,y)$。本组的手写推论是，对任一非常数 $T\in\mathbb C[P,Q]$，
$$
          \boxed{
             \overline{\mathbb C(T)}^{\,L_0,\mathrm{alg}}
               =\overline{\mathbb C(T)}^{\,F,\mathrm{alg}}\ } .       \tag{3578}
$$
若 $F=L_0$，等式直接成立。否则按 G3568 换元，仍有 $T\in\mathbb C[U,V]$，故适用 G3576b。取左侧任意 $w$，域 $\mathbb C(T,w)$ 是由源平面支配的一维函数域。限制到一般直线，$T$ 仍非常数，得到到该域光滑完备模型的非常值有理映射。它延至整条射影直线，由 Riemann–Hurwitz 知模型有理。于是该域为 $\mathbb C(v)$，且 $R(v)=T$。由 G3577 得 $v\in F$，故 $w\in F$。反向显然。

## G3578b　有理函数的推广与限制

同一证明适用于简化坐标下 $T_\infty$ 为常数的任意非常数目标有理函数。没有使用分歧值个数的上界，也未要求铅笔的成员约化。

当 $T_\infty$ 非常数时，$T$ 在盘外一般不再一致接近一个值。例如 $U^q/V^p$ 的首值就是 $a$。此时不同生成环路的像不必进入同一穿孔盘，不能引用 G3577b。对该特定单项式已有 [G3511](../terminal-covers-20261229/closure61.md)，但尚无任意有理函数的结论。
