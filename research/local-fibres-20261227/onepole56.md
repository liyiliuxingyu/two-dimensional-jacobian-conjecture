# 只有一个极点时的完整位移群

## G2949a　一个极点，$s\ge2$

在 G2944b 的多项式情形，用 G2948b 的同一规则记 $\kappa$。零值上除普通零点外有一个指定的 $f$ 轮换，圈和为 $\kappa$，即使 $f=1$ 仍保留它。令 $\epsilon(\pi)$ 为置换符号位，奇为一。则
$$
 \begin{aligned}
 B_0&=\langle(D,s-1),(\kappa,f-1)\rangle\le C\times\mathbb F_2,\\
 G(\Psi)&=\left\{(v,\pi)\in C^n\rtimes P_0:
                   \left(\sum_i v_i,\epsilon(\pi)\right)\in B_0\right\}.
 \end{aligned}                                                  \tag{2949}
$$

## G2949b　直接取共轭

将任一对应经线取轮换长度次幂，得到支撑上恒为圈和、其余为零的纯位移。两个支撑大小 $s,f$ 均小于 $n$，因为 $n=e(s-1)+f$ 且 $e\ge2$。$P_0$ 含 $A_n$，对每个上述大小的子集传递。故取两个只差一次替换的子集作差，核含 $D$ 和 $\kappa$ 乘每个坐标差。由 $\gcd(d',M,D)=1$，这些向量生成全体和零向量。

模去和零向量后，只剩 $C\times P_0$。交换子群投到 $P_0'$ 且总和为零，故包含 $\{0\}\times P_0'$。$P_0=S_n$ 时只剩符号位。若是 $A_n$，则 $s,f$ 均奇，$s\ge3$ 且 $n\ge5$，故 $P_0$ 完美。最后读取两个圈和得到 (2949)。
