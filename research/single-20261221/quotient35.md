# 只剩下少数共同根

## G886a　逐个检查分母

继续 G885。若 $B=0$ 而 $P\ne0$，则 $h$ 零阶 $b\ge1$，由 (881a)
$$
                 \operatorname{ord}C'\ge2b-1\ge b .
$$
故 $R$ 正则。若 $B=P=0$，则 $h$ 正则，设其阶为 $b\ge0$。当 $b>0$ 用 (881a)，当 $b=0$ 用 $G'$ 正则，均得
$$
        \operatorname{ord}G'\ge2b,\quad
        \operatorname{ord}C'\ge2b,\quad
        \operatorname{ord}B=b+1 .
$$
所以此处至多一个单极点。由 (879a)，上述共同根均为 $\phi$ 的根，共至多 $s+1$ 个。

## G886b　加强的定理

在无穷点，$C=G+P h^2$ 的次数恰为 $2d+2s>0$，$B$ 次数为 $2d+s$。所以 $R$ 非零，其极点总阶至多为
$$
                 s+1+\max(0,s-1)<2s+2 .
$$
这违反 (885)。由此证明
$$
  \boxed{\quad d\ge1,\ s\ge0,\ h\sim\lambda X^s,\ \lambda\ne0,\
                 G(\infty)\ne\infty\quad\Longrightarrow\quad
                 \text{(878a) 不可能。}\quad}                 \tag{886}
$$
这里仍保留 G878 的两个 $w$ 次数和首系数次数。对 G884 而言，只需普通图上的正则性及 $A(0)\ne0$ 即给临界值有界。这一证明与 G880–883 在全局部分不同，但都依赖 G879、G881–882，不能算作完全独立的两套局部证明。
