# 先计算完整线性系的维数

## G6414a　所有截面都在解消上计数

回到 G6377 的任意一层。令 $g=r/2$，$\pi:Y\to T$ 如 G6387，$A=\pi^*\mathscr A$。取 G6386 的一般光滑不可约截面 $B$，其亏格为 $g$。由 $\pi_*\mathcal O_Y=\mathcal O_T$，
$$
         h^0(T,\mathscr A)=h^0(Y,A).
$$
用 $0\to\mathcal O_Y\to\mathcal O_Y(A)\to\mathcal O_B(A)\to0$ 及 $H^1(Y,\mathcal O_Y)=0$。在 $B$ 上 $\deg A=2g>2g-2$，故 Riemann–Roch 给 $h^0(B,A)=g+1$。因此
$$
                          h^0(Y,A)=g+2 .
$$

## G6414b　伴随线性系

因 $A\cdot K_Y=-2$ 及 $A$ 数值有效，$K_Y$ 没有非零截面。Serre 对偶给 $H^1(Y,K_Y)=0$。由伴随正合列
$$
       0\to\mathcal O_Y(K_Y)\to\mathcal O_Y(K_Y+A)
                                       \to\omega_B\to0
$$
得到 $h^0(Y,K_Y+A)=g$。这些都是完整线性系的维数。G6377 中定义 $\nu$ 的系数截面可能只张成一个子空间。若 $r=2$，则 $g=1$，全体截面只有三个，而射影像维数二至少需要三个，故系数截面已经张满。
