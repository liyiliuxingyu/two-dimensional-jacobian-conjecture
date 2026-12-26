# 重复素因子与另一素数

## G1913a　利用另一个方向作差

继续 G1903，设 $D=P^2R$，$P,R$ 为不同素数，$P\ge7,\ R\ge7$，且 $s\ge\max(P,R)$，满足 (1904)。由 G1912 有一个素数周期。若周期为 $R$，用 G1910、G1911 即可。设周期为 $P$，于是 $g=PR>s$。

用 $x\bmod P^2,\ y\bmod R$ 作乘积坐标，将每个单位根写成 $\alpha^x\beta^y$，其中 $\alpha,\beta$ 分别为两阶的本原根。记 $b_{xy}$ 为 $E_+$ 的指标，$\zeta=\alpha^P$。指标差只依赖 $x\bmod P$，故
$$
         \Delta_{gu}=gD_u,\qquad
                D_u=\sum_{i=0}^{P-1}d_i\zeta^{Rui}
$$
其中本节重新用 $d_i$ 记 $x\equiv i\bmod P$ 处的指标差。它们的和为零，值为正一和负一的次数同为 $r$，$2r\le P-1$。

## G1913b　原始频率不为零时

先设 $S_1\ne0$。在 (1910) 中取 $n=1$，该等式本身不依赖 $P\nmid g$。用 G1905 取 $h=P,\ Q=g$，得到 $1\le v<P$ 及 $T>P$ 整除 $b=1+gv$。所有第一类分母与 $T$ 互素，第二类分母只有 $u=P-v$ 被 $T$ 整除。故
$$
                     D_{P-v} S_b\in T\mathbb Z[\alpha,\beta].
                                                               \tag{1913}
$$
因 $b$ 与 $D$ 互素，$S_b\ne0$，前一因子也非零。
