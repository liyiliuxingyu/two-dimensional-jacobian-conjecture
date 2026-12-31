# 每个盘外轨道都承担全部批次

## G6146a　再用实际盘边

按 [G3655](../intermediate-orbits-20261229/boundaryshift63.md)，第 $O$ 个盘外轨道上盘边具有 $g_O=\gcd(r_O,m_O)$ 条非平凡轮换，其余片皆被 $K$ 固定。又 $B_\circ$ 在盘外群中居中，保持 $O$。这一条盘边置换属于 $K$。故每条非平凡轮换全在一个活动轨道里。因 G6145 的传递性，同一 $O$ 的这些轮换在各活动轨道中条数相同。于是
$$
                  g\mid g_O,\qquad g\mid r_O,\qquad g\mid m_O .
$$
由 G6131 的和式，
$$
                   F\ge q g,\qquad M\ge q g^2 .
$$
两个下界都可以再乘盘外轨道的个数。盘内活动轨道与盘外轨道属于两套划分，未用到任何一套细分另一套。

## G6146b　数值检验的范围

[OuterPhase.lean](OuterPhase.lean) 的[六条定理](outerphaselean.log)核验有限处增长、早段的系数和片数下界。[CriticalAdjunction.lean](CriticalAdjunction.lean) 的[六条定理](criticaladjunctionlean.log)核验典范项、两行相加时的权数及正交平方。[earlymatrix94.py](earlymatrix94.py) 另算[精确记录](earlymatrix.log)，含 9555 组盘外整数和 1029 组三行矩阵。三行复算保留全部非对角项，用 $(e_i-1)^2/e_i$ 作乘数。误取 $(e_i-1)/e_i$ 时，所得对角只有 $(e_i-1)C_i^2$，在高指数时不够。

这些计算不包括无穷端补空间的拓扑、一般解消的存在、数值拉回理论及盘外首图的证明。
