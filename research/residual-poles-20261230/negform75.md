# 一个微分的极点确定整行符号

## G4625a　用曲线上的普通微分

在 $g=0$ 上，[G4374](../coordinate-support-20261230/lift72.md) 的 $\theta_g$ 是 $dA/D(A)$ 的非零常数倍。这是因为平面多项式坐标变换使二阶外积只变常数倍。若 $\alpha$ 是 $D$ 的 $r_\alpha$ 重零点且对应有限缺点 $o\in B_j$，便有
$$
          -r_\alpha=\operatorname{ord}_o\theta_g
            \ \ge\ m d_o-\left\lfloor M_{1j}d_o/R_j\right\rfloor .
$$
这里用 [G4375](../coordinate-support-20261230/order72.md)，$m,R_j,d_o$ 都是正整数。若 $M_{1j}\le1$，右边非负，矛盾。由 G4624 至少有一项 $M_{1j}\ge2$。

## G4625b　检查两种列位置

由 [G4380](../coordinate-support-20261230/row72.md) 排除负单位阵，其余情形第一行为 $(a,b)$，其中 $b=(a-1)e_f/e_g$，$e_g,e_f>0$。若 $a\ge2$ 则 $b>0$，若 $b\ge2$ 则 $a>1$。因此
$$
           M=\begin{pmatrix}a&b\\-c&-a\end{pmatrix},
               \qquad a\ge2,\quad b,c\ge1,\quad bc=a^2-1 .
$$
在两条曲线的任意有限缺点附近，$g$ 的局部除子只有该处补线的正倍数及可能经过该点的 $C_g$。正规性表明 $g$ 正则且值为零。类似地 $1/f$ 在 $O_g$ 上正则且为零。
