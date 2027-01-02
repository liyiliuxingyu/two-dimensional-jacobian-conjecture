# 低重根处的精确阶数

## G7415a　带非平凡特征的三项

固定 $a\in J$，写 $j_a=l$，$1\le l\le k-2$。若 $U$ 在此阶为 $n$，任意整数 $n$ 都有 $n\ne\pm l/k$。因此 $\mathcal D_s(U)$ 的最低次系数乘以 $h(a)(n-l/k)$，阶恰为 $n-1$。对 [G7413](cyclicform110.md) 的 $U_2$，对应因子换成 $h(a)(n+l/k)$。所以
$$
 \begin{aligned}
 \operatorname{ord}_a U_0&=1,\\
 \operatorname{ord}_a U_k&=1+l+\operatorname{ord}_a a_k
                              \ge1+l-\lfloor k d_a\rfloor,\\
 \operatorname{ord}_a U_2&=1+\operatorname{ord}_a a_2
                              \ge1-\lfloor2d_a\rfloor\ge0 .
 \end{aligned}
$$
特别 $U_0,U_2$ 是多项式。$U_k$ 的下界可能为负，不能直接作同样断言。

## G7415b　整数特征要单独看

$U_+$ 处没有分数修正。若其有极，求导使极阶恰增一。由 [G7410](atfinite110.md) 得
$$
               \operatorname{ord}_a U_+\ge
                  \min\{0,1+l-\lfloor(k+1)d_a\rfloor\}.
$$
当右端微分只可能有简单极时，有理原函数的存在已排除这个简单极。不能要求 $U_+$ 在所有此类点都取零值，因为原函数的常数只有一个。本卷稍后将利用低重根全部末组的质量证明比这里更强的正则性。
