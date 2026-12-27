# 三个素因子中有一个重复时

## G2531a　各格的两类非空部分

取 $K=P^2Q$，保持 G2530 的记号，故 $\eta=\beta$。格的指标是 $h\bmod P$。记一类非平凡格为 $X_h$，包含全部 $x$ 和某非空真子集的 $y$，另一类为 $Y_h$，包含全部 $y$ 和某非空真子集的 $x$。置
$$
             U_h=\sum_{y\in X_h}\beta^y,\qquad
             V_h=\sum_{x\in Y_h}\alpha^x .
$$
这里 $X_h,Y_h$ 分别只记所取的 $y,x$，缺失的类别按空集处理，满格两者也都记空。非平凡格的相应和非零。若某一类完全缺失，$S$ 就有周期，故可假定两类都有。

## G2531b　代入变形关系

(2529) 中只有以下配对可能非零。取 $2\le k<K$，$k=P u$，$k\equiv1\pmod Q$，另一项取 $K+1-k$。两项分别有
$$
      F_k=P\sum_h \alpha^{hu} U_h,\qquad
      F_{1-k}=Q\sum_l \xi^l\alpha^{-lu}V_l .
$$
满格对两式都没有贡献。记
$$
     D_j=\frac1{k_j}+\frac1{K+1-k_j},\qquad
     C_e=\sum_{j\bmod P} D_j\alpha^{ej},
$$
其中 $k_j$ 为上述 $P u$ 且 $u\equiv j\bmod P$ 的唯一代表。由 $\xi^l$ 的线性独立性，每个 $Y_l$ 格给出
$$
                         \sum_{h\ne l} U_h C_{h-l}=0 .       \tag{2531}
$$
