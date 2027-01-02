# 分母三时全部正后继同重

## G3050a　只留下两种零方向

在 G3048b 的假设下若 $e_N=3$，则 $j\ge2$ 与 (3049) 强迫 $j=2,\ f=1$，即 $R=3,\ K=1$。且
$$
       W=3L,\qquad B_c=L,\qquad A_c=3(B-L),\qquad
                          L/\lambda=d'\mid2 .
$$
每个正后继来自非零根 $\alpha$，设其重数为 $m$。由 G2968，
$$
       2m-3L=\frac{((p+q)m-1)L_t}{g_t}>m L_t .
$$
故 $L_t=1$。若 $g_t\le q$，由 $(p-q)m\ge1$ 得右边的分式至少 $2m$。若 $g_t$ 是 $p$ 的真因子，则 $g_t\le p/2$，也至少 $2m$。由 (2968) 中的整除限制只余 $g_t=p$。这给
$$
                       (p-q)m=3Lp-1 .
$$
所以 $m$ 与 $3L$ 互素，$\lambda\mid\gcd(m,L)$ 迫使 $\lambda=1$。用 $L/\lambda\mid2$ 得 $L=1,2$。

## G3050b　全部图的数据

写 $r=p-q$，$d=m-3L$。于是
$$
   r d=3Lq-1,\quad d>0,\quad qm=pd+1,\quad
          \gcd(m,d)=1,\qquad \ell_t=2m-3L=m+d .
$$
所有正后继都具有此唯一重数，且 $h_t^\partial=1,\ A'_t=p$。在 $X=x-c$ 中的终式图可具体写成
$$
       X=s^{-p},\qquad y=\alpha s^{3p}+s^{2p+q}w .
$$
因 $2p+q<3p$ 且 $2p+q>2p$，严格前缀内无别的 $p$ 倍数次幂。此次没有再开底根。沿用 G3002 的 $Xy$，从宽度二到终宽度 $(p+q)/p$ 之间也没有整数宽度可作平移。
