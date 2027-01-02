# 按五次根的作用分组

## G5586a　先消掉超越系数

取 $C^5=5NaA_*$，对每个 $\omega$ 取 $\epsilon_\omega\in\mu_g$ 使 $\epsilon_\omega^5=\omega^{-2}$，写
$$
     Z_\omega=C\epsilon_\omega \xi_\omega,\qquad
     \xi_\omega^5=1-x_\omega^5,\qquad x_\omega=\omega^{-d}.
$$
故 G5585 的等式除以 $C$ 后全为代数数。取共同的五进嵌入。以 $F$ 为含 $\mu_g$ 的有限非分歧五进域，令 $K=F(\zeta)$，其中 $\zeta$ 为 G5582 的五次单位根。扩张 $K/F$ 次数为四，由平移后的分圆式在五处 Eisenstein 得出。

## G5586b　用特征标逐组取行

将所有 $\xi_\omega$ 添入 $K$ 得 Galois 扩张 $L/K$。其自同构 $\sigma$ 对每个根的作用为乘以 $\chi_\omega(\sigma)\in\mu_5$。这是一个特征标，因为 $\mu_5$ 已在底域。对某个标 $\chi$，把等式经各 $\sigma$ 作用后乘 $\chi(\sigma)^{-1}$ 再取平均，即只剩下 $\chi_\omega=\chi$ 的项。不同标之比的总和为零，可将求和指标乘以标值不为一的元证明。

每组内的列系数均非零。若组的大小不超过可用的行数，Vandermonde 矩阵即得矛盾。下面估计同标组的大小，包括平凡特征标。
