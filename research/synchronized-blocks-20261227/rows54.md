# 选入轴的矩阵行必须逐行取指定值

## G2659a　两个正负号

在候选轴 $i$ 的点处，先除去 $\rho$ 的全部零因子。各 $H_{O_j}$ 的首项只有 $j=i$ 的那一个含可变量 $v_P$，其模与 $|S|^{1/D_i}$ 同阶，其余全为非零常数的模，见 G2148a。故若 $i\in I$，由 G2658b 与 G2656b，
$$
             \frac1{D_i}-\frac1{g_s}-\frac{y_i}{D_i}
                                     =-\frac{E}{n g_s}.
$$
于是有逐行条件
$$
        \boxed{\qquad y_i=1-\frac{D_i}{g_s}\left(1-\frac En\right)
                     =1-\frac{J_i}{J}\left(1-\frac En\right)
                         \quad(i\in I).\qquad}                 \tag{2659}
$$

## G2659b　未选入时

若 $i\notin I$，则 $(\mathsf K y)_r=0$，该轴上 $F$ 的值非零，得
$$
                |F(P)|\asymp |S|^{-\lambda_i^*},\qquad
                \lambda_i^*=\frac1{ng_s}-\frac{y_i}{E D_i}.     \tag{2659a}
$$
每个这种 $y_i$ 必严格为负。事实上由 G2149 的树上调和函数解释，在叶取边界值 $D_{\mathsf K}\mathbf1_I$，根为零，非根的内部点严格为正。到未选叶的最后一条边斜率即为 $y_i$，必为负。此时必有分裂，因为选入集非空。

因此未选入轴的 $\lambda_i^*$ 严格大于边界的 $1/(ng_s)$。这与候选高度趋向所用截断时，指定上方块中的 $Y_s$ 比边界更小相符。
