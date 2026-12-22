# 每个不可约因子的两个次数

## G1245a　按高度取次数

把 G1243b 的非对角因子记作 $B_Z(X,Y,S)$，令 $n_Z=\deg_X B_Z,\ d_Z=\deg_S B_Z$。它们分别是 $Z$ 到 $(Y,S)$、$(X,Y)$ 的一般次数，因为 $R$ 可由三个变量有理恢复。由 G1244，适当调整常数后
$$
      [X^{n_Z}]B_Z=Y^{m_Z}\prod_{\lambda\in E_Z}(S-\lambda Y)
                       =:D_Z,\quad M_Z=m_Z+|E_Z|,            \tag{1245}
$$
其中 $m_Z\ge0$，$\sum m_Z=m$，$E_Z$ 不交且并为全部 $L$ 次非恒等单位根。故
$$
       \sum n_Z=N,\quad\sum d_Z=d-1,\quad
                              \sum M_Z=m+L-1 .
$$
仅在本节 $D_Z$ 表示首系数多项式。

## G1245b　两个相反的次数约束

若 $[X^{n_Z-k}]B_Z$ 中 $Y^j S^l$ 的系数非零，$1\le k\le n_Z$，则
$$
                        M_Z-k< j+l\le M_Z .                  \tag{1245a}
$$
取一般 $\lambda$，代 $S=\lambda Y$。首系数为 $Y^{M_Z}$ 的非零常数倍。由 G1239a，所有横根在 $Y=\infty$ 有界，且在 $Y=0$ 的极阶相对于 $Y$ 都严格小于一。故第 $k$ 个基本对称式在无穷有界，在零处极阶小于 $k$。同次齐次系数在一般方向不会消掉，得 (1245a)。特别
$$
                   |E_Z|\le d_Z\le M_Z,\qquad
                              L\le d\le m+L .                 \tag{1245b}
$$
此处下界由首系数中已经出现的 $S$ 次数给出。相邻一列必齐次，G1242b 进一步说明它只是 $D_Z$ 的常数倍。
