# 单极轴的有限端不能有多条重一分量

## G643a　只留下整数与极幂

设出现 G642b 的余项。恢复有限端的下标。$a\ge2$ 条分量记作 $C_i$，令 $e_i=h_i,\ \delta_i=\Delta_i$，都是正整数。由 G632、G634 和 (642) 有
$$
 \begin{gathered}
    \sum_i e_i\delta_i=aR,\qquad
         H=a-(a+1)/R\in\mathbb Z,\qquad 2\le R\le a+1,\\
                 e_i H=\sum_j T_{ij}\delta_j .                \tag{643}
 \end{gathered}
$$
其中 $T$ 恢复为 G634 的有限接触矩阵。至少一个 $e_i>1$，否则 G635 已给出矛盾。对角含 $e_i$ 次 $-1/e_i$，不同图之间的极幂是两截断中一个非零幂的相反数，故
$$
   T_{ii}\ge e_i-2,\qquad T_{ij}\ge\min(e_i,e_j)\quad(i\ne j).
                                                               \tag{643a}
$$
若 $2\le e_i<e_j$，则后一个不等式严格。否则所有交叉对的极幂均为 $1/e_j$，用同一个 $j$ 图比较两个 $i$ 图，迫使它们之间的极幂至多 $1/e_j$，但它们之间至少为 $1/e_i$。要用的 $T_{ij}$ 都是整数。交叉项可对所有截断差取乘积，旋转只置换因子，所以乘积阶为整数。同组的非对角项用有序对乘积，另减一即得对角项。

## G643b　若全部重数至少二

取 $e_i=e$ 最小，(643a) 给
$$
        a-1\ge H\ge (1-2/e)\delta_i+\sum_{j\ne i}\delta_j .
$$
故 $e=2,\ H=a-1,\ R=a+1$。交叉项必须全取等，所以所有 $e_j=2$。对每个 $i$ 都可用同一不等式，故 $\delta_j=1$ 对所有 $j$ 成立。于是 $aR=2a$，与 $R=a+1,\ a>1$ 矛盾。

## G643c　若至少两条重一

取 $e_i=e_j=1,\ i\ne j$。两图之间极幂至少一。对其他任一分量 $k$，每张 $k$ 图至少与这两图之一差的极幂不小于一，与另一张至少 $1/e_k$。所以 $T_{ik}+T_{jk}\ge e_k+1$。将两行相加，得
$$
 2(a-1)\ge 2H
      \ge (T_{ij}-1)(\delta_i+\delta_j)
                   +\sum_{k\ne i,j}(e_k+1)\delta_k .
$$
右边因至少一个 $e_k>1$ 而严格大于 $2(a-2)$，所以 $H=a-1,\ R=a+1$。再由 $\sum_{k\ne i,j}\delta_k\ge a-2$ 得 $\sum_{k\ne i,j}e_k\delta_k\le a$，故 $\delta_i+\delta_j\ge a^2$。又每项 $(e_k+1)\delta_k$ 除去基准二后总量至多为二，故 $e_k\le3$。

取 $e_k>1$。第 $k$ 行的自身贡献非负，与两条重一分量的交叉系数都至少为一。因此
$$
         3(a-1)\ge e_k H\ge \delta_i+\delta_j\ge a^2 ,
$$
对 $a\ge3$ 矛盾。这里直接用了整条分量的接触总数，无须选择一张图。
