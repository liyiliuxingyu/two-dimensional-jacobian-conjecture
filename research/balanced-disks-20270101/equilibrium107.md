# 每处都取到势函数的等号

## G7176a　没有纵次限制的有界代数

记 $\mathcal U=\bigcup_{k\ge1}\mathcal U_k$。任取非零 $T\in\mathcal U$，令 $d=\deg_y T$，$c_d$ 为其纵首系数。固定底值，令 $D'$ 的非对角项为原距离，对角项为 $\theta_i$。由 G7168，
$$
                 D'N=-\nu(a_0)\mathbf1 .
$$
[G7070](../paired-branches-20270101/equilibrium105.md) 给唯一等势向量 $\pi_i=N_i/B_0$，常值为 $-\nu(a_0)/B_0$。记新尺度上的极指数为 $\nu'_i$。由 [G7071](../paired-branches-20270101/weightedpole105.md)，
$$
 0\ \ge\ \sum_i\pi_i\nu'_i(T)\
       \ge\ \nu(c_d)-\frac{d}{B_0}\nu(a_0).
$$
最后一端在所有底值求和为零，故每个底值处都是等号。特别每组 $\nu'_i(T)=0$，所有根都在给定的盘内，且 $c_d^{B_0}/a_0^d$ 是非零常数。$d=0$ 时已说明 $T$ 为常数。

## G7176b　同一多重度比例

在局部分裂域按重数记第 $i$ 盘内根数为 $n_i$，因严格分离，没有一个根能入两盘。将 $T$ 分成线性因子得
$$
                  D'n=-\nu(c_d)\mathbf1,\qquad
                              \sum_i n_i=d .
$$
由 [G7070](../paired-branches-20270101/equilibrium105.md) 的带符号唯一性，$n_i=dN_i/B_0$。代入自由 $Y$ 后首阶剩余恰有次数 $n_i$，因为盘外因子给非零常数，盘内每个因子给一次式。这一结论对 $T-\lambda\ne0$ 也成立，根不必简单。
