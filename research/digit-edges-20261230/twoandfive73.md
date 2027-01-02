# 两条支撑总次数七的分拆

## G4504a　仍在一根且非一次的分支

从 [G4373](../coordinate-support-20261230/open72.md) 的开平面、形式 $\eta$、补线 $B_j$ 与缺点记号出发。以下至 G4514 始终假定恰有两条分母支撑。由 [G4406](../coordinate-support-20261230/twosupport72.md)，坐标因子已在这组条件下排除。因此 $1+6$ 不可能。若为 $3+4$，三次因子由 [G4382](../coordinate-support-20261230/small72.md) 不能有非正行。由 [G4380](../coordinate-support-20261230/row72.md) 的二阶分类，四次行必须全负，违反 [G4408](../coordinate-support-20261230/four72.md)。这一步保留了对前述坐标排除的依赖。

余下 $2+5$。依次记两方程为 $g,f$，两权为 $e_g,e_f>0$。二次行也不能非正，故
$$
                   M=\begin{pmatrix}a&b_*\\-c&-a\end{pmatrix},
    \quad a\ge1,\quad b_*\ge0,\quad c>0,\quad b_*c=a^2-1 .
$$
由 [G4011](../conjugate-axis-20261230/units67.md)，对合在 $gf\ne0$ 上是正则自同构，且
$$
                \mathcal J=Cg^{e_g}f^{e_f},\qquad
                f^\iota=C_f g^{-c}f^{-a}
$$
的常数因子非零。此处 $C_f$ 作常数使用，下文曲线直接写 $f=0$。

## G4504b　同时保留两种方程

取 [G4299](../quartic-support-20261230/normalcontact71.md) 中的平移坐标 $b=u+\psi(x)$，与矩阵元 $b_*$ 分开。由 [G4029](../conjugate-axis-20261230/conic67.md) 及坐标排除，二次因子可写成
$$
              g=(b+Q(x))^2-H(x),\qquad
                       \deg H=2,\quad H\ \text{无重根}.
$$
一般不能将 $Q$ 设为零。以下先只看五次方程的匹配根，最后再将其代入这个含 $Q$ 的方程。两条曲线不交使限制后的函数处处可逆。
