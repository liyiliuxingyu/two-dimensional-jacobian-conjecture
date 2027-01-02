# 任意正则函数的远支首矩

## G2209a　保留局部可逆的两个变量

在 G2208 的分量上，设 $D$ 是曲面上的正则函数，在第一图中用多项式表达。给 $L,w$ 赋权 $r,1$，$D$ 最高权为 $j$，最高权部分写成 $w^j D_0(L/w^r)$。若 $1\le j\le h_0$，则
$$
                  \sum_i c_i^j D_0(\kappa_i)=0 .             \tag{2209}
$$
确实将 $w_*^{-j}D$ 表示为 $\eta,W,k$ 的函数，正则于所有远标号。由 G2186a，代入每条支后至 $O(\xi^\beta)$ 可视为 $\eta,s$ 的函数，模 $\eta$ 等于 $c_i^j s^j D_0(\kappa_i)$。对 $s$ 求导在 $(0,1)$ 处得到 $j c_i^j D_0(\kappa_i)$。于是把 G2208a 的迹证明逐项应用于 $D$ 即得。这里要求 $D$ 在有限第二图也正则，单有最高权上界不能保证迹是多项式。

## G2209b　具体的多重消失

由 $w=T^m Z-\Phi(T)$，在第二图 $T=0$ 至少含 $T^k$，$k=\operatorname{ord}_0\Phi<m$。故 $D=L^a w^b$ 在 $0\le a\le kb$ 时两图正则。于是
$$
     \sum_i \kappa_i^a c_i^j=0,\qquad
        1\le j\le h_0,\qquad
        0\le a\le\left\lfloor\frac{kj}{kr+1}\right\rfloor .
$$
这里 $b=j-ra$。还可用 G2067 的 $U_*$，它在第一图最高权为 $mr+1$，最高权部分 $L^m w$。故对 $D=U_*^a w^b$，只要 $1\le j=(mr+1)a+b\le h_0$，就有 $\sum_i \kappa_i^{ma}c_i^j=0$。
