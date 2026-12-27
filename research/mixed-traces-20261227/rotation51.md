# 首个不保持旋转的系数

## G2249a　两种不同的旋转

取 G2248 的 $s>1$ 或它的任一大于一的因子。仍交换目标使 $a=mi,\ b=mj-1$。则
$$
         s\mid i,\quad (s,m)=(s,N)=(s,n)=1,\qquad s\mid K ,
$$
因为 $s\mid a,b$ 且 $K=Nn+1=m(n+1)-1$。置 $\Phi(T)=\sum_{j=1}^N\phi_j T^j$，$\phi_N=\alpha\ne0$，令
$$
            k=\min\{j:\phi_j\ne0,\ s\nmid j\},\qquad
                      l=rk+1 .
$$
这个集合非空。令 $\zeta$ 为本原 $s$ 次单位根。考察 $L\mapsto\zeta L$ 而保持 $w$ 不变；这不预设能延拓为曲面上的自同构。对应地 $H(\zeta L,w)$ 乘 $\zeta^{-N}$ 后，$\phi_j$ 变为 $\zeta^{-j}\phi_j$。行列式中多出的因子是 $\zeta^K=1$。

## G2249b　逐层写出方程

令 $z=L/w^r$，写 $X=\sum_{t\ge0}w^{p-t}A_t(z)$，$Y=\sum_{t\ge0}w^{q-t}B_t(z)$。$A_0=A,\ B_0=B$。对 $t>0$，$\deg A_t\le a-1,\ \deg B_t\le b-1$。行列式除以 $w^{p+q-r-1}$ 后，第 $t$ 层未知项 $(C,D_*)=(A_t,B_t)$ 的算子为
$$
 \mathcal L_t(C,D_*)=q BC'-(p-t)B'C
                     +(q-t)A'D_*-p A D_*' .
$$
右侧来自
$$
              \epsilon\left(z^N+\sum_{j=1}^N
                        \phi_j w^{-rj-1}z^{N-j}\right)^n
$$
以及此前层的乘积。这与 [G264c](../square-20261219/leading19.md) 的推导同源。$l<p+q$，确实 $K\ge N+1$ 且 $p+q=rK+n+1$。
