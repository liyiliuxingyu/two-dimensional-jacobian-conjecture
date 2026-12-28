# 回到首式的两个差商

## G2519a　不再作局部次数估计

仍在 G317。用各自常数项除首式，记为 $A,B$。令 $K=a+b=Nn+1$，$\lambda$ 是它们的共同首个非常数项指数。由 G2269，
$$
          \mathbb C(A(z),B(z))=\mathbb C(z).
$$
取两个平面方程
$$
           D_A=\frac{A(x)-A(y)}{x-y},\qquad
           D_B=\frac{B(x)-B(y)}{x-y}.
$$
它们没有公共曲线分量。对角线不可能，因为两个导数都不是零多项式。任何其他公共曲线的两坐标都非常数，将违反一般单射。故射影齐次化后交数总和为 $(a-1)(b-1)$。

## G2519b　原点的交数

由 $q A'B-pAB'=c z^{K-1}$，$c\ne0$，在零点
$$
                   A=B^{p/q}+c_0 z^K+O(z^{K+1}),
                          \qquad c_0\ne0 .
$$
取可逆局部参数 $\psi(z)$ 使 $B(z)=1+\psi(z)^\lambda$。于是 $D_B$ 给出 $\lambda-1$ 条光滑支
$$
       \psi(x)=\zeta\psi(y),\qquad \zeta^\lambda=1,\quad\zeta\ne1 .
$$
在每支上 $x=\zeta y+O(y^2)$，$B^{p/q}$ 的两值完全相消，$x-y$ 只有单零。因此 $D_A$ 的阶至少为 $K-1$，若 $\zeta^K=1$ 则至少为 $K$。原点至少消耗
$$
                (\lambda-1)(K-1)+\gcd(\lambda,K)-1 .
$$
即使 $\lambda=1$，此界仍按零解释。
