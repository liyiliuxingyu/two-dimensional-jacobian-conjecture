# 第四层边界项

## G4161a　六个次数上界

$P_0,\ldots,P_5$ 的次数上界依次为
$$
              n-1,\quad n-2,\quad n-2,\quad n-3,\quad n-3,\quad n-4 .
$$
前三项见 [G4111](../punctured-chart-20261230/gammaterm68.md)。后三项按 G4159 归纳，因 $K_j,L_j$ 不增次数，右端减去先前各项的次数至多 $n-2,n-2,n-3$。若 $P_i$ 的次数为 $s$，则 $H_{p-i}$ 最高潜在次数为 $s+1$，乘子是 $b(3s-2(p-i))$。在刚超过所列上界时，括号依次为 $h+3,h+5,h+4$，更高时仍正。

## G4161b　两个已知系数

由 [G4111](../punctured-chart-20261230/gammaterm68.md)，$[t^{n-2}]P_2=w\zeta T$。置 $A=[t^{n-3}]P_4$。第四层 $t^{n-2}$ 项中，$K_{p-3}P_3$ 无贡献，故
$$
        b(h+2)A+(1-w)\gamma\, w\zeta T
                       =\Lambda\binom w2\zeta^2.
$$
代入 $\Lambda=bhT$，可得
$$
                          A=\binom w2\zeta^2 T.
$$
这条等式也适用于 $r_4\ne0$。因为 $r_4$ 所在幂次为 $n-3$，不改变这里读取的系数。
