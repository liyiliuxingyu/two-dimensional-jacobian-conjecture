# 横向反演的高阶原函数条件

## G7316a　只在无低重根时选统一首根

今设 G7308 中 $J$ 为空，保留 $k\ge2$。缩放 $F$ 使 $[y^{uB}]F=h^{3\mu u}$，置 $m=uB$。在 G7309 的 $t$ 坐标有
$$
         \mathcal P(x,t)=h^{3u}(\widetilde F-\lambda)
                       =\prod_i(t-t_i)
                       =t^m+b_2t^{m-2}+b_3t^{m-3}+\cdots .
$$
因所有 $t_i$ 在有限处有界，$b_j$ 是次数至多 $jD$ 的多项式。取 $Z=\mathcal P^{1/m}$ 为首一根，在 $t=\infty$ 反演
$$
                   t=Z+\sum_{i\ge1}d_i(x)Z^{-i} .
$$
每个 $d_i$ 是权为 $i+1$ 的 $b_j$ 多项式，其中 $b_j$ 权为 $j$。可将首一式缩放 $t,Z$ 同倍后用反演唯一性，或逐次消去负幂。因此 $\deg d_i\le(i+1)D$。

## G7316b　头两项与中心幂和

比较 $\mathcal P=Z^m$ 的 $m-2,m-3$ 次得 $d_1=-b_2/m,\ d_2=-b_3/m$。牛顿恒等式给
$$
                  d_1=\frac{\mu+\mu^2}{2B}C_2,\qquad
                  d_2=\frac{\mu-\mu^3}{3B}C_3 .
$$
这两个倍数都非零。因 $B=3k$，另一个横向变量 $Y=(\widetilde F-\lambda)^{1/m}$ 满足 $Z=h^{1/k}Y$。所以两个 $d_i$ 的原函数约束将直接适用于临界情形的 $C_2,C_3$。
