# 不依赖归一坐标的次数检查

## G5732a　四条式子按各行归一

设 $x=Q^{-1}$，$\theta=Q\,d/dQ$。令 $C_i=x^{(3-i)h}b_i$，$\mathcal L=x^s L$，$\kappa=2hF_t$。则 $\theta=2hF\,d/dF$。G5731 中第 $i$ 行的导数改写为
$$
   \big(\theta+(3-i)h\big)C_i
                      =\kappa Q^{(i-1)h}\dot b_i .
$$
各行将 $\Lambda$ 用 $b_1/L^4$ 替代后，原误差相对阶至少 $2z+1$。其主项依次是
$$
  \kappa\left(
     C_2-\frac{2x^d C_1}{\mathcal L},\
     \frac{3C_3}{2}-\frac{3x^{2d}C_1}{\mathcal L^2},\
     -\frac{2x^{3d}C_1}{\mathcal L^3},\
     -\frac{x^{4d}C_1}{2\mathcal L^4}\right).
$$

## G5732b　可能为零的因子

原 $\dot b_i$ 中来自 $\Lambda$ 的项归一后带 $Q^{(i+1)h}/L^{i+1}=x^{(i+1)d}/\mathcal L^{i+1}$，故相对误差换成绝对误差后不会提前。由 $j=(4d+2)/5$，$z=h+(d-2)/5\ge h$。对 $0<n<h$，读 $x^n$ 的系数，左边乘数为 $(3-i)h-n$，均非零。先读末两行，再读前两行，同一阶的依赖没有环。第 $h$ 阶的情形未由此处理。
