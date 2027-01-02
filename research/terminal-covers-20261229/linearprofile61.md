# 负权分支重新计数

## G3553a　第二轴允许零阶

令 $\rho<0$。由 G3552、G3523，交换坐标后有
$$
 \begin{gathered}
 X=cP^A Q^{-B},\quad Z=c'P^C Q^{-D},\quad A\ge0,\quad B,C,D>0,\\
 Cp=Dq,\quad \gcd(C,D)=1,\quad H=d-1,\quad dD\ge HB,\quad
        \deg S=\deg Y=0 .
 \end{gathered}
$$
沿 $Q$ 写 $u=\nu(S)$，则 $\nu(Y)=u-D$。由 G3528a，$u=-D/H$ 或 $u=D-B$，且 $\nu(Y/J)=0$。这里要补 $D=B,\ u=0$ 的可能。此时 $Y$ 有极点而 $S f'$ 正则，故结论仍成立。

沿 $P$ 有 $u=0$。若 $A=C$，由 $BC-AD>0$ 得 $B>D$，故 $X/Y$ 在 $S$ 取非零常数的分量上剩余值非常数。于是 G3527 的计算有效，不必总体假定 $D\ne B$。

## G3553b　第一轴与分母

因此 $M_*=Y/J$ 是仅有 $P$ 的因子的多项式，其各阶不能全相同，由 G3528a。必有 $A>0$，沿各分量 $S$ 取 $f$ 的根。记这些根为实际根，对其中每个 $\xi$ 写 $n_\xi$ 为根重数，$p_\xi$ 为对应分量的总次数。置 $l=\min(A,C)$。由 G3527，
$$
       n_\xi\mid l,\qquad
       m=\deg M_*=(C-l)p+\sum_\xi(l/n_\xi)p_\xi .
$$
实际重数不全相同。写 $R=\max n_\xi$，则 $2\le R\le H$。由 G3528b，约分后 $S$ 的分母次数 $E$ 满足
$$
          D\ge H,\qquad (l/n_\xi)p_\xi\le E\le Cp/H .
$$
