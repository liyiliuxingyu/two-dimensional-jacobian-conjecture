# 非零权情形的三个阶方向

## G3519a　对临界参数逐点取阶

设 $a\ge2,\ \rho\ne0$。由 G3518 有 $b\le1$。写
$$
 M=\begin{pmatrix}x&y\\r&s\end{pmatrix},\qquad
       \mathbf u=M^{-1}\binom10,\qquad
       \mathbf v=M^{-1}\binom01 .
$$
对任一参数点，以 $X=A(t),Z=B(t)^a/t^b$ 的阶乘以 $M^{-1}$，即得目标坐标的两个阶。可在有限开根上读出，沿用原参数单位。由 G3517 和 [G3335](../five-terms-20261229/radial59.md)，若有负坐标，则整个向量是 $-(p,q)$ 的正倍数。否则向量逐坐标非负。至少有一处属于前者，因 $X$ 非常数，两个目标坐标的某个正整数次幂是参数的有理函数，不能均无极点。

在 $A$ 的不共根上可见 $\mathbf u$ 的正倍数。在零点 $t=0$ 见 $(am-b)\mathbf v$，其中 $am-b>0$。在 $t=\infty$ 见
$$
                          -d\mathbf u-(ad-b)\mathbf v .
$$
其余非零阶均是 $\mathbf u,\mathbf v$ 的非负组合，由多项式 $A,B$ 直接得出。

## G3519b　按 $X$ 的总次数分两支

若 $\rho>0$，有负坐标的方向上 $X$ 必有极点，故只在 $t=\infty$ 出现，$\mathbf u,\mathbf v$ 都逐坐标非负。进一步 $\tau/\rho=(ad-b)/d$。

若 $\rho<0$，有负坐标处的 $X$ 只能为零，故 $\mathbf v$ 及无穷处的向量都逐坐标非负。$\mathbf u$ 必有负坐标，否则其余有限点也均无极点。因此 $\mathbf u$ 是 $-(p,q)$ 的正倍数，尤其 $\tau=0$。
