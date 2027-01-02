# 差商交数中的严格余量

## G2523a　最早的非倍数阶

取 G2519 的 $\psi$。在 $\mathbb C[[\psi]]/(\psi^K)$ 中，$A,B$ 都是 $\psi^\lambda$ 的多项式。因此 $\mathbb C[A,B]$ 中非零元若在零点的阶小于 $K$，该阶必为 $\lambda$ 的倍数。若有 G2522b 的环等式，$z^h$ 属于此环且 $\lambda\nmid h$，故 $h\ge K$。

可是 $A,B$ 次数均小于 $K$，若属于 $\mathbb C[z^\lambda,z^h]$ 就都属于 $\mathbb C[z^\lambda]$。这违反 G2269。故在两种情形下始终存在 $x\ne y$ 给相同首式值对。

## G2523b　保留两个有序点

两个有序点 $(x,y),(y,x)$ 都是 G2519 的仿射交点，既不在原点也不在无穷直线上。故
$$
 \boxed{\begin{aligned}
       \Delta_0&\ge\gcd(\lambda,K)+\gcd(a,b)\ge2,\\
       nH_0&\le n\lambda(Nr+1)\le M-n-1-2r .
 \end{aligned}}                                              \tag{2523}
$$
右端第二个不等式用了 G2521。首式的异参数重合不保证相应点在远标号的特殊纤维中。事实上 G2367 对充分大的参数排除了这样的两个非零远标号。这两个结论讨论的取值集合不同。

若避免外部分类，$\lambda=1$ 时仍可直接由 $\Delta_0=(a-1)(b-1)\ge2$ 得到末式。一般情形无条件保留 G2520–2521 的估计。
