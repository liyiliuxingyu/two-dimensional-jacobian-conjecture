# 同时检查任意斜率次数的三列上界

## G5788a　对每一项的权分别记账

在 $0\le j\le i\le2$ 中取
$$
           F_{ijn}=L(J^i X^{i-j} W^{n+j}).
$$
它在 $U_n$ 中外乘常数及 $A^j(C')^{i-j}$。对 $F_{ijn}$ 的每个非零单项式 $C^kT^l$，令
$$
            a=k+i-j,\qquad b=k+l-j,\qquad e=l-i .
$$
当 $c=\deg C\ge1$，该项无穷次数为 $a(c-1)+b$。若 $C$ 常数，仅 $i=j$ 时才须检查，次数至多 $e$。此处的 $a,b,e$ 只是计次量。

## G5788b　固定数量的初值

令 $N=3(m-1)$。逐项检查 $0\le n<N$，得到
$$
 \begin{array}{c|ccc}
        &a&b&3e\\ \hline
   \Lambda_4&\le4n+1&\le4n&\le n-1\\
   \Lambda_5&\le5n/2&\le5n/2-1&\le n-1\\
   \Lambda_*&\le5n/2&\le(5n-3)/2&\le n-1 .
 \end{array}
$$
$n=0$ 由 G5787 直接检查，第三行在该处无项。其余各处按六个多项式的单项式取上界，见[计算记录](dualcheck.log)。这张表不假定 $C$ 首系数与某个初始值无关，也不排斥代入时同次项相消。下一节把有限长度变成全体上界。
