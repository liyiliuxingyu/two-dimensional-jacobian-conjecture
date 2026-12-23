# 两种反演的统一不等式

## G1403a　可用的次数

置 $\sigma=2$ 若 $\eta=1$，否则 $\sigma=1$。若 $\sigma=2$ 或 $r_0>0$，则 $a\ge B$。不然由 (1402) 及移心项，
$$
    \deg_X D_a\ \ge\ kq-\lfloor a/(1+\epsilon)\rfloor+q-1
                    =Bq-a+\lceil a\epsilon/(1+\epsilon)\rceil-1 ,
$$
大于 (1400) 或 (1401a) 给出的 $Bq-a-\sigma$。由此可用 G1402b 的第二种界。令 $i=\lfloor a/B\rfloor$，则
$$
        q-i+kq-\lfloor a/(1+\epsilon)\rfloor
            \le \deg_X D_a\le Bq-a-\sigma .
$$
第一步用到了 $X$ 与 $X+1$ 互素。即使其中的 $X$ 指数下界已变成负数，左侧不等式也仍成立。

## G1403b　用终点参数代替 $a$

因 $\epsilon/(1+\epsilon)=r_0/(2\tau)$，$iB\le a$，$i\le q-1$，得到
$$
 \begin{aligned}
 \sigma&\le i-\lceil ar_0/(2\tau)\rceil
      \le i-\lceil i c r_0/\tau\rceil
       =\lfloor i L/\tau\rfloor,\\
       \boxed{\qquad (q-1)L\ge \sigma\tau .\qquad}            \tag{1403}
 \end{aligned}
$$
当 $\sigma=1,r_0=0$ 时未证明 $a\ge B$，但 (1403) 的末式因 $\tau=L,\ q\ge2$ 自动成立。故末式适用于所有 G1399 的输入。它不假设两个普通根组在更高阶也对称。
