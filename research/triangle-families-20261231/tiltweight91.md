# 选择使非常系数领先的权

## G5964a　允许任意投影次数

取互素 $m>q\ge3$，在 G5961 的设定中令
$$
          K=z^q-Q(x)+\sum_{j=1}^{q-2} c_j(x)z^j ,
           \qquad \deg c_j+jm/q<m .
$$
$Q$ 首一 $m$ 次，无次首项。可用平移 $z$ 消去 $q-1$ 次项，再用仿射换元调整 $x$。设至少一个 $c_j$ 非常数。取 $x,z,s$ 权分别为 $1,\omega,m$，其中
$$
        \omega_0=\max_{c_j\ne0}\frac{\deg c_j}{q-j},
                    \qquad \omega_0<\omega<m/q .
$$
使 $\omega$ 充分接近 $\omega_0$。则 $\max_j(\deg c_j+j\omega)=m-\gamma$ 由一个非常系数 $c_b$ 唯一达到。确实在端点处最大值为 $q\omega_0$，常数各项严格较低，有限多个平局可由略增权打破。记 $\ell=\deg c_b\ge1$。

## G5964b　两个首项仍互素

在 $K_z=0,\ s=K$ 的自由模中用
$$
 \begin{aligned}
 z^{q-1}&=-\sum (j/q)c_j z^{j-1},\\
 x^m&=-s-(Q-x^m)+\sum(1-j/q)c_j z^j .
 \end{aligned}
$$
第一行严格降权，第二行除 $-s$ 外严格降权。以 $s$ 为系数先比较 $x,z$ 权，两个首一首项互素，故基为 $x^i z^j,\ i<m,\ j<q-1$。再把 $s$ 权算入，约化不升权。特别从纯 $x$ 项产生混合项至少损失 $\gamma$。若 $\omega<1$，则 $m-\gamma<q$，故 $\gamma>1$。
