# 较大生成元取到时的刚性

## G5715a　从最后一层向前推

在 G5714 的记号下设 $p\in S$。因 $q\nmid p$，$p$ 不能写成 $\langle p,q\rangle$ 的两个非零元之和。若 $d>1$，$D=pd$ 和 $R_1=qd$ 都不能等于 $p$。因此必有 $R_i=p$，且 $R_i=s_i d_{i+1}$ 迫使 $d_{i+1}=1$，即 $i$ 为末层。

若 $i>2$ 且 $s_i=p$，在 G5683b 中只有紧前的 $R_{i-1}/d_i$ 能给出这个值。较早的项都含至少二的倍数，$D/d_i>p$。由此所有 $i\ge2$ 都有 $s_i=p$。第二层允许由 $D/d_2=p$ 得出。

## G5715b　两类坐标环

由各 $s_i$ 与 $e_i$ 互素，得到 $(p,d)=1$。若 $H$ 为任一次数 $p$ 的元，则
$$
       S=\langle p,qd\rangle,\qquad
                  \mathbb C[U,V]=\mathbb C[H,V]
$$
均在本原参数上理解。这用 G5684 的逐次首项消去，且在 $d=1$ 时也成立。特别当 $d>1$ 时 $p$ 与 $q$ 不可能同时为环中次数。

[DegreeMonoid.lean](DegreeMonoid.lean) 核对二生成元半群的封闭性、低次数整除、不可分解性和相应的倍数限制，见[输出](degreemonoidlean.log)。近似根取值仍由 G5682 至 G5683 保证。
