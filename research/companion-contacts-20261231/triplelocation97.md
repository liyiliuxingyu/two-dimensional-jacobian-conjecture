# 三次分支在边界上只能有一个重交位置

## G6438a　与首项常微分方程比较

由 [G6300](../conjugate-traces-20261231/verticalresidue96.md)、[G6305](../conjugate-traces-20261231/rootformula96.md)，
$$
       Q_0^d=C_* R^e/P_0^{1/(pb)},\qquad
                       Q'_0/Q_0=e/(dR).
$$
故 $P_0(Q'_0)^N=C' Q_0^{N-pbd}$。由 G6437b，在不定元 $T$ 上
$$
        f_3(T,1)^{\lceil N/2\rceil} B_1(T)= C' T^{N-pbd}.
$$
因此 $bd\le B$，$f_3(T,1)$ 的所有有限根只能是零。其次数至多一，因为 $N-pbd<N$。若有一次根还须 $N-pbd\ge\lceil N/2\rceil$。

## G6438b　定位剩余分支

切回齐次坐标，除常数外只有
$$
                          f_3(u,v)=v^3\quad\text{或}\quad uv^2 .
$$
所以 $\Lambda$ 上的重交点在 $Q_0=\infty$，另一点若有则在零。这个位置由首项和二形式共同决定，不能任意对换高重根与低重根。

当 $f_3=v^3$ 时 $\deg B_1\le\lfloor N/2\rfloor$，故 $B\le2bd$。当 $f_3=uv^2$ 时有 $B\ge2bd$。若分别使用 $U,V$，临界等号时还需二者实际次数都为偶数。
