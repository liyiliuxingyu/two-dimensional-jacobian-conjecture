# 两点开根强迫精确复合

## G5973a　可逆 Laurent 多项式

写 $t=(a+b)/2+(a-b)w/4$，于是 G5972b 化为
$$
                         P(w)^2-(w^2-4)D(w)^2=1 .
$$
置 $w=z+z^{-1}$。则 $P(w)+(z-z^{-1})D(w)$ 与其在 $z\mapsto z^{-1}$ 下的像相乘为一。Laurent 多项式环的单位为单项式，故前者为 $\varepsilon z^k$，其中 $\varepsilon^2=1$。相加给
$$
                      2P(w)=\varepsilon(z^k+z^{-k}),
                                \qquad |k|=N .
$$
由 $C_0=2,C_1=w,C_{i+1}=w C_i-C_{i-1}$，得 $C_N(w)=z^N+z^{-N}$，并且 $C_N=C_m\circ C_d$。还原两个仿射变换，$F$ 是外次数 $m$、内次数 $d$ 的精确复合。

## G5973b　两个内层不能只差低次余项

若 $F=M(A)$，$\deg A=d,\deg M=m$，又 $F=Q(R)+S$，把 $A$ 缩放到与 $R$ 有相同首项，并反向调整 $M$。两个外层的首系数相同。若 $A-R$ 次数为 $j>0$，则外层最高项之差恰为 $(m-1)d+j$ 次，严格高于其余项，不能等于 $S$。若两者只差常数，$S\in\mathbb C[R]$，与 $0<e<d$ 矛盾。这独立复核 [G5863](../cubic-minors-20261231/dicksoncomparison90.md) 的内层比较，并排除两个临界值。
