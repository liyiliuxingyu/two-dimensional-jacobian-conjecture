# 局部商的两种整基

## G7189a　按部分分式系数取幂

在某条正轨道选代表中心，沿用 $r,s,N,Z,b,f$。由 [G7037](../paired-branches-20270101/orbitdescent105.md)，第 $h$ 个部分分式系数的两种局部格之商可取基
$$
                w^{a/r},\qquad rh\theta<a\le rh\rho,\qquad a\in\mathbb Z.
$$
因此该轨道的局部商维数为
$$
        C_O(k)=\sum_{h=1}^{kN}
                  \big(\lfloor rh\rho\rfloor-\lfloor rh\theta\rfloor\big).
$$
本卷用 $C_O(k)$ 记到新整数层 $k$ 的累计维数，对应 [G7057](../paired-branches-20270101/weightinject105.md) 的 $C_O[k/g_0]$，并非只在一个权上的增量。

## G7189b　按自由变量的系数取幂

也可在中心用 $P=\sum_j p_j(y-b_i)^j$ 的前 $kN$ 个系数。两界之差给
$$
             -rj\theta<a\le kZ/s-rj\rho,\qquad 0\le j<kN ,
$$
其中 $a$ 是 $p_j$ 中 $w^{a/r}$ 的幂标。由 G7169，$rN\theta$ 为整数。令 $h=kN-j$，将 $a$ 加 $rkN\theta$ 即得上节区间。故两种计数相同。

这些泰勒系数确实能在局部独立给定。对真低次用 [G7035](../paired-branches-20270101/jetspace105.md) 的余式插值给唯一局部多项式。加宽时另给 $c_0$，减去 $c_0D_c^k$ 不改变各处前 $kN$ 项，结论照旧。
