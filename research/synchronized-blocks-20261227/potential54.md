# 将范数拉回写成接触矩阵

## G2658a　对候选组求解线性方程

采用 G2147 的原底参数接触矩阵，改记为 $\mathsf K$，对角元为 $d_r^*=e_i/a_i$，$r$ 是候选轴 $i$ 的一条旋转截断。把 $I$ 的指示函数按整轨道拉到所有截断上，令
$$
          y=\mathsf K^{-1}D_{\mathsf K}\mathbf1_I,
                        \qquad D_{\mathsf K}=\operatorname{diag}(d_r^*).
$$
唯一性给出 $y$ 在每个旋转轨道内常值，记为 $y_i$。由 $\mathsf K D=pL_0\mathbf1$ 及 G2653，
$$
        \sum_r y_r=\frac{\sum_{i\in I} f_i d_* e_i}{pL_0}
                     =\frac{t E}{n}.                           \tag{2658}
$$
左边每条截断算一次，右边分子每条原始轴算一次。

## G2658b　在原来的曲面上逐点比较

取正整数 $b$ 使全部 $b y_i$ 为整数，取 G2147b 的整轨道多项式 $H_{O_i}$。在候选块上
$$
                  R=\frac{F^{b E}}{\prod_i H_{O_i}^{b y_i}}
$$
没有零点和极点。事实上分母在轴 $i$ 的点处的阶就是 $b a_i(\mathsf K y)_r=b e_i\mathbf1_I(i)$，分子由 G2655 也是此阶。轴外各因子全非零。

在固定目标边界，全部 $|H_{O_i}|$ 有一致正上下界。对 $R$ 和倒数应用最大模原理，在包括轴点的整个块上均得
$$
                          |R|\asymp |S|^{-b E/(n g_s)} .
$$
