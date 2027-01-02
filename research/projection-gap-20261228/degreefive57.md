# 第二个长轨道参数下的三次方程

## G3090a　降到五次与二次

若 $d=2$，因 $\gcd(d,W)=1$，必有 $W=3,L=1,m=5$。存在整数 $h\ge2$ 满足
$$
           q=2h-1,\quad r=3h-2,\quad p=5h-3,\qquad r>W.
$$
此处 $h=k_1$。由 G3089b，每图
$$
                   C=1+a z+b z^2,\qquad ab\ne0 .
$$
若 $a=0$，$D$ 只能有偶次项，达不到五次。记 $\rho=p/q,\ \theta=b/a^2$，设
$$
  P_n(T)=\sum_{j=0}^{\lfloor n/2\rfloor}
       \binom{\rho}{n-j}\binom{n-j}j T^j .
$$
这是 $(1+z+Tz^2)^\rho$ 的 $n$ 次系数。由 G3089 的空档和最高项，
$$
   P_6(\theta)=0,\qquad
       c\,a^7\theta P_5(\theta)=-\gamma^{-(p+q)}.              \tag{3090}
$$
特别 $P_5(\theta)\ne0$。因 $2<\rho<5/2$，三次项 $\binom{\rho}3$ 和常数项 $\binom{\rho}6$ 均非零。

## G3090b　第一项在所有图都出现

由 G3087b 的 $V$ 展开，一次系数向量 $(a_i)$ 由某个 $G\in\mathcal R_h$ 实现。每个正方向的 $s^h w^3$ 系数为 $\gamma_i^h a_i\ne0$。因此 G3086b 可以同时施于每个高重根，$H_1=2$ 给出
$$
                        n_c\le t_c,\qquad n_c\equiv t_c\pmod3 .
$$
同余用 $3\mid B=5t_c+n_c$。这一结论没有固定不同终式的 $\theta$ 值。
