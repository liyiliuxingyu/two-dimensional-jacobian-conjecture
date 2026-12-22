# 带次数增长的三层变形

## G1606a　表示和行列式

记 $s=T^{-1}$。沿 [G1590](../remainders-20261222/resonance43.md) 的思路找多项式系数
$$
        A=1+\sum_{r=1}^3 a_r(w)s^r,\qquad
        V=w+\sum_{r=1}^3 v_r(w)s^r
$$
使 $T^{-p}P,T^{-2}Q$ 分别与 $A^p D(V),A^2 H(V)$ 模 $s^4$ 相同。允许下文三次目标变换。若前 $r-1$ 层相同，先令更高系数为零，记原对与比较对在第 $r$ 层的系数差为 $\Delta P,\Delta Q$。取
$$
    pD a_r+D'v_r=\Delta P,\qquad
                 2H a_r+H'v_r=\Delta Q .
$$
系数行列式为 $\lambda$，故解为多项式。比较对的行列式除以 $\lambda T^{p+1}$ 恰为
$$
        A^{p+1}\{(A-s A_s)V_w+s A_w V_s\}.                   \tag{1606}
$$
所以 $(p+2-r)a_r+v_r'=j_r$，其中 $j_r$ 为归一行列式在第 $r$ 层未匹配的差。

## G1606b　去掉三个例外

归纳设 $i<r$ 时 $\deg a_i\le i,\ \deg v_i\le i+1$。(1606) 给 $\deg j_r\le r$。而 $\deg\Delta Q\le 2N+r$，因为在 $H(V)$ 中每一层至多升同样的次数。若 $b=\deg v_r>r+1$，在 $\Delta Q$ 取 $w^{2N+b-1}$ 得 $b=N(p+2-r)$。

用
$$
 P\mapsto P+\theta Q^{(p-1)/2},\quad Q\mapsto Q+\theta,\quad
                        P\mapsto P+\theta Q^{(p-3)/2}
$$
依次消去 $r=1,2,3$ 的例外。确实 $\lambda v_r=pD\Delta Q-2H\Delta P$，每次可任意改变该次的首系数，且不影响已配对的层。外积和次数条件保留。再用同一比较，即得三层均有 $\deg a_r\le r,\ \deg v_r\le r+1$。
