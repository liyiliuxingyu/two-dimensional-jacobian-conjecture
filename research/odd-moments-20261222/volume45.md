# 首个不得略去的体积修正

## G1747a　在二次坐标中精确计算

令 $m=2,\ n>2d,\ dK+1=an,\ K\ge2,\ \Delta=n-2d$。指定右端
$$
             R=(w-\phi(y))^K H(w,y),\qquad
      \phi(y)=u_0 y^d+\cdots,\quad u_0 H(0,0)\ne0 .
$$
设 $[w^0]R=y^{dK}C(y)$，$C_i=[y^i]C(y)$。若 $D B=R$ 有解，则
$$
 \boxed{\quad C_i=0\ (1\le i<\Delta),\qquad
 C_\Delta=-\frac{n\binom K2}{2(d(K-2)+1)u_0^2}\,C_0\ne0 .\quad} \tag{1747}
$$
事实上 $w^{2k}$ 的系数的 $y$ 阶至少为 $d(K-2k)$，约化后至少为 $dK+k\Delta$。$k=1$ 时 $y^{d(K-2)}$ 的系数正好是 $\binom K2 C_0/u_0^2$。由 G1740a 的乘子 $C_1(i)=n/(2(i+1))$，得 (1747)。这里 $0<\Delta<n$，故从 $dK+1$ 次到 $dK+\Delta$ 次都没有被 $\pi$ 直接置零。

## G1747b　即使允许横参数的一元单位也有障碍

取 $d\ge2$，固定
$$
             U=(s+x^d)^2+x^n,\qquad J_{s,x}(U,V)=s^K h(s),
                              \qquad h(0)\ne0 .
$$
若有形式解，G1744 迫使 $n\mid dK+1$，从而 $K\ge2$ 且 $\gcd(n,d)=1$。在 $w=s+x^d,\ y=x$ 下，$C(y)=(-1)^K h(-y^d)$。因为 $d\nmid\Delta$，其 $C_\Delta=0$，与 (1747) 矛盾。故该精确的第一函数不能配出所要求的第二函数。G1739a 构造中的 $x=\int H$ 确实会改变第一函数的高阶项。
