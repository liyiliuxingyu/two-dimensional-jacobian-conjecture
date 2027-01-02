# 任意目标导子的 Riccati 方程

## G3639a　交比是一阶常数

取非零 $\mathbb C$ 导子 $\partial$ 作用于 $F$，按可分性唯一延拓到代数扩域。若 $w\in L_0$ 满足
$$
                 \partial w=A+B w+C w^2,\qquad A,B,C\in F ,
$$
则按 G3638 必有 $w\in F$。确实若在域外，其所有共轭 $w_i$ 满足同一微分方程，因为导子与固定 $F$ 的代数共轭交换。由
$$
       \partial(w_i-w_j)
          =(B+C(w_i+w_j))(w_i-w_j)
$$
可知任一交比的分子和分母具有相同的对数导数，故该交比被 $\partial$ 消去。于是 G3638 的 $D$ 全被消去。因 $\operatorname{trdeg}_{\mathbb C}D=2$，$E/D$ 代数可分，故 $\partial$ 在 $E$ 上为零，矛盾。没有假定 $\partial$ 在目标上的常数域恰为复数。

## G3639b　五个向量

记 $\partial_U,\partial_V$ 是标准目标偏导及其延拓。对每个 $w\in L_0\setminus F$，下列五个元素在 $F$ 上线性无关
$$
                       1,\ w,\ w^2,\ \partial_U w,\ \partial_V w .
                                                               \tag{3639}
$$
前三个由 G3633 已独立，若存在其他关系，两个偏导系数给出非零导子，归入 G3639a。计算时可直接对 $U,V$ 关于源坐标的雅可比矩阵求逆，分母是非零常数。
