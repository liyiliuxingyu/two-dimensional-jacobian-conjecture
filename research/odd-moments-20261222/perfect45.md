# 第二个小参数迫使出现真幂

## G1716a　把两种局部界相加

现在同时设 G1700 的 $\eta=1,\ C=2$，且 $c-1$ 的每个素因子至少为二十三。记 $\mathcal P$ 为 $P'$ 的各根中 G1712 的首式为真幂者。令
$$
     H=U_s(0,x),\qquad
     T_0=\sum_{\alpha\in\mathcal P}
                       \max(0,a_\alpha+1-h_\alpha) .
$$
在这里用 $s=W$，$x$ 为 G1700 的坐标。由 G1702、G1705，
$$
 q=2d,\quad p=(c-3)d-\tau,\quad L=1,\quad
 H\ne0,\qquad \deg H\le N-2B\tau-2\le N/2-2 .
$$
(1710) 的总长度也适用于这组坐标。确实 $1/t=W/Z$ 在此是横参数，$z_{\rm old}/t$ 是 $x$ 的斜率为单位的仿射式，系数只依赖横参数。两切向导数只同乘单位，所以局部长度及其和不变。直接代入得
$$
        \mathcal M=(5-3/c)N-2,\qquad
        \frac{N'}N=\frac e4-1-\frac{\tau}{2d} .
$$

## G1716b　真幂的必要总量

取 $j=e-1$。在 $\alpha\notin\mathcal P$ 上用 (1714a)、(1715)，在 $\mathcal P$ 上用 $t_\alpha(j)\le j(a_\alpha+1)-1$。于是
$$
 \begin{aligned}
        (e-1)N-N'
            &\le e\{\deg H+\mathcal M/20+T_0\},\\
        T_0 &\ge \frac N2-\deg H+
                 \frac{\tau N}{2de}+\frac{3N}{20c}+\frac1{10}>0 .
 \end{aligned}                                                 \tag{1716}
$$
因而至少有一个首式是真幂。此处用严格不等号时没有舍去 $\mathcal M$ 的常数项。在 $r_0=0$ 情形同样成立。真幂指原第一目标在每个根处作 G1712a 的特定平移后的首式，不能直接等同于 G1706b 对所有目标坐标的条件。
