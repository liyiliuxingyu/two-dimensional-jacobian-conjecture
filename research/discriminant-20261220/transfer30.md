# 不预设次数取等的有限纤维

## G632a　重新放宽假设

本章回到 [G593–604](../reconstruction-20261220/determinant29.md) 的情形 I，不要求 $B=b+1$。暂时只要求 $I_\gamma=\varnothing$，即真轴都在 $t=\infty$。写 $x=t-\gamma$，$z=xy$，$d=(s+1)/h$。这里 $z$ 恢复为 G606 的坐标。采用 G602 的 $Q,e,e',n$，$V=n-Be,\ P=Q(V,V)>0$，大写 $V$ 在本章临时表示向量。由 (601)、(603c)、(604a)
$$
     b+1=gs,\quad B=gh,\quad h\ge s,\quad
            msP=h\Delta,\quad \Delta=aB-mN>0.                \tag{632}
$$
记 $x=0$ 的约化分量为 $C_i$，重数 $h_i$，$n_i=n(C_i)$，$K_i=|n_i|$。定义
$$
 V_i=n_i-K_i e,\quad N_i=\sum_j(l_j/k_j)n_{ij},\qquad
                 \Delta_i=aK_i-mN_i .
$$
$C_i$ 在光滑开面中，不经过真轴。故各 $n_{ij}$ 均为 $k_j$ 的倍数，$N_i$ 为整数。对奇重型含 $k_*>1$ 的情形也如此。由 G603b，
$$
             \sum_i h_i V_i=V,\qquad
                      \sum_i h_i\Delta_i=\Delta .             \tag{632a}
$$
第二式用 $\sum k_j l_j/k_j=a$ 及 G597。混合型的 $E_0$ 对 $N$ 不作贡献。

## G632b　在两条不交分量之间转移等式

若 $D$ 在 $t=\infty$，令 $K_D=|n(D)|,\ V_D=n(D)-K_D e$。有
$$
           Q(V_D,V_i)=(K_D/B) Q(V,V_i) .                      \tag{632b}
$$
证明在 $w=\infty$ 看 $Y$ 的根。由 G600b，$C_i$ 的每个根都在所有截断组之外。它与同组内每个根的差的最高幂都相同，严格大于 $-D_0/B$，这里 $D_0=B-N-1$。由 G601，极轴在每组都有 $K_D/g$ 个根，一般纤维在每组有 $B/g$ 个。故两种有序对的总和按所示比例变化。用 (602) 取结式，再由 (602a) 去掉公共方向，即得 (632b)。

按 $\lambda_D$ 求和。因 $\sum_D\lambda_D V_D=e'-e$，且 $Q(e',n_i)=-N_i$，得
$$
      \frac{\Delta_i}m=Q(e'-e,V_i)
           =\frac{s}{h} Q(V,V_i),\qquad \Delta_i>0 .           \tag{632c}
$$
严格正性由 (603a) 给 $Q(V,V_i)>K_iP/B$。这补上了前卷 Q29.2 在 $I_\gamma$ 为空时的符号问题。
