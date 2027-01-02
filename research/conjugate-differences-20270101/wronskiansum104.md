# 从局部相位求和得到统一长度

## G6942a　所有有限底值的总预算

完整相位表中 $\sum(1-\alpha)=A_\tau/2$，非平凡子表对应的和只会更小。由 G6941，
$$
 \begin{aligned}
   -\operatorname{ord}_\tau\mathcal W
     &\le q_\tau(h-2)+A_\tau/2-q_\tau(q_\tau-1)/2\\
     &\le A_\tau(h-3/2).
 \end{aligned}
$$
第二行使用 $h\ge2$ 和 $q_\tau\le A_\tau$。所有有限底值的 $A_\tau$ 相加为 $N-1$，可按 $F_y$ 的零点逐个计重。G6940 因而给
$$
       R-\sum_a j_a/N\le (N-1)(h-3/2).
$$

## G6942b　每个出现的相位都能在有限截断中找到

除 $j_1=1$ 外各 $j_a$ 皆负，故
$$
     \sum_{a\ne1}(-j_a)
        \le1+N\big((N-1)(h-3/2)-h(h-1)/2\big).
$$
括号内的式子随 $h$ 增加一，增量为 $N-1-h$。因此 $h\le N-1$ 时
$$
           \sum_{a\ne1}(-j_a)\le L_N,\qquad
              L_N=1+\frac{N(N-1)(N-3)}2 .
$$
例如 $N=3$ 时 $L_N=1$。$h=1$ 时左端是空和，可直接取同一非负界。该界只保证各非一相位的首次出现，不声称相位一的第二次出现有同一上界。
