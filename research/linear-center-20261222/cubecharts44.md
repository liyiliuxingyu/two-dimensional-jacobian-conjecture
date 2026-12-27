# 首面与终式之间的系数

## G1666a　两个剩余的局部模型

G1664 的另外两行如下，重数计入零根。

|$p$|根重数|$J$|$m=s_*$|$e$|
|---|---|---|---|---|
|十一|四、四、一|五|十一|八|
|五|七、一、一|十一|五|二|

各高重根均无降重，$v_*=1$。在这张表中 $m=p$。表末列 $e=2m-(p+3)$，在 $t$ 中半径 $O(X^{e/m})$，见 G1617b。首面上取一个重数 $n$ 的高重根 $\alpha$，$t$ 可再平移 $\beta X$。因 $0<e<m$，仍可在
$$
             X=s^{-m},\quad t-\alpha=\sigma s^{-e}w,\qquad
                    \sigma\ne0
$$
取终式。使 $P,Q$ 的首面为 $X^{-3p}S^p,X^{-9}S^3$，置 $A=\sigma^n[S/(t-\alpha)^n]_{t=\alpha}$。记
$$
        P=A^p s^p\sum_{r\ge0}s^{-r}P_r(w),\qquad
        Q=A^3 s^3\sum_{r\ge0}s^{-r}Q_r(w).
$$
$P_0,Q_0$ 首一，次数为 $pn,3n$。对目标权 $b=p,3$，第 $r$ 层的 $w$ 次数 $i$ 满足
$$
         i\le bn+\lfloor r/e\rfloor,\qquad e(i-bn)\equiv r\bmod m .
$$
由 $X^{-j}(t-\alpha)^i$ 的 $j\le3b$ 及 $mj-ei=b-r$ 得到，$en=3m-1$。行列式恰为非零常数乘 $s^{p+2}$，故 $pP_0Q_0'-3P_0'Q_0$ 是非零常数，且对 $r\ge1$
$$
        \sum_{i+j=r}\big((p-i)P_i Q_j'-(3-j)P_i'Q_j\big)=0 .
                                                               \tag{1666}
$$
