# 用任意平面双曲线替代二次因子

## G4515a　新目标及符号

沿 [G4373](../coordinate-support-20261230/open72.md) 的所有条件，取 $|E|=2$。下面只要求一条支撑在某组平面坐标 $A,B$ 中有方程
$$
                    g=AB-1 .
$$
另一条为 $f$，暂取 $f$ 非坐标，故特别不是 $A,B$ 的常数倍。目标是不限制 $f$ 的次数排除此配置。仍写 $C_g,C_f$ 表示两条仿射直线，$B_g,B_f$ 表示补线，字母 $B$ 不带下标时专指平面坐标。

平面中的 $g=0$ 是乘法群，在 $C_g$ 中恰少一点 $o$。由于 $\eta$ 与 $dA\wedge dB$ 相差非零常数，$\theta_g$ 与 $dA/A$ 也相差非零常数。它在 $o$ 有单极，由 [G4375](../coordinate-support-20261230/order72.md)，若 $o\in B_j$，则 $M_{gj}>0$。

## G4515b　对合沿双曲线的方向

由 [G4380](../coordinate-support-20261230/row72.md)、
[G4011](../conjugate-axis-20261230/units67.md) 及 [G4010](../conjugate-axis-20261230/determinant67.md) 得
$$
      M=\begin{pmatrix}a&b\\-c&-a\end{pmatrix},
      \quad a\ge1,\quad b\ge0,\quad c>0,\quad bc=a^2-1,
$$
$$
      g'=\lambda g^a f^b,\qquad f'=\mu g^{-c} f^{-a},\qquad
                   \mathcal J=Cg^{e_g}f^{e_f}.
$$
撇号为对合拉回，常数均非零。特别 $f$ 沿 $C_g$ 在 $o$ 有极点。互换 $A,B$ 使 $A$ 在这里有极点，由平面上两支撑不交，
$$
                 f|_{g=0}=\nu A^k,\qquad \nu\ne0,\quad k\ge1 .
$$
此后 $b$ 为矩阵元，与 G4505 的平移坐标无关。
