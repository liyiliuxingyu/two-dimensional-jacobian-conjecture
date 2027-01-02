# 任意约简低次数至少三时的最小环元

## G5988a　手证的合并结论

设 $X,Y\in\mathbb C[u]$ 给本原参数，$\deg X=qd,\ \deg Y=md$，其中 $m>q\ge3$ 互素，$d\ge1$。则
$$
   \boxed{\quad
     \mathbb C[X,Y]\text{ 含有关于 }u\text{ 的 }q\text{ 次多项式}
                           \quad\Longleftrightarrow\quad d=1 .
          \quad}
$$
$d=1$ 取 $X$。反向若 $d>1$，由 [G5876](../cubic-minors-20261231/leastdegree90.md)、[G5877](../cubic-minors-20261231/baseverify90.md) 和 [G5961](../triangle-families-20261231/previousbasis91.md) 取得 G5968b 的 $t,R,S,K$，其中 $2e\le d$。混合系数全常数由 G5968 至 G5975 排除。其余情况，G5976 至 G5982 把实际极点数减到至多二，故按 [G5965](../triangle-families-20261231/threecomparisons91.md) 和 [G5966](../triangle-families-20261231/seventhvector91.md) 排除 $e>1$。$e=1$ 时，G5985 排除二倍数，G5986 和 G5987 排除所有更大倍数。

## G5988b　适用范围

由 [G5525](../separated-heights-20261231/equalitybound86.md)，任何正次数环元的次数至少为 $q$。因此对 $q\ge3,\ d>1$，最小正次数严格大于 $q$。该断言不需有限处浸入。$q=2$ 不可并入，由 [G5546](../separated-heights-20261231/allquadratics86.md) 在 $m=d=3$ 的确有二次元。若不要求本原，近似根及函数域次数也需重新计算。

本节只涉及平面曲线坐标环，未给出一般 Keller 反例一定实现最小次数的证明。后续还须独立核对留数矩、降低权及近似根的输入。
