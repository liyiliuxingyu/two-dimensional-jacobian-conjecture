# 第二类的两组傅里叶系数

## G5571a　对每个中心单独反演

对第二类中心 $\omega$，写 $X=2uy$，其中 $y=y_0+y_1u+y_2u^2+O(u^3)$。在 $w=\mathcal W(\omega T,2uy)$ 中先令 $T=T_0,\ X=0$ 得 $W_\omega=\omega w_0+O(1)$，它属于第零部分。按 [G5066](../ramification-traces-20261230/centeredH80.md)，
$$
    \mathcal W_X(\omega T_0,0)\sim-\lambda_0(\omega w_0)^{1-z}.
$$
于是至 G5569 的精度，$w^k-W_\omega^k$ 等于
$$
          2uk\lambda_0 w_0^{k-z}
                     \bigl(\omega^k-\omega^{k-z}y\bigr).
$$
首项后的整数降次至少损失四个 $b$ 次数，二阶变化至少再降 $4z+1$。中心一只取普通近支。

## G5571b　两个向量

记所选第二类支在中心 $\omega$ 的 $y_i$ 之和为 $Y_i(\omega)$，未选取或非第二类时置零。由 G5570 和 G5569 第零、第一部分不混入另两部分，对每个 $1\le k\le z$ 有
$$
         \sum_{\omega^g=1}\omega^{k-z}Y_1(\omega)=0,\qquad
         \sum_{\omega^g=1}\omega^{k-z}Y_2(\omega)=0 .
$$
若 $g\le z$，Vandermonde 矩阵已给逐点为零。后文处理 $g>z$，不从少于 $g$ 行的线性方程直接推满秩。
