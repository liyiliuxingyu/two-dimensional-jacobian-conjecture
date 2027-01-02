# 有界滤过的两个维数公式

## G3085a　多项式部分与低次部分

对 $0\le j\le p$，G3082b 和 G3084 给出
$$
 \begin{aligned}
 \dim\mathcal F_j
   &=\sum_{k=0}^j\dim\mathcal R_k
     \le j+1+t\sum_{k=0}^j\left\lfloor\frac{mk}p\right\rfloor,\\
 \dim(\mathcal F_j/\mathcal F_{j-1})&=\dim\mathcal R_j
                      \le1+t\lfloor mj/p\rfloor\qquad(j>0).
 \end{aligned}
$$
后一等式还可把 $\mathcal F_j$ 先除以 $Z\mathcal F_{j-1}$ 来看，此商与 $\mathcal R_j$ 同构，不意味着这两种商有自然相同的代表。

在 $j=p$，因 $\gcd(p,m)=1$，中间 $k=1,\ldots,p-1$ 的余数置换所有非零剩余类，故
$$
                 \dim\mathcal F_p\le
                       p+1+t\left(m+\frac{(p-1)(m-1)}2\right).
$$
在 $j=q$，由 $qm=pd+1$ 及 $p>1$，$\lfloor mq/p\rfloor=d$。最后一项 $e=d$ 给 $H_d=1,\ a_d=1$。$e=m$ 对应 $k=p,\ H_m=1,\ a_m=0$。

## G3085b　第一项与最后一项

若 $r>W$，由 $mr=Wp-1$ 得 $m<p$，所有 $k_e$ 互不相同。$W=3,6$ 且 $r$ 与 $W$ 互素，故 $r\equiv\pm1\bmod W$。于是 $H_1=1$ 或 $W-1$。对 $k<k_1$，低次部分只有常数，恢复 G3073 的初段。对 $k=k_1$，任一非常数的低次部分在每个终式的 $s^{k_1}$ 系数都是常数倍的 $w^{a_1}$，允许倍数为零。
