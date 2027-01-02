# 不用展开整棵树的分歧下界

## G7223a　按底值列出各项

用 $m_0=B_0$ 以区别目标映射次数。由 G7219 和 G7222，
$$
 \boxed{\quad
       2\delta\ \ge\
       2-2m_0+\sum_{c\in\mathbb P^1}
                       (m_0+g_c-2b_c) .\quad}
$$
只有 $a$ 的不同根及无穷处可能贡献。$g_c$ 是 $m_0$ 与 $a_0$ 相应阶的最大公因数，$b_c$ 还把该底值上原零组的 $m_O/(g_0s_O)$ 及原正组的 $\gcd(N_O,Z_O)$ 一并取公因数。每项可拆为
$$
                 (m_0-g_c)+2(g_c-b_c) .
$$
第一部分只看纵首系数，第二部分还能看到同一底值中不同末组的分配。

## G7223b　未约去的形式

令 $\widehat g_c=g_0g_c$，$\widehat b_c=g_0b_c$。因 $2g_0\delta=H-J-G_*+2g_0$，等价地
$$
               H\ge J+G_*-2B+
                             \sum_c (B+\widehat g_c-2\widehat b_c).
$$
这是一条指向有限分歧和的下界。可与 [G7065](../paired-branches-20270101/evaluatehigher105.md) 的评价下界取较强者，不能在没有独立性的证明时把改进量直接相加。
