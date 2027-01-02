# 逐高度限制额外质量

## G6953a　任意阈值都可检验

固定 $t>0$，令 $q(t)$ 是 $E_\alpha\ge t$ 的根数，$x(t)$ 是 $p_\alpha\ge t$ 的根数，此处 $x(t)$ 只作计数。若有一根满足 $p_\alpha\ge t>E_\alpha$，G6952 给 $q(t)\ge uK$。所以
$$
               x(t)\le\max(1,B/K)\,q(t).
$$
确实，无新增根时 $x(t)\le q(t)$，有新增根时用 $x(t)\le uB$。这些都是有限台阶函数，积分只需对有限个高度区间求和。得到
$$
                  \deg(Z|_C)\le \max(1,B/K)\,m/v .
$$
此处同时用了高重根外无极点。

## G6953b　和较短的范围取交集

[G6922](../simple-directions-20270101/shortplus103.md) 对 $B\le K+1$ 给系数一。对 $B\ge K+2$，
$$
                \frac BK\le 1+\frac{(B-K)^2}{B-2}
$$
因为 $(K-1)(B-K)\ge K-2$。因此 G6953a 已改进 [G6924](../simple-directions-20270101/allsizes103.md) 中的大次数损失。这个结论仍只控制次数。后面用根差进一步限制亏格，不能直接把更小的亏格系数移回这条次数式。
