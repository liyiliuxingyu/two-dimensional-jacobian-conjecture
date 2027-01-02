# 指数二不可能只多出三片

## G6137a　把两种下界放在一起

设一条所选行满足 [G6112](../corner-valuations-20261231/matrixbase93.md) 且 $E=2$。由 [G6121](../corner-valuations-20261231/minimalsheets93.md) 已有 $M\ge a+3$。反设 $M=a+3$。[G6122](../corner-valuations-20261231/doubleedge93.md) 给 $k_j=1$，故 $p=3,\ q=2,\ b_j=1$。还知 $a\ge3$。确实 $a=1$ 时 $\mathcal A=0$，$a=2$ 时 [G6066](../corner-valuations-20261231/layerpolar93.md) 的下一特征次数 $a-m_1$ 不够二。

G6133 给 $s\ge a+a/t$。若 $a/t\ge2$，则 $s\ge M-1$，从而
$$
                   2\le F=5M-6s\le6-M\le0 ,
$$
矛盾。故只能 $t=a$，即 G6128 的情形。

## G6137b　无需再限制伴随分量

此时 $B=a+1$，且 $s\le M-2=a+1$。G6136 给
$$
                     2(a+1)a^2\le M s\le (a+3)(a+1).
$$
但 $a\ge3$ 时 $2a^2>a+3$。所以
$$
                              M\ge a+4 .
$$
这一次不要求真像的最后一层、不要求同层各曲线都浸入，也不要求事先知道其他轴的个数。G6128 至 G6130 的推导是从有限处和正幂截断后另作的复核，未作为这个矛盾的前提。
