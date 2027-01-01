# 阶至少五时只剩一个底值

## G7002a　先核对集合再做一元计数

由 [G6777](../rotating-centers-20270101/simultaneousprice102.md)，$\beta$ 的有限极点全为高重根。$H$ 的有限极点又都来自 $\beta$ 的极点。G6999 至 G7001 给出了反向包含。再由 G6998b，低重根不存在。故纵首系数的不同零点、$\beta$ 的有限极点、$H$ 的有限极点三者相同。

设这个有限集合有 $b$ 个点，$H$ 的极阶总和为 $L$。无穷处 $H$ 有限，记 $d_\infty=\operatorname{ord}_\infty(H-H_\infty)>0$。按 [G6778](../rotating-centers-20270101/graphsection102.md) 求和有
$$
               d_\infty=L+b-1\le L .
$$
右边因 $H$ 的有理函数次数为 $L$。于是 $b=1$。

## G7002b　可以使用的图

将唯一点平移至零，得到
$$
         H=H_\infty+\alpha x^{-k},\qquad
             \beta=\sum_{j=2}^t b_jx^{-j},
         \qquad \alpha b_t\ne0 .
$$
这里 $k$ 为正极阶。$\beta$ 已按原归约除去多项式部分和一次极项。由 $h_0\le e$ 及 [G6855](../simple-directions-20270101/firstinfty103.md)，长边处至零权前没有更早分裂。若 $A/B=a/g$ 为最简分数，代 $x=w^{-g}$，$y=\beta+w^a Z$ 得到 [G6856](../simple-directions-20270101/cornercriterion103.md) 的多项式图。对简单行，$W=t=B/3$，故 $A/B=t-1/3$，有 $g=3$。对双重行有 $g=1$ 或二。

在 $e=3$ 时不能沿用 G6999a 的 $C\ge4$。故本章的唯一性没有覆盖阶三，不把它作为一般结论。
