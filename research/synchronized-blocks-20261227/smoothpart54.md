# 分组数趋于无穷时的必要上界

## G2716a　只在首组数倍数

令 $C$ 为 G2713 首组的 $m$ 个 $v$ 的乘积。固定素数幂 $d=\ell^e$。若 $\ell\mid A$ 或 $\ell\mid L$，没有 $v$ 在首组中被它整除。事实上对 $P$ 由剩余类自动保证，对 $Q\mid L$ 用首组的限制。其他情形，$d$ 与 $AL$ 互素，$d\mid v$ 正给 $j$ 的一个模 $d$ 剩余类。对排除的至多两个剩余类作容斥，每一项由一个算术级数计数，误差小于一。故个数至多
$$
        \frac md+4\ \le\ \frac mL\lfloor L/d\rfloor+5 .
$$
由 G2715b 只需考虑 $\ell\le BL$。又因 $v<AL$，每个素数的幂次数至多为 $\log(AL)/\log\ell$。合计得
$$
            \log C\le\frac mL\log(L!)+5\pi(BL)\log(AL) .     \tag{2716}
$$
这里 $\pi(x)$ 是不超过 $x$ 的素数个数。

## G2716b　与最低的若干项比较

数列首项至少一，公差 $A$，故 $C\ge A^{m-1}(m-1)!$。用 $\log(m!)\ge m\log m-m$ 及 $\log(L!)\le L\log L$ 得
$$
     (1-1/m)\log A\le
        1+\log(L/m)+\frac{\log m}m+
                           \frac{5\pi(BL)}m\log(AL).
$$
特别适用于 $A$ 比 $B$ 大得多、两列长度却相同的情形。
