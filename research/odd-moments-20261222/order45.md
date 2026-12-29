# 横向奇次受到两个终点限制

## G1702a　回到普通根与重根的分组

按 [G1400](../heights-20261222/antisym41.md)，将 $x=X/w,\ R=1/w$ 代入 $2w^N U^-$，取 $w^a$ 的非零系数 $D_a(X)$。由 (1701)，
$$
                 \deg_X D_a\le N-a-\ell-1 .
$$
令 $i=\lfloor a/B\rfloor$，$\epsilon=r_0/d$。由 [G1402–1403](../heights-20261222/shortage41.md)，$a\ge B,\ i\le q-1$。$D_a$ 在 $-1$ 有至少 $q-i$ 重根，在零有至少 $kq-\lfloor a/(1+\epsilon)\rfloor$ 重根（负数时用零即可）。所以
$$
 \begin{aligned}
       \ell+1&\le i-\lceil a r_0/(2\tau)\rceil
         \le i-\lceil i c r_0/\tau\rceil
          =\lfloor i L/\tau\rfloor ,\\
             a L&\ge B(\ell+1)\tau,\qquad
             (q-1)L\ge(\ell+1)\tau .                          \tag{1702}
 \end{aligned}
$$
可见 G1403 对 $\eta=1$ 给出的二可用 $\ell+1$ 替换。

## G1702b　两个小参数都迫使法向导数非零

因 $(q-1)L\le Ad-\tau-L$ 也不超过 $Cd-L$，且 $d\le2\tau$，有
$$
                \ell+1< 2A-1,\qquad \ell+1<2C .
$$
故 $\ell\le\min(2A-3,2C-3)$，后一界用了 $\ell$ 为奇数。尤其 $C\ge2$；若 $A=2$ 或 $C=2$，必有 $\ell=1$。由 $A+C=c-1$ 还有 $\ell\le c-4<e$。此处 $A=2$ 时并不预设较小的次数是哪一个。
