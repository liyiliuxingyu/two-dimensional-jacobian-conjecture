# 同时使用单个标号的交数

## G6124a　换一组向量

对大小 $s$ 的标记 $S$，改取 $M$ 维向量
$$
                  v_S=\mathbf1_S/s-\mathbf1/M .
$$
其各坐标加权的除子也推到零，仅需片传递性。两个向量的内积是 $|S\cap T|/(ss')-1/M$。由 [G423](../packets-20261220/matrix23.md) 的三式，终层带权负交矩阵为
$$
                 I(\Lambda)/M+
                       \operatorname{diag}(h_i/s_i-\Delta_i/s_i^2)
$$
其中所有行都计入，所选行有 $s_i=E,\Delta_i=0$。事实上同轴 $\sum |S\cap T|J_{ST}=-s_i h_i+\Delta_i$，异轴有非零交数时标记不交。

## G6124b　第二个矩阵条件

仍作逐段平均。同一活动部分内投影后内积是 $1/B_i-1/M$，所选行末段将 $B_i$ 换成 $E$。两个补充行在同一相位给 $1/L_j-1/M$。不同部分给 $-1/M$。抵去所有共同长度中的 $-1/M$ 后，所选行的对角由 G6118 化成
$$
               (1+D_r)/E-\sum_i\mu_i=1/B_1 .
$$
无分裂时也成立。因而
$$
 \boxed{\quad
     I^*/M+\operatorname{diag}
            \left(1/B_{1,\lambda},\,h_i/s_i-\Delta_i/s_i^2\right)
                         \succeq\bigoplus_j Q_j/L_j .\quad}
$$
右端只对有补充行的层计算。这一步可独立于 G6116 和 G6123 的片对向量使用，只需下层在片上传递及相同的局部活动片控制。
