# 角点固定域与代数依赖域

## G6315a　只在原域中取不动元

对 G6296 的形式作用定义
$$
             F_{\rm c}=\{f\in L:\sigma_\zeta f=f
                                    \text{ 对所有 }\zeta^\lambda=1\}.
$$
这是一个含 $K$ 的域。定义没有要求 $\sigma_\zeta(L)=L$。由 G6296，$k_{\rm c}=[L:F_{\rm c}]\ge\lambda$。此外 $F\subseteq F_{\rm c}$ 当且仅当 $l(F)=\lambda$。

设 $\deg R>1$。由 G6298 及 G6314，
$$
 \begin{aligned}
         F\subseteq F_{\rm c}&\quad\Longleftrightarrow\quad k\ge E,\\
         F\supseteq F_x&\quad\Longleftrightarrow\quad k\le E.
 \end{aligned}
$$
这里 $k=[L:F]$。$F_x$ 上的全部共轭都是形式旋转的限制，因为 $[L:F_x]\le E$，G6298 在此已给足相应个数。

## G6315b　两个域之间没有第三个

若 $f\in F_{\rm c}$，则所有 $F_x$ 嵌入固定 $f$，可分性给 $f\in F_x$。故 $F_{\rm c}\subseteq F_x$。任何中间域必包含 $F_x$ 或含于 $F_{\rm c}$，两者间不能另有严格中间域。若两者相等，则共同的上方次数为 $E$。若不同，则
$$
                   [L:F_x]<E<[L:F_{\rm c}] .
$$
这时 $F_x/F_{\rm c}$ 的单值作用本原。这里只控制这个相邻区间，不断言 $F_{\rm c}/K$ 也本原。
