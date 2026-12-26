# 从次数格排除常数和一次项

## G1886a　还剩哪些源变量自由度

由 (1844) 得 $\deg D_h\le kq$，因为 $h<\tau$。由 G1885b 的非共振性，$\deg D_h=kq-1+\deg\phi$，故 $\deg\phi\le1$。若 $Y^I$ 在 $\phi$ 中出现，则由 (1844) 同时用于两目标有
$$
                    h\equiv\tau(I-kS)\equiv\tau(I-1)\pmod d .
$$
用到了 $kS=dD+1$。若 $I=1$，则 $d\mid h$。若 $I=0$，则 $h\equiv d-\tau=t_*$。都与 $0<h<t_*$ 矛盾。这证明了 (1885)。

## G1886b　固定展开次序的开根

令 $\mathcal R=\mathbb C((Y^{-1}))[[u]]$，先按 $u$ 展开，系数允许是 $Y$ 在无穷处的 Laurent 级数。令
$$
       H(Y,u)=A_+(Y,u)^{1/q},\qquad
                     H(Y,0)=P^{1/q}\sim Y^k .
$$
该根在 $\mathcal R$ 中逐项唯一，因乘数 $q(P^{1/q})^{q-1}$ 是系数域的非零元。由 (1885) 逐项归纳，同样有
$$
             [u^h]H=0\qquad(0<h<t_*,\quad L\nmid h).           \tag{1886}
$$
这不能直接用于 [G1325](../action-20261222/missing40.md) 的 $x=\infty$ 展开。那里首项是 $x^{k+1}$，而这里的常数层以 $Y^k$ 为首项。下面只转移指定的系数。
