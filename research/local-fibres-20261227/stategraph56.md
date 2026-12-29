# 逐节点相加的公式

## G3024a　节点与后继

设正段 $A$ 到达分裂 $N$，真实后继记 $A_i$。由 (3020)，$B_A$ 整除每个后继的重数。它本身又整除 $M,J$，因此整除 $\lambda$，并由 G3005 整除每个 $J_i$。反向从全部标记及图合并，得到
$$
       B_A=\gcd\big(\lambda,\{B_{A_i}:i\in I_N\}\big).
$$
$\lambda$ 也整除每个 $\Phi_i$。G3014 的首面部分与真实后继之间按 $p\Phi_i$ 条切口相接，按 $u$ 大圈均为加一置换。同 G2984 得
$$
 \begin{aligned}
    Z_N&=B_A-\lambda+\sum_{i\in I_N}(\Phi_i-B_{A_i})\ge0,\\
    B_A\gamma_A&=\lambda g_N+Z_N+\sum_{i\in I_N}B_{A_i}\gamma_{A_i},\\
    B_A N_A&=C_N^{\rm cut}+\sum_{i\in I_N}B_{A_i}N_{A_i}.
 \end{aligned}                                                  \tag{3024}
$$
第一项 $pZ_N$ 是这一步全部关联图的一阶 Betti 数。第三式也可用 (3023) 相减得到，其中 $C_N^{\rm cut}$ 正是 (3013a) 的校正值。

## G3024b　从叶子到根

记全部负段为 $\mathcal L_-$，全部分裂节点为 $\mathcal N$，并在 $\lambda$ 上加节点下标。由终式段不贡献亏格和底临界点，
$$
 \begin{aligned}
  \beta_c\gamma_c&=\sum_{N\in\mathcal N}(\lambda_Ng_N+Z_N)
                         +\sum_{A\in\mathcal L_-} B_A\gamma_A ,\\
  \beta_c N_c&=\sum_{N\in\mathcal N} C_N^{\rm cut}
                         +\sum_{A\in\mathcal L_-} B_A N_A .
 \end{aligned}                                                  \tag{3024a}
$$
这些都是非负项。特别每个 $C_N^{\rm cut}$ 均为 $\beta_c$ 的正整倍数。
