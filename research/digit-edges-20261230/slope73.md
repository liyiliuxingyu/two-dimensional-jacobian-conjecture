# 斜率分母和个位的贡献

## G4463a　两个分式都已约到最简

对 G4459 的边，$D_i/P_i$ 的分母是 $P_i$，因 $i\ge1$ 时 $D_i\equiv1\bmod\pi$。对 G4462 的边，$h_i D_i+1$ 与 $h_i$ 互素，且 $i\ge1$ 时模 $\pi$ 等于 $h_i+1$，它为 $g+1$ 或 $g+2$，均小于 $\pi$。故这类边的分母就是全长 $h_i P_i$。

设 $\sigma$ 的最简分母为 $e$。凡 $\pi\mid e$，均来自 $i\ge1$，并有
$$
 0<\sigma\le\frac{\pi+1}{\pi(\pi-1)},\qquad
 k\equiv c_0\bmod\pi\quad\text{对所有最低下标成立}.
$$
前一界由 $zP_i\le1$ 得到，后一式在 G4459 明显。在 G4462 的并列情形，个位无进位，$y_0=\delta_0$，同样成立。

## G4463b　分母与素数互素的边

这些边恰来自 $i=0$。两类的总长为
$$
                    c_0+\eta_1(g+\delta_0)=M\bmod\pi .
$$
确实 $n=\pi\lfloor n/\pi\rfloor+2c_0+\delta_0$，除二取整后，若高位整数为偶数，余数为 $c_0$。若高位整数为奇数，余数为 $c_0+g+\delta_0$。$n_0$ 奇时 $c_0\le g-1$，两种均不越界。

特别是 $\pi\mid M$ 时，只存在分母含 $\pi$ 的边。
