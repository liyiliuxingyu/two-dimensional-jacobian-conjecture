# 逐个连通部分补点

## G3731a　哪一个公因数计入次数

置
$$
 \begin{aligned}
  \Phi&=\gcd(M,J),& \lambda&=\gcd(M,J,m_1,\ldots,m_a),\\
  \Phi_z&=\gcd(L,J_z),& \Phi_i&=\gcd(m_i,W)\quad(i>0).
 \end{aligned}
$$
由 $J=jc_\infty+AW,\ M=fc_\infty+B'W$ 及相同的零方向公式，$\Phi=\gcd(W,c_\infty)$，$\Phi_z=\gcd(W,c_z)$。

去掉 $0,\infty,\alpha_i$ 后，固定一个 $p$ 次根。沿各圈 $z$ 的 $W$ 个值分别平移 $-c_z,c_\infty,-m_i$ 个单位。生成的平移子群指数为 $\lambda$。因此共有 $p\lambda$ 个连通部分。每部分的光滑完备化记为 $C_N$，到 $T$ 线的次数为 $W/\lambda$。

## G3731b　所有点数和局部次数

沿一个穿孔，轮换长度由平移阶给出。每个 $C_N$ 上的清单为
$$
\begin{array}{c|ccc}
  T&\#\text{点}&\text{局部次数}&\operatorname{ord}\eta\\\hline
  \infty&\Phi/\lambda&W/\Phi& J/\Phi\\
  0&\Phi_z/\lambda&W/\Phi_z&-J_z/\Phi_z\\
  \alpha_i&\Phi_i/\lambda&W/\Phi_i&-jm_i/\Phi_i
\end{array}
$$
最后一列由 $\eta=T^{-A}z^j$ 计算。若 $L=0$，则 $\Phi_z=W/f$，$\operatorname{ord}\eta=1$，$\xi$ 零阶为零。这些点属于光滑首面，不能算成负后继的穿孔。
