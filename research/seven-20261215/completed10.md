# 二次式配方后的单一恒等式

## G149a　消去三个函数

仍在 [G147](short10.md) 的必要条件下，令 $w=W$，$C=C_2$，并设 $n=b+1$。先记下零点条件。因原图上的 $X,Y$ 在 $T=0$ 正则，代入
$$
   V=T^{-1},\qquad w=T^3z-\eta T-\delta T^2-\beta T^3-\alpha T^4
$$
后，$Y$ 的 $T^{-1}$ 项及 $X$ 的 $T^{-2},T^{-1}$ 项都须为零。与 G147c 的最后一式合用得
$$
    E(0)=C(0)=\eta,\qquad E'(0)=0,\qquad B(0)=\delta+\eta C'(0).
$$

在 $\mathbb C(w)$ 上令 $h=E/(2w)$，$v=V+h$。配方后
$$
\begin{aligned}
 Y&=wv^2+A,\qquad A=Q-wh^2,\\
 X&=wv^3+cv^2+dv+R,\\
 c&=C-3wh,\qquad d=B-2Ch+3wh^2,\qquad R=P-Bh+Ch^2-wh^3 .
\end{aligned}
$$
因 $dv\wedge dw=dV\wedge dw$，在 $\partial(X,Y)/\partial(v,w)$ 中比较 $v^2$ 和常数项，得到
$$
\begin{aligned}
 d-2wd'+3wA'&=\delta-3\eta h+6wh^2,\\
 dA'&=\alpha-\beta h+\delta h^2-\eta h^3+wh^4.
\end{aligned}
$$
不必除以 $d$。乘第一式以 $d$ 并代入第二式，置
$$
 D=wd=wB-CE+3E^2/4
$$
便得到只含 $D,E$ 及常数的多项式恒等式
$$
\begin{aligned}
 F={}&2wDD'-3D^2+(\delta w-3\eta E/2+3E^2/2)D\\
     &-3E^4/16+3\eta E^3/8-3\delta wE^2/4
       +3\beta w^2 E/2-3\alpha w^3=0 .
\end{aligned}\tag{149}
$$
这里消去 $P,Q,C$ 后只声称必要性。

令 $d_i=[w^i]D$，$e_i=[w^i]E$。由零点条件，
$d_0=-\eta^2/4,\ d_1=\delta,\ e_0=\eta,\ e_1=0$。代入 (149) 后，二、三次系数分别为
$$
    \eta(\eta d_2+3\beta)/2,\qquad \delta d_2-3\alpha .
$$
若 $\eta=0$，由 G147c 第二式在零处的值也得 $\beta=0$。所以两种情形均有
$$
    \alpha=\delta d_2/3\ne0,\qquad
    \beta=-\eta d_2/3 .
$$
特别是 $\delta,d_2$ 都不能取零。

## G149b　两端次数与逐次消元

由 G147b 有 $\deg E\le n,\ \deg D\le 2n$。若两个次数同时不足，则 $h$ 在无穷至多为 $n-2$ 次，$d$ 至多为 $2n-2$ 次，而 $\deg Q=2n-1$。于是配方后第一条导数等式的 $3wA'$ 有 $2n-1$ 次，其他各项次数均更低，矛盾。若恰一个次数不足，则 (149) 的 $4n$ 次项等于 $(4n-3)d_{2n}^2$ 或 $-3e_n^4/16$，也矛盾。因此
$$
    \deg E=n,\qquad \deg D=2n,\qquad d_{2n}=\lambda e_n^2,\qquad
        (4n-3)\lambda^2+3\lambda/2-3/16=0 .
$$
这里 $\lambda$ 只表示这条二次方程的根。取 $\ell^{2n-1}=\delta/e_n^2$，$k=e_n\ell^n$，作代换
$$
    w=\ell x,\quad D=k^2\widetilde D,\quad E=k\widetilde E,\quad
    \eta=k\widetilde\eta .
$$
以 $k^4$ 除 (149)，即得同型条件，$\widetilde e_n=\widetilde\delta=1$，
$\widetilde d_2=d_2\ell/\delta$，$\widetilde\alpha=\widetilde d_2/3$，
$\widetilde\beta=-\widetilde\eta\widetilde d_2/3$。

以下取 $n\ge3$，略去波浪号。对 $i=2n-1,\ldots,1$，$[w^{2n+i}]F$ 中 $d_i$ 的系数为
$$
            (4n+2i-6)\lambda+3/2 .
$$
其余项仅依赖 $E$ 与更高次的 $d_j$，因为含 $\alpha,\beta$ 的项最高为 $n+2<2n$。若该系数为零，把 $\lambda=-3/(4(2n+i-3))$ 代入二次方程即得 $(2n+i)^2=12n$，这在 $i\ge1,\ n\ge3$ 不可能。因此可逐次唯一确定 $d_i$。对于 $d_0$ 直接用 $-\eta^2/4$，不作除法，以免漏掉 $n=3$ 的共振。最后仍须核对 $d_1=1,\ d_2\ne0$ 及 (149) 的全部低次项。这个消元过程适用于任意 $b\ge2$，它本身并不排除全部情形。
