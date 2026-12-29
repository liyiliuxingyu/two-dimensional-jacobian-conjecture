# 在降次点求两种外积界

## G3242a　小于两个共同根时

若两个共同根集合中只有一个非空，且它只在 $\mathcal P$ 上，则令 $k_P=\sum_{\mathcal P} k_\lambda\le n$。用 G3241b 的贡献直接写成
$$
            K=(n-2+z-k_P)d+c+\sum_{\mathcal P} a p_\lambda .
$$
若 $z\ge2$ 或 $k_P\le n-1$ 且 $z\ge1$，都有 $K\ge p+q$。若 $z=0$，同样有 $K\ge p+q$。仅余 $z=1,\ k_P=n$，即 $C$ 是纯幂。若唯一共同根的 $A$ 重数为 $n$，两式成比例。若为 $n-1$，则 $A/C$ 是分式线性变量，将方程除以 $C$ 和一个适当的单项式，得 G3172 排除的形式，另一比值不是仿射函数。若重数至多 $n-2$，则 (3239) 给 $a\ge2t_\lambda$，所以 $K=-d+c+a p_\lambda\ge p+q$。$\mathcal Q$ 同理。

## G3242b　任取两项作变量

写 $J=S V^{2-n}/M_0$，次数为 $-K$。在仿射图内简写 $A,B,C$ 为其在 $(w,1)$ 的值。若用 $B,C$ 两项作变量，G3208 的外积给出
$$
     2K\le p+q-2-2x+(\operatorname{ord}_0 W(B,C)-1)\tau ,
                     \qquad W(B,C)=B'C-BC'.                 \tag{3242}
$$
若改用 $A,C$ 两项，则 $J$ 要乘 $M_0/M_1$，其次数变为 $-K-x$。两目标次数变为 $-x,0$，故
$$
     2K\le p+q-2-x+(\operatorname{ord}_0 W(A,C)-1)\tau .      \tag{3242a}
$$
后一式也允许交换 $B,C$。这些比较只用有理函数的实际总次数。
