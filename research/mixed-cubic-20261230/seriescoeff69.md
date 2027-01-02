# 计算第五层所需的系数

## G4165a　二项展开的四行

对 $i=2,\ldots,5$，将 $J_i$ 按 $j$ 分成四行。下表的 $D_j$ 是幂级数，与多项式 $D(f)$ 无关。
$$
 \begin{array}{c|c|c|c}
    j & q_j & D_j & a_j\\\hline
     0&1/\alpha&A&-1\\
     1&1&B&0\\
     3&z_3&A&0\\
     4&z_4&B&1
 \end{array}
$$
第 $j$ 行取遍非负整数 $r,s$ 满足 $r+2s=i-j$，累加
$$
  q_j\binom{\alpha-j/3}{r+s}\binom{r+s}s
                     G^r C^s D_j/F^{a_j+r+s}.
$$
若 $j=0$，因 $i\ge2$，有 $a_j+r+s\ge0$。这正是 [six69.py](six69.py) 中函数 `level` 的循环。

## G4165b　最低下标

用 [G4086](../punctured-chart-20261230/lower68.md) 逐次下降，先取 $n,n-1$ 系数，再用 [G4084](../punctured-chart-20261230/neighbors68.md) 向下递推。所有出现的指数等于 $\alpha-1$ 或 $\alpha-1/3$ 减非负整数。它们和两倍指数都不是整数，故不会除以零。

$J_{i,k}$ 所需的最低下标至少为 $n-k-i$。这里最大 $k+i=8$，最小 $n=7$。若下标为 $-1$，最后一步使用原递推的 $j=1$ 行。其 $C_{-1}$ 乘子为 $b(2\theta+1)\ne0$，所以这一步仍给零。即使在最小情形，也不需要定义下标更低的递推。
