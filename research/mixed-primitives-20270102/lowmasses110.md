# 低重根的每一组都给整数次主因子

## G7439a　整除须逐个中心成立

取 $a\in J$，令 $w=(x-a)^{-1}$，$\nu$ 为最高 $w$ 指数，$\nu(0)=-\infty$。按 [G6919](../simple-directions-20270101/verticalends103.md)，全部末组为零高度，中心为 $b_i$，质量为 $m_i$，尺度为 $\rho_i$。包括原线 $b_0=0,\rho_0=0$，各共轭中心分开编号。由 [G7040](../paired-branches-20270101/zerowidth105.md)，$\rho_i<1$，且 $d_{ip}=\nu(b_i-b_p)>\max(\rho_i,\rho_p)$ 对 $p\ne i$ 成立。

[G7305](../local-quotients-20270102/perorbit108.md) 中单中心的范数因子和 [G281](../square-20261219/finite19.md) 给 $3\mid m_i/s_i$，$s_i$ 为该轨道的尺度分母。此步只用每个低重根的范数整除，不用 $j_a=1$。因而 $n_i=l m_i/3$ 是正整数。

## G7439b　把零高度方程同时缩放

规定 $d_{ii}=\rho_i$，则
$$
           \sum_i n_i=lk,\qquad
                n_i\rho_i+\sum_{p\ne i} n_p d_{ip}=l j_a .
$$
第二式对每个 $i$ 都成立。与其配对的首系数 $h^{\mu l}N^l$ 在 $a$ 的最高指数为 $-l j_a$。两式给出在各中心分别消去这个共同因子的依据。

如果仅知 $3\mid\sum m_i$，下章的局部分拆可能具有分数幂。这时不能直接把分拆所得各项视为 $y$ 的有理函数。
